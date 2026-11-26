from django.urls import path
from .views import ArticleListView, ArticleCreateView, ArticleUpdateView

urlpatterns = [
    # URL for the article list
    path('', ArticleListView.as_view(), name='article_list'),

    # URL for creating a new article
    path('add/', ArticleCreateView.as_view(), name='article_create'),

    # URL for updating an article by its id (pk)
    path('<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_update'),
]