# core/urls.py
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from analyzer.views import ImageUploadAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Our new API endpoint
    path('api/upload/', ImageUploadAPIView.as_view(), name='image-upload'),
]

# This allows Django to serve the actual image files during local development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)