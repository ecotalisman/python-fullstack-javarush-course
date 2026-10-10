from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),      # Admin panel
    path('', include('about_app.urls')),  # Connect the routes of the about_app application
]