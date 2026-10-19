from django.urls import path
from .views import ProductListView

urlpatterns = [
    # URL route for displaying the list of products
    path('products/', ProductListView.as_view(), name='product_list'),
]