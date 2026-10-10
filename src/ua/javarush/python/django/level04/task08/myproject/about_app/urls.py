from django.urls import path
from .views import AboutView

urlpatterns = [
    # Bind the `/about/` URL to the AboutView class-based view
    path('about/', AboutView.as_view(), name='about'),
]