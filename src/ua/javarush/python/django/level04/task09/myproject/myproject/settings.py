"""
Django settings for the myproject project.
Uses Django 5.1 and Python 3.12.
"""
from pathlib import Path

# Define the project's base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key (do not use in production)
SECRET_KEY = 'django-insecure-zamenite_etot_klyuch_na_nastoyashchii_pry_razvertyvanni'

# Debug mode (for development)
DEBUG = True

# List of allowed hosts
ALLOWED_HOSTS = []

# Installed applications used in the project
INSTALLED_APPS = [
    'django.contrib.admin',           # Admin interface
    'django.contrib.auth',            # Authentication and authorization
    'django.contrib.contenttypes',    # Content type system
    'django.contrib.sessions',        # Sessions
    'django.contrib.messages',        # Messaging system
    'django.contrib.staticfiles',     # Static files handling
    'app',                            # Custom application with the Product model
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Module with the project's root URLs
ROOT_URLCONF = 'myproject.urls'

# Template settings
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Directories to search for templates
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,  # Automatically search for templates in app directories
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Project's WSGI application
WSGI_APPLICATION = 'myproject.wsgi.application'

# Database configuration (SQLite for simplicity)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Language and time zone
LANGUAGE_CODE = 'uk-ua'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / "static",
]