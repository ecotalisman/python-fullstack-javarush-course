from django.db import models


# Article model for storing article data
class Article(models.Model):
    title = models.CharField(max_length=200)  # Field for the article title
    text = models.TextField()  # Field for the article text

    def __str__(self):
        return self.title  # Display the title as the string representation