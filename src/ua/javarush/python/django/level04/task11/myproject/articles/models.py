from django.db import models


# Article model with title and content fields
class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()