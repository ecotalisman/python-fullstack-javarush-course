"""
Django project settings.
"""

from pathlib import Path

# Define the project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key used for cryptographic signing (replace with your own key in production)
SECRET_KEY = 'django-insecure-zaminy_te_na_spravzhniy_sekretnyy_klyuch'

# Debug mode enabled for development
DEBUG = True

# Allowed hosts (empty list for development)
ALLOWED_HOSTS = []

# Application registration
INSTALLED_APPS = [
    'django.contrib.admin',         # Django admin panel
    'django.contrib.auth',          # Authentication system
    'django.contrib.contenttypes',  # Content types system
    'django.contrib.sessions',      # Sessions framework
    'django.contrib.messages',      # Messages framework
    'django.contrib.staticfiles',   # Static files
    'products',                     # Our products app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',            # Application security
    'django.contrib.sessions.middleware.SessionMiddleware',       # Session handling
    'django.middleware.common.CommonMiddleware',                  # Basic HTTP settings
    'django.middleware.csrf.CsrfViewMiddleware',                  # CSRF attack protection
    'django.contrib.auth.middleware.AuthenticationMiddleware',    # User authentication
    'django.contrib.messages.middleware.MessageMiddleware',       # Message processing
    'django.middleware.clickjacking.XFrameOptionsMiddleware',     # Protection against iframe attacks
]

# Root URL configuration
ROOT_URLCONF = 'myproject.urls'

# Template settings
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Additional template paths can be added here if needed
        'DIRS': [],
        'APP_DIRS': True,  # Look for templates in each app's templates folder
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

# WSGI application for deployment
WSGI_APPLICATION = 'myproject.wsgi.application'

# Database settings (SQLite for convenience)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite engine
        'NAME': BASE_DIR / 'db.sqlite3',         # Database file
    }
}

# Password validators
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

# Localization
LANGUAGE_CODE = 'uk-ua'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# URL for static files
STATIC_URL = 'static/'

# Default field type for model auto fields
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'