"""
Models for referentiels app
Modèles pour les tables de référence du système
"""
from django.db import models


class RefStatutFiche(models.Model):
    """Statut d'une fiche criminelle"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du statut")
    description = models.TextField(blank=True, verbose_name="Description")
    ordre = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Statut de Fiche"
        verbose_name_plural = "Statuts de Fiches"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class RefTypeInfraction(models.Model):
    """Type d'infraction"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    ordre = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type d'Infraction"
        verbose_name_plural = "Types d'Infractions"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class RefStatutAffaire(models.Model):
    """Statut d'une affaire judiciaire"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du statut")
    description = models.TextField(blank=True, verbose_name="Description")
    ordre = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Statut d'Affaire"
        verbose_name_plural = "Statuts d'Affaires"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class RefTypePhoto(models.Model):
    """Type de photo"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    ordre = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Photo"
        verbose_name_plural = "Types de Photos"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class RefTypeRapport(models.Model):
    """Type de rapport"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    ordre = models.IntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Rapport"
        verbose_name_plural = "Types de Rapports"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class RefFormatRapport(models.Model):
    """Format de rapport (PDF, Excel, etc.)"""
    nom = models.CharField(max_length=20, unique=True, verbose_name="Nom du format")
    extension = models.CharField(max_length=10, blank=True, verbose_name="Extension")
    mime_type = models.CharField(max_length=100, blank=True, verbose_name="MIME Type")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Format de Rapport"
        verbose_name_plural = "Formats de Rapports"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class RefTypeNotification(models.Model):
    """Type de notification"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    icone = models.CharField(max_length=50, blank=True, verbose_name="Icône")
    couleur = models.CharField(max_length=7, default='#6c757d', verbose_name="Couleur")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Notification"
        verbose_name_plural = "Types de Notifications"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class RefStatutCompte(models.Model):
    """Statut d'un compte utilisateur"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du statut")
    description = models.TextField(blank=True, verbose_name="Description")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Statut de Compte"
        verbose_name_plural = "Statuts de Comptes"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class RefTypeSession(models.Model):
    """Type de session utilisateur"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    duree_max_minutes = models.IntegerField(default=30, verbose_name="Durée maximale (minutes)")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Session"
        verbose_name_plural = "Types de Sessions"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class RefTypeBiometrie(models.Model):
    """Type de donnée biométrique"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Biométrie"
        verbose_name_plural = "Types de Biométrie"
        ordering = ['nom']

    def __str__(self):
        return self.nom


class RefTypePrediction(models.Model):
    """Type de prédiction IA"""
    nom = models.CharField(max_length=50, unique=True, verbose_name="Nom du type")
    description = models.TextField(blank=True, verbose_name="Description")
    modele_ia = models.CharField(max_length=100, blank=True, verbose_name="Modèle IA associé")
    actif = models.BooleanField(default=True, verbose_name="Actif")

    class Meta:
        verbose_name = "Type de Prédiction"
        verbose_name_plural = "Types de Prédictions"
        ordering = ['nom']

    def __str__(self):
        return self.nom

