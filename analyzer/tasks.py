# analyzer/tasks.py
import os
from io import BytesIO
from PIL import Image
from django.core.files.base import ContentFile
from celery import shared_task
from .models import ImageJob

@shared_task
def process_thumbnail_job(job_id):
    try:
        # 1. Fetch the tracking record from the database
        job = ImageJob.objects.get(id=job_id)
        job.status = 'PROCESSING'
        job.save()
        
        # 2. Open the physical file using Pillow
        img = Image.open(job.original_image.path)
        
        # 3. Perform image manipulation (Create a 300x300 thumbnail)
        img.thumbnail((300, 300))
        
        # Prevent errors if someone uploads a PNG with transparency and we save as JPEG
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        
        # 4. Save the manipulated image into a temporary memory buffer
        buffer = BytesIO()
        img.save(buffer, format="JPEG", quality=85)
        buffer.seek(0)
        
        # 5. Save the buffer back into the database and mark as complete
        filename = os.path.basename(job.original_image.name)
        thumb_filename = f"thumb_{filename}"
        
        job.processed_image.save(thumb_filename, ContentFile(buffer.read()), save=False)
        job.status = 'SUCCESS'
        job.save()
        
        return f"Job {job_id} handled successfully."
        
    except Exception as e:
        # If the image is corrupt or fails, update the database so the frontend knows
        job = ImageJob.objects.get(id=job_id)
        job.status = 'FAILED'
        job.save()
        return f"Job {job_id} failed with error: {str(e)}"