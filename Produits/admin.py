from django.contrib import admin

from .models import *

# Enregistrement des modèles dans l'interface d'administration de Django
admin.site.register(Customer)   
admin.site.register(Categories)
admin.site.register(Produits)
admin.site.register(Vente)
admin.site.register(Facture_Client)  

# Register your models here.
