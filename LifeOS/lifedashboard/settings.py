"""
Django settings for lifedashboard project.

Production-ready settings with Persian language support and RTL layout.
"""

from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-change-this-in-production-use-env-variable')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'False').lower() in ('1', 'true', 'yes')

# Allow configuring hosts via environment variable (comma separated)
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '*').split(',') if os.environ.get('ALLOWED_HOSTS') else ['*']

# Use dj-database-url in production if DATABASE_URL is provided
import dj_database_url
DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    DATABASES = {'default': dj_database_url.parse(DATABASE_URL, conn_max_age=600)}


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Custom apps
    'accounts',
    'dashboard',
    'activities',
    'notes',
    'goals',
    'games',
    'quotes',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Serve static files efficiently
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',  # For Persian language support
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Static files storage for production (compressed + manifest)
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

ROOT_URLCONF = 'lifedashboard.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'dashboard.context_processors.dashboard_context',  # Custom context processor
            ],
        },
    },
]

WSGI_APPLICATION = 'lifedashboard.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

import warnings

# If DATABASE_URL is provided we already set DATABASES above using dj-database-url.
# Otherwise, pick a sensible default based on environment:
# - In development (DEBUG=True) keep the project-local db.sqlite3
# - In production (DEBUG=False) prefer a writable path (/tmp/db.sqlite3) to avoid permission issues
if DATABASE_URL:
    # DATABASES already configured earlier
    pass
else:
    default_db_name = os.environ.get('DATABASE_FILE')
    if not default_db_name:
        if DEBUG:
            default_db_name = str(BASE_DIR / 'db.sqlite3')
        else:
            # Many PaaS containers have read-only app dirs; use /tmp which is writable
            default_db_name = os.environ.get('DATABASE_FILE', '/tmp/db.sqlite3')
            warnings.warn('No DATABASE_URL set and running in production (DEBUG=False); falling back to /tmp/db.sqlite3. Consider configuring a proper database (Postgres) and set DATABASE_URL.')

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': default_db_name,
        }
    }

    # Ensure the sqlite DB file is creatable/writable; otherwise fallback to in-memory DB
    try:
        if DATABASES['default']['NAME'] not in (':memory:', ''):
            db_path = DATABASES['default']['NAME']
            db_dir = os.path.dirname(db_path)
            if db_dir and not os.path.exists(db_dir):
                os.makedirs(db_dir, exist_ok=True)
            # try to create the file if it doesn't exist
            with open(db_path, 'a'):
                pass
    except Exception as e:
        warnings.warn(f"Failed to create sqlite DB at {DATABASES['default']['NAME']}: {e}; falling back to in-memory database.")
        DATABASES['default']['NAME'] = ':memory:'



# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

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


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'fa'  # Persian/Farsi

LANGUAGES = [
    ('fa', 'Persian'),
]

TIME_ZONE = 'Asia/Tehran'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static', BASE_DIR / 'design_references']  # include design reference images for styling
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom user model (if needed, using default for now)
# AUTH_USER_MODEL = 'accounts.CustomUser'

# Login URLs
# Use the accounts login view by name so redirects go to the real login page
LOGIN_URL = 'accounts:login'
LOGIN_REDIRECT_URL = 'dashboard:index'  # After login, go to dashboard
LOGOUT_REDIRECT_URL = 'dashboard:home'  # After logout, go to home page

# Session settings
SESSION_COOKIE_AGE = 86400  # 24 hours

# Allow toggling of registration UI/features (set False to hide registration)
ALLOW_REGISTRATION = True

