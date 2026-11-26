from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from .models import Article


# View for displaying the list of all articles
class ArticleListView(ListView):
    model = Article  # Use the Article model
    template_name = 'articles/article_list.html'  # Template for the article list
    context_object_name = 'articles'  # Variable name for accessing the list in the template


# View for creating a new article based on CreateView
class ArticleCreateView(CreateView):
    model = Article
    fields = ['title', 'text']

    # After an article is created successfully, redirect the user to the article list
    success_url = reverse_lazy('article_list')


# View for updating an existing article based on UpdateView
class ArticleUpdateView(UpdateView):
    model = Article
    fields = ['title', 'text']

    # After a successful update, redirect to the article list
    success_url = reverse_lazy('article_list')