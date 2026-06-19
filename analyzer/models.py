# analyzer/models.py
from django.db import models

class ImageJob(models.Model):
    # These choices define the state machine for our background task
    STATUS_CHOICES = [
        ('PENDING', 'Pending in Queue'),
        ('PROCESSING', 'Processing with Pillow'),
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
    ]
    
    # Stores the raw file the user uploads
    original_image = models.ImageField(upload_to='uploads/raw/')
    
    # Stores the finished thumbnail (can be blank initially)
    processed_image = models.ImageField(upload_to='uploads/processed/', null=True, blank=True)
    
    # Tracks where the image is in the pipeline
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    
    # Automatically records the exact time the row was created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Job {self.id} - {self.status}"