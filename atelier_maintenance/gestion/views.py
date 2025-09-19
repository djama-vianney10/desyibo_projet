from django.shortcuts import render, redirect, get_object_or_404
from .models import (
    Personnel, Equipement, DemandeIntervention, Technicien, Direction,
    SousDirection, Service, TypeEquipement, EtatDemande
)
from .forms import (
    PersonnelForm, EquipementForm, DemandeInterventionForm, TechnicienForm,
    DirectionForm, SousDirectionForm, ServiceForm, TypeEquipementForm
)

# --- Vues pour les formulaires d'ajout ---

def ajouter_direction(request):
    """Permet d'ajouter une nouvelle Direction."""
    if request.method == 'POST':
        form = DirectionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_directions')
    else:
        form = DirectionForm()
    return render(request, 'gestion/ajouter_direction.html', {'form': form})

def ajouter_sous_direction(request):
    """Permet d'ajouter une nouvelle Sous-Direction."""
    if request.method == 'POST':
        form = SousDirectionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_sous_directions')
    else:
        form = SousDirectionForm()
    return render(request, 'gestion/ajouter_sous_direction.html', {'form': form})

def ajouter_service(request):
    """Permet d'ajouter un nouveau Service."""
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_services')
    else:
        form = ServiceForm()
    return render(request, 'gestion/ajouter_service.html', {'form': form})

def ajouter_personnel(request):
    """Permet d'ajouter un nouveau Personnel."""
    if request.method == 'POST':
        form = PersonnelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_personnels')
    else:
        form = PersonnelForm()
    return render(request, 'gestion/ajouter_personnel.html', {'form': form})

def ajouter_type_equipement(request):
    """Permet d'ajouter un nouveau Type d'Équipement."""
    if request.method == 'POST':
        form = TypeEquipementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_types_equipement')
    else:
        form = TypeEquipementForm()
    return render(request, 'gestion/ajouter_type_equipement.html', {'form': form})

def ajouter_equipement(request):
    """Permet d'ajouter un nouvel Équipement."""
    if request.method == 'POST':
        form = EquipementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_equipements')
    else:
        form = EquipementForm()
    return render(request, 'gestion/ajouter_equipement.html', {'form': form})

def ajouter_technicien(request):
    """Permet d'ajouter un nouveau Technicien."""
    if request.method == 'POST':
        form = TechnicienForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_techniciens')
    else:
        form = TechnicienForm()
    return render(request, 'gestion/ajouter_technicien.html', {'form': form})

def creer_demande_intervention(request):
    """Vue pour créer une nouvelle demande d'intervention."""
    if request.method == 'POST':
        form = DemandeInterventionForm(request.POST)
        if form.is_valid():
            demande = form.save(commit=False)
            etat_en_attente, created = EtatDemande.objects.get_or_create(libelle="En attente")
            demande.etat = etat_en_attente
            demande.save()
            return redirect('liste_demandes')
    else:
        form = DemandeInterventionForm()
    return render(request, 'gestion/creer_demande.html', {'form': form})

# --- Vues pour lister les objets ---

def liste_demandes(request):
    # ... (logique de votre vue)
    return render(request, 'gestion/liste_demandes.html', {'context_data': 'valeur'})

def liste_personnels(request):
    """Affiche la liste de tout le personnel."""
    personnels = Personnel.objects.all()
    return render(request, 'gestion/liste_personnels.html', {'personnels': personnels})

def liste_equipements(request):
    """Affiche la liste de tous les équipements."""
    equipements = Equipement.objects.all()
    return render(request, 'gestion/liste_equipements.html', {'equipements': equipements})

def liste_techniciens(request):
    """Affiche la liste de tous les techniciens."""
    techniciens = Technicien.objects.all()
    return render(request, 'gestion/liste_techniciens.html', {'techniciens': techniciens})

def liste_directions(request):
    """Affiche la liste de toutes les directions."""
    directions = Direction.objects.all()
    return render(request, 'gestion/liste_directions.html', {'directions': directions})

def liste_sous_directions(request):
    """Affiche la liste de toutes les sous-directions."""
    sous_directions = SousDirection.objects.all()
    return render(request, 'gestion/liste_sous_directions.html', {'sous_directions': sous_directions})

def liste_services(request):
    """Affiche la liste de tous les services."""
    services = Service.objects.all()
    return render(request, 'gestion/liste_services.html', {'services': services})

def liste_types_equipement(request):
    """Affiche la liste de tous les types d'équipement."""
    types_equipement = TypeEquipement.objects.all()
    return render(request, 'gestion/liste_types_equipement.html', {'types_equipement': types_equipement})