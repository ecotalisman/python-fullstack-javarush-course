from typing import Any

from django.views.generic.detail import DetailView
from .models import Item

# CustomDetailView class, inherited from DetailView,
# intended for displaying the details of an Item model object
class CustomDetailView(DetailView):
    model = Item
    template_name = 'app/detail.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['custom_message'] = 'Hello from CustomDetailView'
        return context