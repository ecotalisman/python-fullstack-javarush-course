from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin panel
    path('articles/', include('articles.urls')),  # Include URLs from the articles app
]