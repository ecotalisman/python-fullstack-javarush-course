from django.contrib import admin
from .models import Article

# Register the Article model to display it in the admin panel
admin.site.register(Article)