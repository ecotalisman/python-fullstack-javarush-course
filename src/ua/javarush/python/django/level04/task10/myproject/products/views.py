from django.views.generic.detail import DetailView  # Import the DetailView base class
from .models import Product  # Import the Product model


# View for displaying product details
class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'