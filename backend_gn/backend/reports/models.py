"""
Models for reports app
Modèles pour la gestion des rapports et statistiques
"""
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Rapport(models.Model):
    """Rapport généré par le système"""
    TYPE_CHOICES = [
        ('STATISTIQUES', 'Statistiques générales'),
        ('ENQUETE', 'Rapport d\'enquête'),
        ('CRIMINELS', 'Rapport criminels'),
        ('BIOMETRIE', 'Rapport biométrique'),
        ('PERFORMANCE', 'Rapport de performance'),
        ('PERIODIQUE', 'Rapport périodique'),
    ]
    
    FORMAT_CHOICES = [
        ('PDF', 'PDF'),
        ('EXCEL', 'Excel'),
        ('CSV', 'CSV'),
        ('JSON', 'JSON'),
    ]
    
    titre = models.CharField(max_length=300, verbose_name="Titre")
    type_rapport = models.CharField(max_length=30, choices=TYPE_CHOICES, verbose_name="Type de rapport")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Période couverte
    date_debut = models.DateField(null=True, blank=True, verbose_name="Date début")
    date_fin = models.DateField(null=True, blank=True, verbose_name="Date fin")
    
    # Paramètres
    parametres = models.JSONField(default=dict, verbose_name="Paramètres")
    filtres = models.JSONField(default=dict, verbose_name="Filtres appliqués")
    
    # Données
    donnees = models.JSONField(default=dict, verbose_name="Données du rapport")
    
    # Fichiers générés
    format_sortie = models.CharField(max_length=10, choices=FORMAT_CHOICES, default='PDF')
    fichier = models.FileField(
        upload_to='reports/generated/',
        blank=True,
        null=True,
        verbose_name="Fichier généré"
    )
    
    # Métadonnées
    genere_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='rapports_generes',
        verbose_name="Généré par"
    )
    date_generation = models.DateTimeField(auto_now_add=True, verbose_name="Date de génération")
    duree_generation = models.IntegerField(null=True, blank=True, verbose_name="Durée de génération (secondes)")
    
    class Meta:
        verbose_name = "Rapport"
        verbose_name_plural = "Rapports"
        ordering = ['-date_generation']
    
    def __str__(self):
        return f"{self.titre} - {self.date_generation.strftime('%d/%m/%Y')}"


class Statistique(models.Model):
    """Statistiques du système"""
    CATEGORIE_CHOICES = [
        ('CRIMINELS', 'Criminels'),
        ('ENQUETES', 'Enquêtes'),
        ('INFRACTIONS', 'Infractions'),
        ('PREUVES', 'Preuves'),
        ('UTILISATEURS', 'Utilisateurs'),
        ('SYSTEME', 'Système'),
    ]
    
    PERIODE_CHOICES = [
        ('JOUR', 'Journalière'),
        ('SEMAINE', 'Hebdomadaire'),
        ('MOIS', 'Mensuelle'),
        ('TRIMESTRE', 'Trimestrielle'),
        ('ANNEE', 'Annuelle'),
    ]
    
    categorie = models.CharField(max_length=30, choices=CATEGORIE_CHOICES, verbose_name="Catégorie")
    nom_metrique = models.CharField(max_length=200, verbose_name="Nom de la métrique")
    valeur = models.FloatField(verbose_name="Valeur")
    
    # Période
    periode = models.CharField(max_length=20, choices=PERIODE_CHOICES, verbose_name="Période")
    date_periode = models.DateField(verbose_name="Date de la période")
    
    # Métadonnées
    metadonnees = models.JSONField(default=dict, verbose_name="Métadonnées")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Statistique"
        verbose_name_plural = "Statistiques"
        ordering = ['-date_periode', 'categorie']
        unique_together = ['categorie', 'nom_metrique', 'periode', 'date_periode']
    
    def __str__(self):
        return f"{self.nom_metrique} - {self.date_periode}"

