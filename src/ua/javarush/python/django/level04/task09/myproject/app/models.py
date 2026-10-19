from django.db import models

# Product model for storing product information
class Product(models.Model):
    name = models.CharField(max_length=255)  # Product name
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Product price

    def __str__(self):
        # Method for a convenient string representation of the object
        return f"{self.name} - {self.price}"