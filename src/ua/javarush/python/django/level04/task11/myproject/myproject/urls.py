from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),              # URL for the Django admin interface
    path('articles/', include('articles.urls')),    # Include routes of the "articles" app
]