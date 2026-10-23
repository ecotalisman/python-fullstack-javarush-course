from django.urls import path
from .views import ProductDetailView

urlpatterns = [
    # Configure a URL of the form 'products/<int:pk>/' to call ProductDetailView
    path('products/<int:pk>/', ProductDetailView.as_view(), name='detail_product')
]