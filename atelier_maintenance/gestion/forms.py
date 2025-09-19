# gestion/forms.py

from django import forms
from .models import DemandeIntervention, Personnel, Equipement, Technicien, EtatDemande

class DemandeInterventionForm(forms.ModelForm):
    class Meta:
        model = DemandeIntervention
        fields = [
            'description',
            'demandeur',
            'equipement',
            'technicien_assigne',
            'etat'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['demandeur'].queryset = Personnel.objects.all().order_by('nom')
        self.fields['equipement'].queryset = Equipement.objects.all().order_by('nom')
        self.fields['technicien_assigne'].queryset = Technicien.objects.all().order_by('nom')
        self.fields['etat'].queryset = EtatDemande.objects.all().order_by('libelle')
        self.fields['technicien_assigne'].required = False

        from django import forms
from .models import Personnel, Equipement, DemandeIntervention, Technicien, Direction, SousDirection, Service, TypeEquipement

# Formulaire pour ajouter un nouveau 'Personnel'
class PersonnelForm(forms.ModelForm):
    class Meta:
        model = Personnel
        fields = ['nom', 'prenom', 'service']

# Formulaire pour ajouter un nouvel 'Équipement'
class EquipementForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = ['numero_serie', 'nom', 'type_equipement', 'service', 'affecte_a']


 

# Formulaire pour ajouter un nouveau 'Technicien'
class TechnicienForm(forms.ModelForm):
    class Meta:
        model = Technicien
        fields = ['nom', 'prenom']

# Formulaire pour ajouter une nouvelle 'Direction'
class DirectionForm(forms.ModelForm):
    class Meta:
        model = Direction
        fields = ['nom']

# Formulaire pour ajouter une nouvelle 'SousDirection'
class SousDirectionForm(forms.ModelForm):
    class Meta:
        model = SousDirection
        fields = ['nom', 'direction']

# Formulaire pour ajouter un nouveau 'Service'
class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['nom', 'sous_direction']

# Formulaire pour ajouter un nouveau 'TypeEquipement'
class TypeEquipementForm(forms.ModelForm):
    class Meta:
        model = TypeEquipement
        fields = ['nom']