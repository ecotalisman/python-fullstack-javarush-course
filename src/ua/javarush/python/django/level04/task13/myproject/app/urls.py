from django.urls import path
from .views import CustomDetailView
from .models import Item

urlpatterns = [
    # URL route for displaying the details of the selected Item object.
    # The pk argument is passed to identify a specific object.
    path('<int:pk>/', CustomDetailView.as_view(), name='item_detail'),
]