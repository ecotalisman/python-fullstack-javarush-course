from typing import Any

from django.views.generic.base import TemplateView


# Subclass of TemplateView for displaying the "About the Company" page
class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        company_name = "Tech Co."
        company_description = "Leading innovator in tech solutions."
        context['company_name'] = company_name
        context['company_description'] = company_description
        return context
