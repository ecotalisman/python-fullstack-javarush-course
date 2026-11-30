from django.db import models

# Item model for demonstrating DetailView
class Item(models.Model):
    name = models.CharField(max_length=200)  # Item name

    def __str__(self):
        # Method for representing the model as a string
        return self.name