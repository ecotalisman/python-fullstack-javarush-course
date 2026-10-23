from django.db import models

# Model representing a product
class Product(models.Model):
    name = models.CharField(max_length=100)  # Product name
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Product price

    def __str__(self):
        # Return the string representation of the product (its name)
        return self.name