import os
from pathlib import Path

# Define the project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key (in production be sure to replace it with a real, secret one)
SECRET_KEY = 'django-insecure-REPLACE_WITH_REAL_KEY'

# In debug mode
DEBUG = True

ALLOWED_HOSTS = []

# Installed Django apps and our "articles" app
INSTALLED_APPS = [
    'django.contrib.admin',          # Django admin app
    'django.contrib.auth',           # Authentication system
    'django.contrib.contenttypes',   # Content types system
    'django.contrib.sessions',       # Session handling
    'django.contrib.messages',       # Messages framework
    'django.contrib.staticfiles',    # Static files handling
    'articles',                      # Our app for working with articles
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',       # Application security
    'django.contrib.sessions.middleware.SessionMiddleware',  # Session handling
    'django.middleware.common.CommonMiddleware',             # Common HTTP request operations
    'django.middleware.csrf.CsrfViewMiddleware',             # CSRF attack protection
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # User authentication
    'django.contrib.messages.middleware.MessageMiddleware',     # Message processing
    'django.middleware.clickjacking.XFrameOptionsMiddleware',   # Clickjacking protection
]

ROOT_URLCONF = 'myproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # By default Django looks for templates in app folders if APP_DIRS=True
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',      # Debug information in templates
                'django.template.context_processors.request',    # Request object available in templates
                'django.contrib.auth.context_processors.auth',   # Information about the authenticated user
                'django.contrib.messages.context_processors.messages',  # Messages framework
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# Database configuration: using SQLite for simpler development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite database engine
        'NAME': BASE_DIR / 'db.sqlite3',  # Database file
    }
}

# Password validation settings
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

# Internationalization and localization
LANGUAGE_CODE = 'uk-ua'  # Ukrainian language
TIME_ZONE = 'UTC'
USE_I18N = True   # Enable internationalization
USE_TZ = True     # Use time zones

# Static files settings (CSS, JavaScript, images)
STATIC_URL = 'static/'