from django.shortcuts import render
from .models import *
"""il contient les vues de votre application Django. Les vues sont responsables de la logique de traitement des requêtes HTTP et de la génération des réponses.
Chaque vue est généralement associée à une URL spécifique et peut renvoyer des données au format"""
# Create your views here.


def home(request):
    """Vue pour la page d'accueil."""
    donnees  = Produits.objects.all() 
    context = {
        'donnees': donnees
    }

    return render(request, 'home.html',context)