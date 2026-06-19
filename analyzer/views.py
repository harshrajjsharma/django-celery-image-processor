# analyzer/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ImageJob
from .tasks import process_thumbnail_job

class ImageUploadAPIView(APIView):
    def post(self, request, *args, **kwargs):
        # 1. Grab the uploaded file from the incoming request
        file_obj = request.FILES.get('image')
        
        if not file_obj:
            return Response(
                {"error": "No image file detected. Please upload with key 'image'."}, 
                status=status.HTTP_400_BAD_REQUEST
            )
            
        # 2. Create the database tracking row (Status defaults to PENDING)
        job = ImageJob.objects.create(original_image=file_obj)
        
        # 3. THE MAGIC LINE: Trigger background execution via the message broker
        process_thumbnail_job.delay(job.id)
        
        # 4. Hand back an immediate response while the worker does the heavy lifting
        return Response({
            "message": "File received and queued for processing",
            "job_id": job.id,
            "current_status": job.status
        }, status=status.HTTP_202_ACCEPTED)