from django.urls import path
from .views import ArticleListView  # Import the article list view

urlpatterns = [
    # Route for displaying the list of articles
    path('', ArticleListView.as_view(), name='article-list'),
]