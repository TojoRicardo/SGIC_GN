# pylint: disable=import-error
from django.db import models
from django.conf import settings
import uuid


class IAReconnaissanceFaciale(models.Model):
    """
    Résultats de reconnaissance faciale générés par le module d'intelligence artificielle.
    Compare une image d'entrée avec la base de données des criminels.
    """
    image_analysee = models.ImageField(upload_to='ia/reconnaissance/')
    criminel_identifie = models.ForeignKey(
        'Criminel.CriminalFicheCriminelle',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resultats_reconnaissance_ia'
    )
    score_confiance = models.FloatField(verbose_name="Score de confiance (%)")
    date_analyse = models.DateTimeField(auto_now_add=True, verbose_name="Date d'analyse")
    analyse_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Analysé par'
    )
    statut = models.CharField(
        max_length=50,
        choices=[
            ('correspondance_trouvee', 'Correspondance trouvée'),
            ('aucune_correspondance', 'Aucune correspondance'),
            ('en_attente', 'En attente de validation'),
        ],
        default='en_attente',
        verbose_name="Statut de l'analyse"
    )

    class Meta:
        db_table = 'ia_reconnaissance_faciale'
        verbose_name = 'Analyse IA - Reconnaissance faciale'
        verbose_name_plural = 'Analyses IA - Reconnaissances faciales'
        ordering = ['-date_analyse']

    def __str__(self):
        if self.criminel_identifie:
            return f"Match {self.criminel_identifie.nom_complet} ({self.score_confiance}%)"
        return f"Analyse IA du {self.date_analyse.strftime('%d/%m/%Y %H:%M')}"


class IAAnalyseStatistique(models.Model):
    """
    Analyses statistiques effectuées par le module IA :
    - taux de récidive
    - répartition géographique
    - typologie de crimes
    - détection de tendances
    """
    titre = models.CharField(max_length=255, verbose_name="Titre de l'analyse")
    description = models.TextField(verbose_name="Description de l'analyse")
    date_generation = models.DateTimeField(auto_now_add=True, verbose_name='Date de génération')
    donnees_source = models.JSONField(verbose_name='Données sources utilisées (JSON)')
    resultat = models.JSONField(verbose_name='Résultats analytiques (JSON)')
    genere_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Généré par'
    )

    class Meta:
        db_table = 'ia_analyse_statistique'
        verbose_name = 'Analyse statistique IA'
        verbose_name_plural = 'Analyses statistiques IA'
        ordering = ['-date_generation']

    def __str__(self):
        return f"{self.titre} ({self.date_generation.strftime('%d/%m/%Y')})"


class IAMatchBiometrique(models.Model):
    """
    Enregistre les correspondances trouvées automatiquement par l'IA :
    empreintes, visages, ou autres données biométriques.
    """
    type_match = models.CharField(
        max_length=50,
        choices=[
            ('visage', 'Reconnaissance faciale'),
            ('empreinte', 'Reconnaissance dactyloscopique'),
        ],
        verbose_name='Type de correspondance'
    )
    criminel_source = models.ForeignKey(
        'Criminel.CriminalFicheCriminelle',
        on_delete=models.CASCADE,
        related_name='matches_source'
    )
    criminel_correspondant = models.ForeignKey(
        'Criminel.CriminalFicheCriminelle',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='matches_correspondants'
    )
    pourcentage_similarite = models.FloatField(verbose_name='Taux de similarité (%)')
    date_detection = models.DateTimeField(auto_now_add=True, verbose_name='Date de détection')
    valide_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Validé par'
    )
    statut_validation = models.CharField(
        max_length=50,
        choices=[
            ('valide', 'Validé'),
            ('rejete', 'Rejeté'),
            ('en_attente', 'En attente')
        ],
        default='en_attente',
        verbose_name='Statut de validation'
    )

    class Meta:
        db_table = 'ia_match_biometrique'
        verbose_name = 'Correspondance biométrique IA'
        verbose_name_plural = 'Correspondances biométriques IA'
        ordering = ['-date_detection']

    def __str__(self):
        return f"{self.type_match.capitalize()} - Similarité : {self.pourcentage_similarite}%"


class IAPrediction(models.Model):
    """
    Table pour les analyses prédictives des comportements ou risques criminels.
    """
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    fiche_criminelle = models.ForeignKey(
        'Criminel.CriminalFicheCriminelle',
        on_delete=models.CASCADE,
        related_name='predictions'
    )
    type_prediction = models.CharField(
        max_length=100,
        choices=[
            ('recidive', 'Risque de récidive'),
            ('zone_risque', 'Zone à risque'),
            ('profil_dangerosite', 'Profil de dangerosité'),
            ('association_criminelle', 'Probabilité d\'association criminelle'),
        ],
        verbose_name='Type de prédiction'
    )
    resultat_prediction = models.JSONField(default=dict)
    score_confiance = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    date_generation = models.DateTimeField(auto_now_add=True)
    genere_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    observations = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'ia_prediction'
        verbose_name = "Analyse prédictive IA"
        verbose_name_plural = "Analyses prédictives IA"

    def __str__(self):
        return f"{self.fiche_criminelle.numero_fiche} - {self.type_prediction}"


class IAPattern(models.Model):
    """
    Représente un schéma ou un comportement criminel détecté par l'IA.
    Exemple : même mode opératoire, même zone, même période, etc.
    """
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    nom_pattern = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    type_pattern = models.CharField(
        max_length=100,
        choices=[
            ('modus_operandi', 'Mode opératoire'),
            ('zone_criminelle', 'Zone géographique'),
            ('periode', 'Période temporelle'),
            ('profil', 'Profil comportemental'),
        ],
        verbose_name="Type de schéma détecté"
    )
    frequence = models.IntegerField(default=0)
    niveau_risque = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    donnees_sources = models.JSONField(default=dict, blank=True)
    date_detection = models.DateTimeField(auto_now_add=True)
    detecte_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'ia_pattern'
        verbose_name = "Schéma criminel détecté"
        verbose_name_plural = "Schémas criminels détectés"

    def __str__(self):
        return self.nom_pattern


class IACorrelation(models.Model):
    """
    Table reliant plusieurs entités (criminels, infractions, zones, etc.)
    lorsqu'une corrélation est détectée automatiquement.
    """
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    criminels = models.ManyToManyField(
        'Criminel.CriminalFicheCriminelle',
        related_name='correlations'
    )
    infractions = models.ManyToManyField(
        'Criminel.CriminalInfraction',
        related_name='correlations',
        blank=True
    )
    pattern_associe = models.ForeignKey(
        IAPattern,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='correlations'
    )
    type_correlation = models.CharField(
        max_length=100,
        choices=[
            ('lieu', 'Même lieu'),
            ('temps', 'Même période'),
            ('modus_operandi', 'Même modus operandi'),
            ('complice', 'Liens de complicité'),
            ('profil', 'Profil comportemental similaire'),
        ],
        verbose_name="Type de corrélation"
    )
    degre_correlation = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    resume = models.TextField(blank=True, null=True)
    date_detection = models.DateTimeField(auto_now_add=True)
    analyse_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'ia_correlation'
        verbose_name = "Corrélation IA"
        verbose_name_plural = "Corrélations IA"

    def __str__(self):
        return f"Corrélation {self.type_correlation} - {self.degre_correlation}%"
