from django.views.generic import ListView
from .models import Product


# Class-based ListView for displaying the list of products
class ProductListView(ListView):
    model = Product
    template_name = 'app/product_list.html'
    context_object_name = 'products'