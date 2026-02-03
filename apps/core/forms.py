from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
# On met l'import du modèle ici, tout en haut, pour éviter les erreurs d'indentation
from .models import Article

# --- FORMULAIRE D'INSCRIPTION ---
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-pink-500 transition',
        'placeholder': 'ex: membre@enicarthage.tn'
    }))

    class Meta:
        model = User
        fields = ['username', 'email']

    def __init__(self, *args, **kwargs):
        super(UserRegisterForm, self).__init__(*args, **kwargs)
        # Style pour tous les champs
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class': 'w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-pink-500 transition'
            })

# --- FORMULAIRE DE SOUMISSION D'ARTICLE ---
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full bg-[#150a25] border border-purple-500/30 rounded text-white p-3 focus:border-pink-500 focus:outline-none placeholder-gray-500',
                'placeholder': 'Subject / Title'
            }),
            'content': forms.Textarea(attrs={
                'class': 'w-full bg-[#150a25] border border-purple-500/30 rounded text-white p-3 h-40 focus:border-pink-500 focus:outline-none placeholder-gray-500',
                'placeholder': 'Log Data / Story...'
            }),
            'image': forms.FileInput(attrs={
                'class': 'w-full text-gray-400 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-pink-600 file:text-white hover:file:bg-pink-700'
            })
        }
# forms.py
from django import forms
from .models import Experience

class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ['name', 'email', 'message', 'photo']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full bg-black/50 border border-gray-600 text-white p-2 rounded focus:border-pink-500 focus:outline-none font-mono', 'placeholder': 'CODENAME / NAME'}),
            'email': forms.EmailInput(attrs={'class': 'w-full bg-black/50 border border-gray-600 text-white p-2 rounded focus:border-pink-500 focus:outline-none font-mono', 'placeholder': 'CONTACT_LINK'}),
            'message': forms.Textarea(attrs={'class': 'w-full bg-black/50 border border-gray-600 text-white p-2 rounded focus:border-pink-500 focus:outline-none font-mono', 'rows': 4, 'placeholder': 'LOG ENTRY...'}),
            'photo': forms.FileInput(attrs={'class': 'w-full text-gray-400 text-sm file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-pink-600 file:text-white hover:file:bg-pink-700'}),
        }