"""
ASGI configuration for the myproject project.
Used for deployment with an ASGI server.
"""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
application = get_asgi_application()