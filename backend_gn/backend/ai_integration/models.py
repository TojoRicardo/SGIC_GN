"""
Models for ai_integration app
Modèles pour l'intégration IA et les analyses prédictives
"""
from django.db import models
from django.contrib.auth import get_user_model
from investigation.models import Enquete
from criminal.models import Criminal

User = get_user_model()


class PredictionIA(models.Model):
    """Prédiction générée par l'IA"""
    TYPE_CHOICES = [
        ('ZONE_RISQUE', 'Zone à risque'),
        ('PATTERN_CRIMINEL', 'Pattern criminel'),
        ('RECIDIVE', 'Risque de récidive'),
        ('LIEN_ENQUETES', 'Lien entre enquêtes'),
        ('IDENTIFICATION', 'Identification suspect'),
    ]
    
    type_prediction = models.CharField(max_length=30, choices=TYPE_CHOICES, verbose_name="Type de prédiction")
    titre = models.CharField(max_length=300, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    
    # Données d'entrée
    donnees_entree = models.JSONField(verbose_name="Données d'entrée")
    
    # Résultats
    resultat = models.JSONField(verbose_name="Résultat")
    score_confiance = models.FloatField(verbose_name="Score de confiance (0-1)")
    
    # Modèle utilisé
    modele_ia = models.CharField(max_length=200, verbose_name="Modèle IA utilisé")
    version_modele = models.CharField(max_length=50, verbose_name="Version du modèle")
    
    # Relations
    enquete = models.ForeignKey(
        Enquete,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='predictions',
        verbose_name="Enquête"
    )
    criminel = models.ForeignKey(
        Criminal,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='predictions',
        verbose_name="Criminel"
    )
    
    # Validation
    validee = models.BooleanField(default=False, verbose_name="Validée")
    validee_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='predictions_validees',
        verbose_name="Validée par"
    )
    
    # Métadonnées
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='predictions_created'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Prédiction IA"
        verbose_name_plural = "Prédictions IA"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_type_prediction_display()} - {self.titre}"


class ResultatAnalyse(models.Model):
    """Résultat d'une analyse IA approfondie"""
    TYPE_ANALYSE_CHOICES = [
        ('PATTERN_DETECTION', 'Détection de patterns'),
        ('CLUSTERING', 'Regroupement (Clustering)'),
        ('CORRELATION', 'Analyse de corrélation'),
        ('ANOMALY_DETECTION', 'Détection d\'anomalies'),
        ('TEXT_ANALYSIS', 'Analyse de texte'),
        ('NETWORK_ANALYSIS', 'Analyse de réseau'),
    ]
    
    type_analyse = models.CharField(max_length=30, choices=TYPE_ANALYSE_CHOICES, verbose_name="Type d'analyse")
    titre = models.CharField(max_length=300, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    
    # Paramètres d'analyse
    parametres = models.JSONField(verbose_name="Paramètres")
    dataset_utilise = models.TextField(verbose_name="Dataset utilisé")
    
    # Résultats
    resultats = models.JSONField(verbose_name="Résultats")
    visualisations = models.JSONField(default=dict, verbose_name="Données de visualisation")
    
    # Métriques de performance
    accuracy = models.FloatField(null=True, blank=True, verbose_name="Précision")
    precision = models.FloatField(null=True, blank=True, verbose_name="Précision")
    recall = models.FloatField(null=True, blank=True, verbose_name="Rappel")
    f1_score = models.FloatField(null=True, blank=True, verbose_name="F1 Score")
    
    # Fichiers
    rapport_pdf = models.FileField(
        upload_to='ai_integration/reports/',
        blank=True,
        null=True,
        verbose_name="Rapport PDF"
    )
    
    # Métadonnées
    analyste = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Analyste"
    )
    date_analyse = models.DateTimeField(auto_now_add=True, verbose_name="Date d'analyse")
    duree_execution = models.IntegerField(null=True, blank=True, verbose_name="Durée d'exécution (secondes)")
    
    class Meta:
        verbose_name = "Résultat d'Analyse"
        verbose_name_plural = "Résultats d'Analyses"
        ordering = ['-date_analyse']
    
    def __str__(self):
        return f"{self.get_type_analyse_display()} - {self.titre}"

