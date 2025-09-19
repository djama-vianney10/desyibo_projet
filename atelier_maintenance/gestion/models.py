

from django.db import models
from django.contrib.auth.models import User

class Direction(models.Model):
    nom = models.CharField(max_length=100)

class SousDirection(models.Model):
    nom = models.CharField(max_length=100)
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE)

class Service(models.Model):
    nom = models.CharField(max_length=100)
    sous_direction = models.ForeignKey(SousDirection, on_delete=models.CASCADE)


class Personnel(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)

class Technicien(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)


class TypeEquipement(models.Model):
    nom = models.CharField(max_length=100)

class Equipement(models.Model):
    numero_serie = models.CharField(max_length=100, unique=True)
    nom = models.CharField(max_length=100)
    type_equipement = models.ForeignKey(TypeEquipement, on_delete=models.SET_NULL, null=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    affecte_a = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True)


class EtatDemande(models.Model):
    libelle = models.CharField(max_length=50)

class DemandeIntervention(models.Model):
    description = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    etat = models.ForeignKey(EtatDemande, on_delete=models.PROTECT)
    demandeur = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True, related_name='demandes_faites')
    equipement = models.ForeignKey(Equipement, on_delete=models.SET_NULL, null=True)
    technicien_assigne = models.ForeignKey(Technicien, on_delete=models.SET_NULL, null=True)
    date_cloture = models.DateTimeField(null=True)
