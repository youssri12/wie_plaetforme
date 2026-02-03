"""
Django settings for config project.
Modifié pour WIE ENICarthage Platform (Architecture PRO + Unfold Admin)
ADAPTÉ POUR PYTHONANYWHERE
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from django.templatetags.static import static

# 1. Charger les variables d'environnement
# Sur PythonAnywhere, assurez-vous que le fichier .env est bien présent à la racine
load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. CONFIGURATION DE L'ARCHITECTURE "APPS"
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-cle-par-defaut-pour-dev')

# =========================================================
# ### MODIFICATION HOSTING 1 : SECURITE ###
# =========================================================
# En production, on met False. Si vous avez un bug, remettez True temporairement.
DEBUG = False

# =========================================================
# ### MODIFICATION HOSTING 2 : DOMAINES AUTORISÉS ###
# =========================================================
# '*' permet à votre site de s'afficher sur n'importe quel domaine (ex: votre-nom.pythonanywhere.com)
ALLOWED_HOSTS = ['*']


# Application definition
INSTALLED_APPS = [
    # --- ADMIN UI (UNFOLD) - DOIT ÊTRE EN PREMIER ---
    "unfold",
    "unfold.contrib.filters",
    "unfold.contrib.forms",

    # --- APPS DJANGO STANDARDS ---
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # --- NOS APPS PERSONNALISÉES (WIE) ---
    'apps.core.apps.CoreConfig',
    'ai_assistant',
    'mentorship',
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

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'apps/core/templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]

# Internationalization
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Tunis'
USE_I18N = True
USE_TZ = True

# =========================================================
# ### MODIFICATION HOSTING 3 : FICHIERS STATIQUES ###
# =========================================================
STATIC_URL = '/static/'

# Dossier où vous mettez vos CSS/Images persos en développement
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static'),]

# Dossier où PythonAnywhere va chercher les fichiers finaux (après collectstatic)
# C'est ce chemin qu'il faudra renseigner dans l'onglet "Web" > "Static Files"
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Redirections Login
LOGIN_REDIRECT_URL = 'index'
LOGOUT_REDIRECT_URL = 'index'
LOGIN_URL = 'login'

# Email Config (Gmail SMTP)
# ATTENTION : Ne laissez jamais le mot de passe en clair ici pour GitHub !
# Utilisez os.getenv('EMAIL_HOST_PASSWORD')
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre.adresse.email@gmail.com'
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', 'ojqr fxyx ltle jtut')
DEFAULT_FROM_EMAIL = 'IEEE WIE ENICarthage <votre.adresse.email@gmail.com>'


# =========================================================
# CONFIGURATION PRO DASHBOARD (STYLE SAAS / VERCEL)
# =========================================================

def dashboard_callback(request, context):
    """
    Génère les KPIs (Chiffres clés) pour le tableau de bord Admin.
    """
    from django.utils import timezone

    total_members = 0
    articles_pending = 0
    next_events = 0

    try:
        from apps.core.models import Profile, Article, Event
        # On entoure de try/except car si la migration n'est pas faite, ça plante
        if 'core_profile' in connection.introspection.table_names():
            total_members = Profile.objects.count()
            articles_pending = Article.objects.filter(is_approved=False).count()
            next_events = Event.objects.filter(date__gte=timezone.now()).count()
    except Exception:
        pass

    context.update({
        "site_header": "WIE PLATFORM",
        "site_title": "WIE Admin",
        "kpi": [
            {
                "title": "Membres Actifs",
                "metric": total_members,
                "footer": "Communauté WIE",
                "icon": "groups",
                "color": "indigo",
            },
            {
                "title": "Modération",
                "metric": articles_pending,
                "footer": "Articles à relire",
                "icon": "pending_actions",
                "color": "rose",
            },
            {
                "title": "Agenda",
                "metric": next_events,
                "footer": "Événements futurs",
                "icon": "calendar_month",
                "color": "teal",
            },
        ]
    })
    return context


UNFOLD = {
    "SITE_TITLE": "WIE ENICarthage",
    "SITE_HEADER": "WIE DASHBOARD",
    "SITE_URL": "/",
    "COLORS": {
        "primary": {
            "50": "#f5f3ff",
            "100": "#ede9fe",
            "200": "#ddd6fe",
            "300": "#c4b5fd",
            "400": "#a78bfa",
            "500": "#8b5cf6",
            "600": "#7c3aed",
            "700": "#6d28d9",
            "800": "#5b21b6",
            "900": "#4c1d95",
            "950": "#2e1065",
        },
    },
    "SITE_ICON": {
        "light": lambda request: static("img/logo-wie.png"),
        "dark": lambda request: static("img/logo-wie.png"),
    },
    "SITE_LOGO": {
        "light": lambda request: static("img/logo-wie.png"),
        "dark": lambda request: static("img/logo-wie.png"),
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Vue d'ensemble",
                "separator": True,
                "items": [
                    {"title": "Tableau de Bord", "icon": "dashboard", "link": "admin:index"},
                    {"title": "Voir le site live", "icon": "laptop_chromebook", "link": "index"},
                ],
            },
            {
                "title": "Gestion de Contenu",
                "separator": True,
                "items": [
                    {"title": "Articles & Blog", "icon": "article", "link": "admin:core_article_changelist"},
                    {"title": "Événements (Timeline)", "icon": "event_note", "link": "admin:core_event_changelist"},
                    {"title": "Annonces & Logs", "icon": "campaign", "link": "admin:core_announcement_changelist"},
                ],
            },
            {
                "title": "Communauté & Team",
                "separator": True,
                "items": [
                    {"title": "Membres & Profils", "icon": "person_search", "link": "admin:auth_user_changelist"},
                    {"title": "Officiers (Bureau)", "icon": "badge", "link": "admin:core_officer_changelist"},
                    {"title": "Quiz & Questions", "icon": "quiz", "link": "admin:core_question_changelist"},
                ],
            },
            {
                "title": "Système",
                "separator": True,
                "items": [
                    {"title": "Groupes & Permissions", "icon": "lock_person", "link": "admin:auth_group_changelist"},
                ],
            },
        ],
    },
    "STYLES": [
        lambda request: static("css/admin_pro.css"),
    ],
    "DASHBOARD_CALLBACK": "config.settings.dashboard_callback",
}