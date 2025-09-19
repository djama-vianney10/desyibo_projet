# gestion/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('demande/creer/', views.creer_demande_intervention, name='creer_demande'),
    path('demandes/', views.liste_demandes, name='liste_demandes'),
]


urlpatterns = [
    # URLs pour l'ajout
    path('ajouter/direction/', views.ajouter_direction, name='ajouter_direction'),
    path('ajouter/sous-direction/', views.ajouter_sous_direction, name='ajouter_sous_direction'),
    path('ajouter/service/', views.ajouter_service, name='ajouter_service'),
    path('ajouter/personnel/', views.ajouter_personnel, name='ajouter_personnel'),
    path('ajouter/type-equipement/', views.ajouter_type_equipement, name='ajouter_type_equipement'),
    path('ajouter/equipement/', views.ajouter_equipement, name='ajouter_equipement'),
    path('ajouter/technicien/', views.ajouter_technicien, name='ajouter_technicien'),
    path('creer/demande/', views.creer_demande_intervention, name='creer_demande'),

    # URLs pour les listes
    path('demandes/', views.liste_demandes, name='liste_demandes'),
    path('personnels/', views.liste_personnels, name='liste_personnels'),
    path('equipements/', views.liste_equipements, name='liste_equipements'),
    path('techniciens/', views.liste_techniciens, name='liste_techniciens'),
    path('directions/', views.liste_directions, name='liste_directions'),
    path('sous-directions/', views.liste_sous_directions, name='liste_sous_directions'),
    path('services/', views.liste_services, name='liste_services'),
    path('types-equipement/', views.liste_types_equipement, name='liste_types_equipement'),
]