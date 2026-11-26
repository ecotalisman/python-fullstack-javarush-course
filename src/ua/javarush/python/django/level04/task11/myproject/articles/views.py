from django.views.generic import ListView  # Import ListView to create a class-based view
from .models import Article              # Import the Article model


# Class-based view for displaying the list of articles
class ArticleListView(ListView):
    model = Article
    template_name = 'articles_list.html'
    context_object_name = 'articles'