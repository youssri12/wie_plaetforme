from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.models import User, Group
from django.db import models
from django.utils.html import format_html

# --- IMPORTS UNFOLD ---
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import action, display
from unfold.contrib.forms.widgets import WysiwygWidget
from unfold.contrib.filters.admin import (
    RangeNumericFilter,
    SingleNumericFilter,
    TextFilter
)

# Vos modèles
from .models import Event, EventImage, Article, Profile, Officer, Announcement, Question, Experience

# =========================================================
# 1. SETUP DE BASE (User & Group)
# =========================================================
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    list_display = ("username", "email", "is_staff", "last_login_styled")

    @display(description="Dernière connexion", label=True)
    def last_login_styled(self, obj):
        return obj.last_login


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


# =========================================================
# 2. ARTICLES
# =========================================================
@admin.register(Article)
class ArticleAdmin(ModelAdmin):
    list_display = ('title', 'author_avatar', 'created_at', 'status_badge')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('title', 'content')

    formfield_overrides = {
        models.TextField: {"widget": WysiwygWidget},
    }

    actions = ['make_published', 'make_rejected']

    @action(description='✅ Valider et Publier')
    def make_published(self, request, queryset):
        queryset.update(is_approved=True)
        self.message_user(request, "Articles publiés avec succès !")

    @action(description='❌ Rejeter (Remettre en brouillon)')
    def make_rejected(self, request, queryset):
        queryset.update(is_approved=False)
        self.message_user(request, "Articles remis en brouillon.")

    @display(description="Statut", label={
        True: "success",
        False: "warning"
    })
    def status_badge(self, obj):
        return "Publié" if obj.is_approved else "En attente"

    @display(description="Auteur")
    def author_avatar(self, obj):
        return f"{obj.author.username}"


# =========================================================
# 3. PROFILS
# =========================================================
@admin.register(Profile)
class ProfileAdmin(ModelAdmin):
    list_display = ('user_info', 'points_progress', 'bio_preview')
    search_fields = ('user__username', 'user__email')
    ordering = ('-points',)

    def user_info(self, obj):
        return obj.user.username

    user_info.short_description = "Membre"

    def points_progress(self, obj):
        percent = min((obj.points / 1000) * 100, 100)
        color = "bg-green-500" if percent > 50 else "bg-blue-500"
        return format_html(
            '''
            <div style="width: 100%; display: flex; align-items: center; gap: 10px;">
                <span style="font-weight: bold; width: 30px;">{}</span>
                <div style="flex-grow: 1; background-color: #e5e7eb; border-radius: 9999px; height: 8px;">
                    <div style="width: {}%; height: 100%; border-radius: 9999px;" class="{}"></div>
                </div>
            </div>
            ''',
            obj.points, percent, color
        )

    points_progress.short_description = "Score WIE"

    def bio_preview(self, obj):
        return obj.bio[:40] + "..." if obj.bio else "-"

    bio_preview.short_description = "Biographie"


# =========================================================
# 4. OFFICIERS
# =========================================================
@admin.register(Officer)
class OfficerAdmin(ModelAdmin):
    list_display = ('avatar_preview', 'name', 'role', 'linkedin_btn')
    search_fields = ('name', 'role')

    def avatar_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 40px; height: 40px; border-radius: 50%; object-fit: cover; border: 2px solid #ddd;" />',
                obj.image.url
            )
        return "👤"

    avatar_preview.short_description = "Photo"

    def linkedin_btn(self, obj):
        if obj.linkedin_url:
            return format_html(
                '<a href="{}" target="_blank" class="text-blue-600 hover:text-blue-800">Voir Profil &rarr;</a>',
                obj.linkedin_url
            )
        return "-"

    linkedin_btn.short_description = "LinkedIn"


# =========================================================
# 5. ÉVÉNEMENTS (CORRIGÉ)
# =========================================================

class EventImageInline(TabularInline):
    model = EventImage
    extra = 1
    max_num = 6
    tab = True


@admin.register(Event)
class EventAdmin(ModelAdmin):
    # 'show_in_archives' est un champ direct du modèle, pas besoin de configuration spéciale
    list_display = ('title', 'date_styled', 'show_in_archives', 'location')
    list_editable = ('show_in_archives',)
    list_filter = ('date', 'show_in_archives')
    search_fields = ('title', 'description')

    inlines = [EventImageInline]

    @display(description="Date", label=True)
    def date_styled(self, obj):
        return obj.date


# =========================================================
# 6. ANNONCES
# =========================================================
@admin.register(Announcement)
class AnnouncementAdmin(ModelAdmin):
    list_display = ('title', 'date_posted')
    search_fields = ('title', 'content')


# =========================================================
# 7. QUIZ
# =========================================================
@admin.register(Question)
class QuestionAdmin(ModelAdmin):
    list_display = ('text', 'points_badge', 'correct_answer')
    list_filter = ('points', 'correct_answer')

    @display(description="Difficulté (Points)", label={
        10: "info",
        20: "warning",
        50: "danger",
    })
    def points_badge(self, obj):
        return f"{obj.points} pts"


# =========================================================
# 8. EXPERIENCES
# =========================================================
@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    # J'ai retiré 'role' et ajouté 'created_at' qui existe vraiment
    list_display = ('name', 'email', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('name', 'email', 'message')
    actions = ['approve_experiences']

    def approve_experiences(self, request, queryset):
        queryset.update(is_approved=True)
    approve_experiences.short_description = "Approuver les expériences sélectionnées"

    def avatar_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 40px; height: 40px; border-radius: 8px; object-fit: cover; border: 1px solid #777;" />',
                obj.image.url
            )
        return "📝"

    avatar_preview.short_description = "Photo"