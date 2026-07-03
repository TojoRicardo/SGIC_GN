"""
Models for evidence app
Modèles pour la gestion des preuves et rapports scientifiques
"""
from django.db import models
from django.contrib.auth import get_user_model
from investigation.models import Enquete

User = get_user_model()


class TypePreuve(models.Model):
    """Types de preuves"""
    nom = models.CharField(max_length=200, verbose_name="Nom")
    code = models.CharField(max_length=50, unique=True, verbose_name="Code")
    categorie = models.CharField(max_length=100, verbose_name="Catégorie")
    description = models.TextField(blank=True, verbose_name="Description")
    necessite_analyse = models.BooleanField(default=False, verbose_name="Nécessite une analyse scientifique")
    
    class Meta:
        verbose_name = "Type de Preuve"
        verbose_name_plural = "Types de Preuves"
        ordering = ['categorie', 'nom']
    
    def __str__(self):
        return f"{self.nom} ({self.code})"


class Preuve(models.Model):
    """Représente une preuve dans une enquête"""
    STATUS_CHOICES = [
        ('COLLECTEE', 'Collectée'),
        ('EN_ANALYSE', 'En analyse'),
        ('ANALYSEE', 'Analysée'),
        ('ARCHIVEE', 'Archivée'),
    ]
    
    enquete = models.ForeignKey(
        Enquete,
        on_delete=models.CASCADE,
        related_name='preuves',
        verbose_name="Enquête"
    )
    type_preuve = models.ForeignKey(
        TypePreuve,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Type de preuve"
    )
    
    numero_preuve = models.CharField(max_length=100, unique=True, verbose_name="Numéro de preuve")
    description = models.TextField(verbose_name="Description")
    
    # Collecte
    date_collecte = models.DateTimeField(verbose_name="Date de collecte")
    lieu_collecte = models.CharField(max_length=300, verbose_name="Lieu de collecte")
    collecte_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='preuves_collectees',
        verbose_name="Collectée par"
    )
    
    # Chaîne de possession
    chaine_possession = models.TextField(verbose_name="Chaîne de possession")
    
    # Stockage
    lieu_stockage = models.CharField(max_length=300, blank=True, verbose_name="Lieu de stockage")
    conditions_stockage = models.TextField(blank=True, verbose_name="Conditions de stockage")
    
    # Fichiers
    photo = models.ImageField(upload_to='evidence/photos/', blank=True, null=True, verbose_name="Photo")
    fichier = models.FileField(upload_to='evidence/files/', blank=True, null=True, verbose_name="Fichier")
    
    # Statut
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='COLLECTEE',
        verbose_name="Statut"
    )
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Preuve"
        verbose_name_plural = "Preuves"
        ordering = ['-date_collecte']
    
    def __str__(self):
        return f"{self.numero_preuve} - {self.description[:50]}"


class RapportScientifique(models.Model):
    """Rapport d'analyse scientifique d'une preuve"""
    TYPE_ANALYSE_CHOICES = [
        ('ADN', 'Analyse ADN'),
        ('EMPREINTES', 'Empreintes digitales'),
        ('BALISTIQUE', 'Balistique'),
        ('TOXICOLOGIE', 'Toxicologie'),
        ('BIOLOGIQUE', 'Analyse biologique'),
        ('CHIMIQUE', 'Analyse chimique'),
        ('NUMERIQUE', 'Analyse numérique'),
        ('AUTRE', 'Autre'),
    ]
    
    preuve = models.ForeignKey(
        Preuve,
        on_delete=models.CASCADE,
        related_name='rapports',
        verbose_name="Preuve"
    )
    
    numero_rapport = models.CharField(max_length=100, unique=True, verbose_name="Numéro de rapport")
    type_analyse = models.CharField(max_length=20, choices=TYPE_ANALYSE_CHOICES, verbose_name="Type d'analyse")
    
    # Analyse
    date_debut_analyse = models.DateTimeField(verbose_name="Date début analyse")
    date_fin_analyse = models.DateTimeField(null=True, blank=True, verbose_name="Date fin analyse")
    analyste = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='rapports_analyses',
        verbose_name="Analyste"
    )
    laboratoire = models.CharField(max_length=200, blank=True, verbose_name="Laboratoire")
    
    # Résultats
    resultats = models.TextField(verbose_name="Résultats")
    conclusions = models.TextField(verbose_name="Conclusions")
    methodologie = models.TextField(blank=True, verbose_name="Méthodologie")
    
    # Documents
    rapport_pdf = models.FileField(
        upload_to='evidence/reports/',
        blank=True,
        null=True,
        verbose_name="Rapport PDF"
    )
    fichiers_annexes = models.FileField(
        upload_to='evidence/annexes/',
        blank=True,
        null=True,
        verbose_name="Fichiers annexes"
    )
    
    # Validation
    valide = models.BooleanField(default=False, verbose_name="Validé")
    valide_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='rapports_valides',
        verbose_name="Validé par"
    )
    date_validation = models.DateTimeField(null=True, blank=True, verbose_name="Date de validation")
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Rapport Scientifique"
        verbose_name_plural = "Rapports Scientifiques"
        ordering = ['-date_debut_analyse']
    
    def __str__(self):
        return f"{self.numero_rapport} - {self.type_analyse}"

