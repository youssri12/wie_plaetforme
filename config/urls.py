from django.contrib import admin
from django.urls import path, include
from django.conf import settings             # Pour accéder aux variables MEDIA_URL et MEDIA_ROOT
from django.conf.urls.static import static   # Pour créer l'URL des images

urlpatterns = [
    # 1. L'interface d'administration (http://127.0.0.1:8000/admin/)
    path('admin/', admin.site.urls),

    # 2. Les routes de notre application principale (Accueil, Quiz, Login...)
    # On inclut le fichier urls.py qui se trouve dans apps/core/
    path('', include('apps.core.urls')),
]

# --- IMPORTANT : Configuration pour afficher les images (Mode Développement) ---
# Sans ces lignes, Django n'affichera pas les images uploadées (Erreur 404 sur les photos)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)