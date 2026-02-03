import json
from django.shortcuts import render
from django.http import JsonResponse
import google.generativeai as genai
from django.views.decorators.csrf import csrf_exempt

# Configurez votre clé ici
genai.configure(api_key="AIzaSyCRzR4lJdaBxibDy4D3QwMLmBZtqKkTN9s")


def chat_interface(request):
    # Affiche simplement la page HTML vide au début
    return render(request, 'chat.html')


@csrf_exempt  # Pour simplifier le test (à sécuriser plus tard)
def chat_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_msg = data.get('message')

        # Le cerveau de l'IA
        try:
            model = genai.GenerativeModel('gemini-pro')
            chat = model.start_chat(history=[])

            # Context pour WIE ENICarthage
            context = f"Tu es l'IA du club WIE ENICarthage. Réponds de façon inspirante, courte et avec des emojis à : {user_msg}"

            response = chat.send_message(context)
            ai_response = response.text
        except:
            # Réponse de secours si pas d'internet ou pas de clé
            ai_response = "✨ Je réfléchis à ta question géniale... (Vérifie ma clé API !)"

        return JsonResponse({'response': ai_response})

    return JsonResponse({'error': 'Invalid request'}, status=400)