"""
Extended models for criminal app - Nouveaux modèles détaillés
À fusionner avec models.py existant
"""
from django.db import models
from django.contrib.auth import get_user_model
import uuid

User = get_user_model()


class CriminalFicheCriminelle(models.Model):
    """Fiche criminelle complète et détaillée"""
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    numero_fiche = models.CharField(max_length=20, unique=True)
    
    # Identité
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    nom_jeune_fille = models.CharField(max_length=100, blank=True, null=True)
    surnom = models.CharField(max_length=100, blank=True, null=True)
    alias = models.JSONField(default=list, blank=True)  # Liste d'alias
    
    # Naissance
    date_naissance = models.DateField(blank=True, null=True)
    lieu_naissance = models.CharField(max_length=200, blank=True, null=True)
    nationalite = models.CharField(max_length=100, blank=True, null=True)
    nationalite_secondaire = models.CharField(max_length=100, blank=True, null=True)
    
    # Caractéristiques personnelles
    sexe = models.CharField(max_length=1, choices=[('M', 'Masculin'), ('F', 'Féminin')], blank=True, null=True)
    situation_familiale = models.CharField(max_length=20, blank=True, null=True)
    nombre_enfants = models.IntegerField(default=0)
    
    # Adresses
    adresse_actuelle = models.TextField(blank=True, null=True)
    ville_actuelle = models.CharField(max_length=100, blank=True, null=True)
    code_postal_actuel = models.CharField(max_length=10, blank=True, null=True)
    pays_actuel = models.CharField(max_length=100, default='Algérie')
    adresse_naissance = models.TextField(blank=True, null=True)
    adresses_precedentes = models.JSONField(default=list, blank=True)
    
    # Profession
    profession = models.CharField(max_length=200, blank=True, null=True)
    employeur = models.CharField(max_length=200, blank=True, null=True)
    adresse_travail = models.TextField(blank=True, null=True)
    revenus_declares = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    
    # Caractéristiques physiques
    taille = models.IntegerField(blank=True, null=True, help_text="en cm")
    poids = models.IntegerField(blank=True, null=True, help_text="en kg")
    couleur_yeux = models.CharField(max_length=20, blank=True, null=True)
    couleur_cheveux = models.CharField(max_length=20, blank=True, null=True)
    signes_particuliers = models.TextField(blank=True, null=True)
    tatouages = models.TextField(blank=True, null=True)
    cicatrices = models.TextField(blank=True, null=True)
    
    # Statut
    statut = models.ForeignKey(
        'referentiels.RefStatutFiche',
        on_delete=models.SET_DEFAULT,
        default=1
    )
    niveau_danger = models.IntegerField(default=1, help_text="De 1 à 10")
    confidentiel = models.BooleanField(default=False)
    niveau_confidentialite = models.CharField(
        max_length=20,
        default='STANDARD',
        choices=[
            ('PUBLIC', 'Public'),
            ('STANDARD', 'Standard'),
            ('CONFIDENTIEL', 'Confidentiel'),
            ('SECRET', 'Secret')
        ]
    )
    
    # QR Code
    qr_code_uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    qr_code_path = models.TextField(blank=True, null=True)
    qr_code_expire_at = models.DateTimeField(blank=True, null=True)
    
    # Métadonnées
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    derniere_consultation = models.DateTimeField(blank=True, null=True)
    nombre_consultations = models.IntegerField(default=0)
    
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='fiches_criminelles_creees'
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='fiches_criminelles_modifiees'
    )
    
    # Versioning
    version = models.IntegerField(default=1)
    checksum = models.CharField(max_length=255, blank=True, null=True)
    donnees_supplementaires = models.JSONField(default=dict, blank=True)
    
    class Meta:
        verbose_name = "Fiche Criminelle Complète"
        verbose_name_plural = "Fiches Criminelles Complètes"
        ordering = ['-date_creation']
        indexes = [
            models.Index(fields=['numero_fiche']),
            models.Index(fields=['nom', 'prenom']),
            models.Index(fields=['statut']),
        ]
    
    def __str__(self):
        return f"{self.numero_fiche} - {self.nom} {self.prenom}"


