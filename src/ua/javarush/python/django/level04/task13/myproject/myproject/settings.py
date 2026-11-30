"""
Basic Django project settings.
"""

from pathlib import Path

# Define the project base directory (the folder containing manage.py)
BASE_DIR = Path(__file__).resolve(strict=True).parent.parent

# Secret key for the project (do not use in production)
SECRET_KEY = 'django-insecure-1234567890'

# Debug mode – enabled for development
DEBUG = True

ALLOWED_HOSTS = []

# Install the apps required by the project
INSTALLED_APPS = [
    'django.contrib.admin',             # Django admin panel
    'django.contrib.auth',              # User authentication
    'django.contrib.contenttypes',      # Content types system
    'django.contrib.sessions',          # Django sessions framework
    'django.contrib.messages',          # Django messages framework
    'django.contrib.staticfiles',       # Static files handling
    'app',                              # Our custom app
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

ROOT_URLCONF = 'myproject.urls'

# Template configuration
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Directory for global templates
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,  # Automatically look for templates in app folders
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',  # Adds the user object to the context
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# Database settings – using SQLite for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation (default settings)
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

# Localization – setting the Ukrainian language
LANGUAGE_CODE = 'uk-ua'

TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Path for static files
STATIC_URL = '/static/'