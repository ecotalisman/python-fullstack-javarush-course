from django.contrib import admin
from django.urls import path, include

# Main project routes
urlpatterns = [
    path('admin/', admin.site.urls),            # URL for the admin panel
    path('', include('products.urls')),           # Include routes from the products app
]