class CriminalTypeInfraction(models.Model):
    """Types d'infractions détaillés"""
    code = models.CharField(max_length=20, unique=True)
    libelle = models.CharField(max_length=200)
    type_infraction = models.ForeignKey(
        'referentiels.RefTypeInfraction',
        on_delete=models.SET_NULL,
        null=True
    )
    gravite = models.IntegerField(default=1, help_text="De 1 (faible) à 10 (grave)")
    description = models.TextField(blank=True, null=True)
    peine_minimale = models.CharField(max_length=100, blank=True, null=True)
    peine_maximale = models.CharField(max_length=100, blank=True, null=True)
    article_loi = models.CharField(max_length=50, blank=True, null=True)
    actif = models.BooleanField(default=True)
    couleur = models.CharField(max_length=7, default='#6c757d')
    
    class Meta:
        verbose_name = "Type d'Infraction Détaillé"
        verbose_name_plural = "Types d'Infractions Détaillés"
        ordering = ['-gravite', 'libelle']
    
    def __str__(self):
        return f"{self.code} - {self.libelle}"


class CriminalInfraction(models.Model):
    """Infraction détaillée avec procédure judiciaire"""
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    fiche_criminelle = models.ForeignKey(
        CriminalFicheCriminelle,
        on_delete=models.CASCADE,
        related_name='infractions'
    )
    type_infraction = models.ForeignKey(
        CriminalTypeInfraction,
        on_delete=models.SET_NULL,
        null=True
    )
    numero_affaire = models.CharField(max_length=50, blank=True, null=True)
    
    # Détails de l'infraction
    date_infraction = models.DateField()
    heure_infraction = models.TimeField(blank=True, null=True)
    lieu_infraction = models.TextField()
    ville_infraction = models.CharField(max_length=100, blank=True, null=True)
    code_postal_infraction = models.CharField(max_length=10, blank=True, null=True)
    
    description = models.TextField()
    circonstances = models.TextField(blank=True, null=True)
    mode_operatoire = models.TextField(blank=True, null=True)
    
    # Personnes impliquées
    complices = models.TextField(blank=True, null=True)
    victimes = models.TextField(blank=True, null=True)
    temoins = models.TextField(blank=True, null=True)
    
    # Plainte
    plainte_deposee = models.BooleanField(default=False)
    date_plainte = models.DateField(blank=True, null=True)
    numero_plainte = models.CharField(max_length=50, blank=True, null=True)
    
    # Procédure judiciaire
    tribunal = models.CharField(max_length=200, blank=True, null=True)
    juge_instruction = models.CharField(max_length=200, blank=True, null=True)
    avocat = models.CharField(max_length=200, blank=True, null=True)
    statut_affaire = models.ForeignKey(
        'referentiels.RefStatutAffaire',
        on_delete=models.SET_DEFAULT,
        default=1
    )
    
    # Jugement
    date_jugement = models.DateField(blank=True, null=True)
    decision_justice = models.TextField(blank=True, null=True)
    peine_prononcee = models.CharField(max_length=500, blank=True, null=True)
    
    # Aspects financiers
    montant_amende = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    prejudice_estime = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    dommages_interets = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    
    # Métadonnées
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='infractions_detaillees_creees'
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='infractions_detaillees_modifiees'
    )
    
    # Données complémentaires
    pieces_conviction = models.JSONField(default=dict, blank=True)
    expertises = models.JSONField(default=dict, blank=True)
    donnees_supplementaires = models.JSONField(default=dict, blank=True)
    
    class Meta:
        verbose_name = "Infraction Détaillée"
        verbose_name_plural = "Infractions Détaillées"
        ordering = ['-date_infraction']
        indexes = [
            models.Index(fields=['numero_affaire']),
            models.Index(fields=['date_infraction']),
            models.Index(fields=['statut_affaire']),
        ]
    
    def __str__(self):
        return f"{self.numero_affaire} - {self.type_infraction}"

