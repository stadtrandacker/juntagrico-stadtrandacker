"""
Django settings for stadtrandacker project.
"""

import os
from pathlib import Path

from juntagrico import defaults

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('JUNTAGRICO_SECRET_KEY')

DEBUG = os.environ.get("JUNTAGRICO_DEBUG", 'False')=='True'

ALLOWED_HOSTS = ['stadtrandacker.juntagrico.science', 'localhost','mein.stadtrandacker.ch']

ADMINS = (
    ('Admin', os.environ.get('JUNTAGRICO_ADMIN_EMAIL')),
)
MANAGERS = ADMINS

# Application definition

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.sites',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'juntagrico.apps.JuntagricoAdminConfig',
    'stadtrandacker',
    'juntagrico_pulse',
    'juntagrico',
    'import_export',
    'impersonate',
    'crispy_forms',
    'adminsortable2',
    'polymorphic',
    'crispy_bootstrap4',
    'django_select2',
    'djrichtextfield',
]

ROOT_URLCONF = 'stadtrandacker.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'OPTIONS': {
            'context_processors': [
                'django.contrib.auth.context_processors.auth',
                'django.template.context_processors.debug',
                'django.template.context_processors.i18n',
                'django.template.context_processors.media',
                'django.template.context_processors.static',
                'django.template.context_processors.tz',
                'django.template.context_processors.request',
                'django.contrib.messages.context_processors.messages',
                'juntagrico.context_processors.vocabulary',
            ],
            'debug' : DEBUG,
        },
    },
]

WSGI_APPLICATION = 'stadtrandacker.wsgi.application'

# HTTP

MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'juntagrico.middleware.RequirePasswordChangeMiddleware',
    'juntagrico_pulse.middleware.RequireSurveyCompletionMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'impersonate.middleware.ImpersonateMiddleware',
    'django.contrib.sites.middleware.CurrentSiteMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # must stay last
]

# Only send cookies over HTTPS
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': os.environ.get('JUNTAGRICO_DATABASE_ENGINE','django.db.backends.sqlite3'), 
        'NAME': os.environ.get('JUNTAGRICO_DATABASE_NAME','stadtrandacker.db'), 
        'USER': os.environ.get('JUNTAGRICO_DATABASE_USER'), #''junatagrico', # The following settings are not used with sqlite3:
        'PASSWORD': os.environ.get('JUNTAGRICO_DATABASE_PASSWORD'), #''junatagrico',
        'HOST': os.environ.get('JUNTAGRICO_DATABASE_HOST'), #'localhost', # Empty for localhost through domain sockets or '127.0.0.1' for localhost through TCP.
        'PORT': os.environ.get('JUNTAGRICO_DATABASE_PORT', False), #''', # Set to empty string for default.
    }
}

# Email

EMAIL_BACKEND = 'juntagrico.backends.email.EmailBackend'
EMAIL_HOST = os.environ.get('JUNTAGRICO_EMAIL_HOST')
EMAIL_HOST_USER = os.environ.get('JUNTAGRICO_EMAIL_USER')
EMAIL_HOST_PASSWORD = os.environ.get('JUNTAGRICO_EMAIL_PASSWORD')
EMAIL_PORT = int(os.environ.get('JUNTAGRICO_EMAIL_PORT', '25'))
EMAIL_USE_TLS = os.environ.get('JUNTAGRICO_EMAIL_TLS', 'False')=='True'
EMAIL_USE_SSL = os.environ.get('JUNTAGRICO_EMAIL_SSL', 'False')=='True'

# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'de'

DJRICHTEXTFIELD_CONFIG = defaults.richtextfield_config(LANGUAGE_CODE)

TIME_ZONE = 'Europe/Zurich'

USE_I18N = True

USE_TZ = True

# If you set this to False, Django will not format dates, numbers and
# calendars according to the current locale.
USE_L10N = True

DATE_INPUT_FORMATS =['%d.%m.%Y']

# File Uploads

MEDIA_ROOT = 'media/'

# Static files (CSS, JavaScript, Images)
# django.contrib.staticfiles
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
    # Juntagrico's generated files (depot lists). On hosting infrastructure V3 the
    # container is read-only, except for /code/internal_files/.
    "internal": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
        "OPTIONS": {"location": BASE_DIR / "internal_files"},
    },
}

# django.contrib.sites Settings

SITE_ID = 1


# django.contrib.auth Settings

AUTHENTICATION_BACKENDS = (
    'juntagrico.util.auth.AuthenticateWithEmail',
    'django.contrib.auth.backends.ModelBackend'
)

LOGIN_REDIRECT_URL = "/"

# Enforce strong passwords for admins/staff ("Admins" and "Mitarbeiter") only.
# Affected users must set a new password on their next login if theirs does not
# meet the criteria (see RequirePasswordChangeMiddleware above).
AUTH_PASSWORD_VALIDATORS = [{
    'NAME': 'juntagrico.password_validation.StaffOnlyPasswordValidator',
    'OPTIONS': {
        'validators': defaults.password_validators,
    }
}]


# impersonate Settings

# Only members of the group "impersonators" may impersonate (superusers too must
# be in that group), and only accounts without any permissions, groups or
# coordinator roles can be impersonated.
allow_impersonate = defaults.allow_group('impersonators')

IMPERSONATE = {
    'REDIRECT_URL': '/my/profile',
    'CUSTOM_ALLOW': 'stadtrandacker.settings.allow_impersonate',
    'CUSTOM_USER_QUERYSET': 'juntagrico.defaults.unprivileged_only',
}


# crispy_form Settings

CRISPY_TEMPLATE_PACK = 'bootstrap4'


# import_export Settings

IMPORT_EXPORT_EXPORT_PERMISSION_CODE = 'view'


# juntagrico Settings

WHITELIST_EMAILS = []


def whitelist_email_from_env(var_env_name):
    email = os.environ.get(var_env_name)
    if email:
        WHITELIST_EMAILS.append(email.replace('@gmail.com', r'(\+\S+)?@gmail.com'))


if DEBUG is True:
    for key in os.environ.keys():
        if key.startswith("JUNTAGRICO_EMAIL_WHITELISTED"):
            whitelist_email_from_env(key)

ORGANISATION_NAME = "Stadtrandacker gGmbH"
ORGANISATION_LONG_NAME = "Stadtrandacker gGmbH"
ORGANISATION_ADDRESS = {"name":"Stadtrandacker gGmbH", 
            "street" : "Hagenbuchrain",
            "number" : "100",
            "zip" : "8047",
            "city" : "Zürich",
            "extra" : ""}
ORGANISATION_BANK_CONNECTION = {"PC" : "-",
            "IBAN" : "-",
            "BIC" : "-",
            "NAME" : "-",
            "ESR" : ""}
ENABLE_SHARES = False
SHARE_PRICE = "0"

CONTACTS = {
    "general": "info@stadtrandacker.ch"
}
ORGANISATION_WEBSITE = {
    'name': "Stadtrandacker",
    'url': "https://www.stadtrandacker.ch/"
}
STYLES = {'static': ['stadtrandacker/css/customize.css']}
