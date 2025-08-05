from django.urls import path
from .views import *
urlpatterns = [
    path('', home, name='home'),  # Assurez-vous que la vue 'home' est définie dans views.py

]