"""
Models for biometrics app
Modèles pour la gestion des données biométriques
"""
from django.db import models
from django.contrib.auth import get_user_model
from criminal.models import Criminal

User = get_user_model()


class Empreinte(models.Model):
    """Empreinte digitale"""
    TYPE_CHOICES = [
        ('POUCE_DROIT', 'Pouce droit'),
        ('INDEX_DROIT', 'Index droit'),
        ('MAJEUR_DROIT', 'Majeur droit'),
        ('ANNULAIRE_DROIT', 'Annulaire droit'),
        ('AURICULAIRE_DROIT', 'Auriculaire droit'),
        ('POUCE_GAUCHE', 'Pouce gauche'),
        ('INDEX_GAUCHE', 'Index gauche'),
        ('MAJEUR_GAUCHE', 'Majeur gauche'),
        ('ANNULAIRE_GAUCHE', 'Annulaire gauche'),
        ('AURICULAIRE_GAUCHE', 'Auriculaire gauche'),
    ]
    
    criminel = models.ForeignKey(
        Criminal,
        on_delete=models.CASCADE,
        related_name='empreintes',
        verbose_name="Criminel"
    )
    
    type_doigt = models.CharField(max_length=30, choices=TYPE_CHOICES, verbose_name="Type de doigt")
    image_empreinte = models.ImageField(
        upload_to='biometrics/fingerprints/',
        verbose_name="Image de l'empreinte"
    )
    
    # Données biométriques encodées
    donnees_encodees = models.TextField(verbose_name="Données encodées")
    hash_empreinte = models.CharField(max_length=256, verbose_name="Hash de l'empreinte")
    
    # Qualité de l'empreinte
    qualite = models.IntegerField(default=0, verbose_name="Qualité (0-100)")
    
    # Métadonnées
    date_capture = models.DateTimeField(auto_now_add=True, verbose_name="Date de capture")
    capture_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Capturée par"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Empreinte"
        verbose_name_plural = "Empreintes"
        unique_together = ['criminel', 'type_doigt']
    
    def __str__(self):
        return f"{self.criminel} - {self.get_type_doigt_display()}"


class PhotoCriminelle(models.Model):
    """Photo d'identité d'un criminel"""
    TYPE_CHOICES = [
        ('FACE', 'Face'),
        ('PROFIL_GAUCHE', 'Profil gauche'),
        ('PROFIL_DROIT', 'Profil droit'),
        ('SCENE_CRIME', 'Scène de crime'),
        ('SURVEILLANCE', 'Surveillance'),
    ]
    
    criminel = models.ForeignKey(
        Criminal,
        on_delete=models.CASCADE,
        related_name='photos',
        verbose_name="Criminel"
    )
    
    type_photo = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type de photo")
    image = models.ImageField(upload_to='biometrics/photos/', verbose_name="Image")
    
    # Encodage facial pour la reconnaissance
    encodage_facial = models.TextField(blank=True, verbose_name="Encodage facial")
    points_faciaux = models.JSONField(default=dict, verbose_name="Points faciaux")
    
    # Contexte
    date_prise = models.DateTimeField(auto_now_add=True, verbose_name="Date de prise")
    lieu_prise = models.CharField(max_length=300, blank=True, verbose_name="Lieu de prise")
    prise_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Prise par"
    )
    
    description = models.TextField(blank=True, verbose_name="Description")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Photo Criminelle"
        verbose_name_plural = "Photos Criminelles"
        ordering = ['-date_prise']
    
    def __str__(self):
        return f"{self.criminel} - {self.get_type_photo_display()}"


class ReconnaissanceFaciale(models.Model):
    """Résultat de reconnaissance faciale"""
    photo_recherchee = models.ImageField(
        upload_to='biometrics/searches/',
        verbose_name="Photo recherchée"
    )
    
    # Résultats
    correspondances_trouvees = models.ManyToManyField(
        Criminal,
        through='CorrespondanceFaciale',
        related_name='reconnaissances',
        verbose_name="Correspondances trouvées"
    )
    
    # Recherche
    date_recherche = models.DateTimeField(auto_now_add=True, verbose_name="Date de recherche")
    recherche_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Recherche par"
    )
    
    # Contexte
    enquete = models.ForeignKey(
        'investigation.Enquete',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Enquête"
    )
    
    notes = models.TextField(blank=True, verbose_name="Notes")
    
    class Meta:
        verbose_name = "Reconnaissance Faciale"
        verbose_name_plural = "Reconnaissances Faciales"
        ordering = ['-date_recherche']
    
    def __str__(self):
        return f"Recherche du {self.date_recherche.strftime('%d/%m/%Y %H:%M')}"


class CorrespondanceFaciale(models.Model):
    """Correspondance entre une recherche et un criminel"""
    reconnaissance = models.ForeignKey(
        ReconnaissanceFaciale,
        on_delete=models.CASCADE,
        verbose_name="Reconnaissance"
    )
    criminel = models.ForeignKey(
        Criminal,
        on_delete=models.CASCADE,
        verbose_name="Criminel"
    )
    photo_correspondante = models.ForeignKey(
        PhotoCriminelle,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Photo correspondante"
    )
    
    # Score de correspondance
    score_confiance = models.FloatField(verbose_name="Score de confiance (0-1)")
    distance_euclidienne = models.FloatField(verbose_name="Distance euclidienne")
    
    # Validation
    validee = models.BooleanField(default=False, verbose_name="Validée")
    validee_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='correspondances_validees',
        verbose_name="Validée par"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Correspondance Faciale"
        verbose_name_plural = "Correspondances Faciales"
        ordering = ['-score_confiance']
    
    def __str__(self):
        return f"{self.criminel} - Score: {self.score_confiance:.2f}"

