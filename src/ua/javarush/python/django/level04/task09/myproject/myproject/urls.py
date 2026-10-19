"""
Main URL configuration for the myproject project.
Includes the admin URLs and the app URLs.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin interface
    path('', include('app.urls')),      # Include URLs from the app application
]