from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_interface, name='chat'),
    path('api/chat/', views.chat_api, name='chat_api'),
]
from django.contrib import admin

# --- PERSONNALISATION DE L'ADMIN (WHITE LABEL) ---
admin.site.site_header = "WIE ENICarthage Ops"       # En haut de la page de login
admin.site.site_title = "WIE Admin Portal"           # Dans l'onglet du navigateur
admin.site.index_title = "Tableau de Bord Exécutif"  # Titre de la page d'accueil admin
