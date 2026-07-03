"""
Modèles conformes aux recommandations INTERPOL (IFRS - INTERPOL Facial Recognition System)

Standards respectés:
- ISO/IEC 19794-5:2011 (Format d'images faciales)
- ISO/IEC 30107-3:2017 (Détection de présentation d'attaque)
- ISO/IEC 30137-1:2019 (Logs de reconnaissance judiciaire)
- INTERPOL IFRS Best Practices
- RGPD/GDPR (Protection des données biométriques)
"""

from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import hashlib
import json
import uuid

User = get_user_model()


class Person(models.Model):
    """
    Profil biométrique d'une personne (conforme INTERPOL IFRS)
    Représente un sujet dans le système de reconnaissance faciale
    """
    # Identifiants
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name='UUID unique'
    )
    matricule = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Matricule/Numéro de dossier',
        help_text='Identifiant unique du sujet (ex: FC-2024-001)'
    )
    full_name = models.CharField(
        max_length=255,
        verbose_name='Nom complet',
        help_text='Nom et prénom du sujet'
    )
    
    # Métadonnées INTERPOL
    interpol_reference = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Référence INTERPOL',
        help_text='Numéro de référence INTERPOL si applicable'
    )
    nationality = models.CharField(
        max_length=3,
        blank=True,
        null=True,
        verbose_name='Nationalité (code ISO 3)',
        help_text='Code pays ISO 3166-1 alpha-3 (ex: DZA, FRA)'
    )
    date_of_birth = models.DateField(
        blank=True,
        null=True,
        verbose_name='Date de naissance'
    )
    
    # Métadonnées système
    metadata = models.JSONField(
        null=True,
        blank=True,
        verbose_name='Métadonnées additionnelles',
        help_text='Informations supplémentaires au format JSON'
    )
    
    # Conformité légale (RGPD/INTERPOL)
    legal_basis = models.CharField(
        max_length=200,
        verbose_name='Base légale',
        help_text='Justification légale pour le traitement biométrique'
    )
    consent_obtained = models.BooleanField(
        default=False,
        verbose_name='Consentement obtenu',
        help_text='Si True, consentement explicite obtenu'
    )
    data_retention_date = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Date limite de rétention',
        help_text='Date après laquelle les données doivent être purgées'
    )
    
    # Audit
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ifrs_persons_created',
        verbose_name='Créé par'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Dernière mise à jour'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Actif',
        help_text='Si False, le profil est désactivé'
    )
    is_flagged = models.BooleanField(
        default=False,
        verbose_name='Signalé',
        help_text='Marqueur pour sujets prioritaires/recherchés'
    )
    
    # Lien avec le système existant
    criminel_fiche = models.ForeignKey(
        'Criminel.CriminalFicheCriminelle',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='ifrs_profiles',
        verbose_name='Fiche criminelle liée'
    )

    class Meta:
        db_table = 'interpol_person'
        verbose_name = 'Personne INTERPOL IFRS'
        verbose_name_plural = 'Personnes INTERPOL IFRS'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['matricule']),
            models.Index(fields=['uuid']),
            models.Index(fields=['is_active', 'is_flagged']),
            models.Index(fields=['created_at']),
        ]
        permissions = [
            ('can_create_person', 'Peut créer un profil biométrique'),
            ('can_search_person', 'Peut effectuer une recherche'),
            ('can_review_match', 'Peut valider des correspondances'),
            ('can_purge_data', 'Peut purger les données'),
        ]

    def __str__(self):
        return f"{self.matricule} - {self.full_name}"
    
    def should_be_purged(self):
        """Vérifie si les données doivent être purgées selon la politique de rétention"""
        if self.data_retention_date and timezone.now() > self.data_retention_date:
            return True
        return False


class BiometricImage(models.Model):
    """
    Image biométrique conforme ISO/IEC 19794-5 et INTERPOL IFRS
    Stocke les photos faciales dans les vues standard
    """
    VIEW_CHOICES = [
        ('FRONTAL', 'Frontal (Face)'),
        ('LEFT_PROFILE', 'Profil gauche'),
        ('RIGHT_PROFILE', 'Profil droit'),
        ('THREE_QUARTER_LEFT', 'Face 3/4 gauche'),
        ('THREE_QUARTER_RIGHT', 'Face 3/4 droit'),
    ]
    
    # Relations
    person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name='biometric_images',
        verbose_name='Personne'
    )
    
    # Image et métadonnées
    image = models.ImageField(
        upload_to='interpol_ifrs/images/%Y/%m/',
        verbose_name='Image biométrique'
    )
    view_type = models.CharField(
        max_length=20,
        choices=VIEW_CHOICES,
        verbose_name='Type de vue',
        help_text='Vue standard INTERPOL'
    )
    
    # Qualité et validation (ISO/IEC 19794-5)
    quality_score = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name='Score de qualité',
        help_text='Score de qualité de l\'image (0-100, conforme ISO 19794-5)',
        default=0
    )
    iso_compliant = models.BooleanField(
        default=False,
        verbose_name='Conforme ISO 19794-5',
        help_text='Si True, l\'image respecte les standards ISO'
    )
    resolution_x = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Résolution X (pixels)'
    )
    resolution_y = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Résolution Y (pixels)'
    )
    file_size_bytes = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Taille du fichier (bytes)'
    )
    
    # Intégrité et sécurité
    sha256_hash = models.CharField(
        max_length=64,
        unique=True,
        verbose_name='Hash SHA-256',
        help_text='Empreinte cryptographique pour garantir l\'intégrité'
    )
    encrypted = models.BooleanField(
        default=False,
        verbose_name='Chiffrée',
        help_text='Si True, l\'image est chiffrée at rest'
    )
    
    # Audit
    uploaded_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date d\'upload'
    )
    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ifrs_images_uploaded',
        verbose_name='Uploadée par'
    )
    
    # Détection de fraude (ISO/IEC 30107-3)
    liveness_check_passed = models.BooleanField(
        default=False,
        verbose_name='Vérification de vivacité passée',
        help_text='Test anti-spoofing passé'
    )
    liveness_score = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0.0), MaxValueValidator(1.0)],
        verbose_name='Score de vivacité (0.0-1.0)'
    )
    
    class Meta:
        db_table = 'interpol_biometric_image'
        verbose_name = 'Image biométrique INTERPOL'
        verbose_name_plural = 'Images biométriques INTERPOL'
        ordering = ['-uploaded_at']
        unique_together = [['person', 'view_type']]  # Une seule image par vue par personne
        indexes = [
            models.Index(fields=['person', 'view_type']),
            models.Index(fields=['sha256_hash']),
            models.Index(fields=['iso_compliant', 'quality_score']),
        ]

    def __str__(self):
        return f"{self.person.matricule} - {self.get_view_type_display()}"
    
    def compute_sha256(self):
        """Calcule le hash SHA-256 de l'image"""
        if not self.image:
            return None
        
        sha256 = hashlib.sha256()
        for chunk in self.image.chunks():
            sha256.update(chunk)
        return sha256.hexdigest()
    
    def save(self, *args, **kwargs):
        """Override pour calculer automatiquement le hash"""
        if not self.sha256_hash and self.image:
            self.sha256_hash = self.compute_sha256()
        
        if self.image and not self.file_size_bytes:
            self.file_size_bytes = self.image.size
        
        super().save(*args, **kwargs)


class FaceEncoding(models.Model):
    """
    Encodage facial (vecteur biométrique) conforme INTERPOL IFRS
    Stocke les template biométriques pour la reconnaissance
    
    Supporte différents algorithmes de reconnaissance faciale.
    """
    ALGORITHM_CHOICES = [
        ('arcface', 'ArcFace'),
        ('facenet', 'FaceNet (Inception ResNet)'),
        ('deepface', 'DeepFace'),
        ('vggface', 'VGG-Face'),
    ]
    
    # Relations
    person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name='face_encodings',
        verbose_name='Personne'
    )
    biometric_image = models.ForeignKey(
        BiometricImage,
        on_delete=models.SET_NULL,
        null=True,
        related_name='encodings',
        verbose_name='Image source'
    )
    
    # Encodage
    algorithm = models.CharField(
        max_length=50,
        choices=ALGORITHM_CHOICES,
        default='arcface',  # ArcFace recommandé pour meilleure précision
        verbose_name='Algorithme utilisé'
    )
    algorithm_version = models.CharField(
        max_length=20,
        default='1.0',
        verbose_name='Version de l\'algorithme'
    )
    encoding_vector = models.JSONField(
        verbose_name='Vecteur d\'encodage',
        help_text='Liste de floats représentant le template facial'
    )
    vector_dimension = models.IntegerField(
        verbose_name='Dimension du vecteur',
        help_text='Nombre de composantes (ex: 128, 512)'
    )
    
    # Qualité et confiance
    extraction_confidence = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(1.0)],
        verbose_name='Confiance d\'extraction',
        help_text='Score de confiance lors de l\'extraction (0.0-1.0)'
    )
    face_detected = models.BooleanField(
        default=True,
        verbose_name='Visage détecté',
        help_text='Si False, aucun visage n\'a été détecté'
    )
    multiple_faces_detected = models.BooleanField(
        default=False,
        verbose_name='Plusieurs visages détectés',
        help_text='Avertissement si plusieurs visages dans l\'image'
    )
    
    # Audit
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création'
    )
    created_by_system = models.CharField(
        max_length=100,
        default='IFRS',
        verbose_name='Créé par système'
    )
    
    # Méta-information pour recherche
    indexed = models.BooleanField(
        default=False,
        verbose_name='Indexé',
        help_text='Si True, inclus dans l\'index de recherche (Faiss/Annoy)'
    )
    
    class Meta:
        db_table = 'interpol_face_encoding'
        verbose_name = 'Encodage facial INTERPOL'
        verbose_name_plural = 'Encodages faciaux INTERPOL'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['person', 'algorithm']),
            models.Index(fields=['indexed']),
            models.Index(fields=['face_detected']),
        ]

    def __str__(self):
        return f"Encodage {self.algorithm} pour {self.person.matricule}"
    
    def get_vector_as_list(self):
        """Retourne le vecteur d'encodage comme liste Python"""
        if isinstance(self.encoding_vector, list):
            return self.encoding_vector
        return json.loads(self.encoding_vector)


class AuditLog(models.Model):
    """
    Journal d'audit conforme ISO/IEC 30137-1 et INTERPOL IFRS
    Traçabilité complète de toutes les opérations critiques
    """
    ACTION_CHOICES = [
        ('CREATE_PERSON', 'Création profil'),
        ('UPDATE_PERSON', 'Mise à jour profil'),
        ('DELETE_PERSON', 'Suppression profil'),
        ('UPLOAD_IMAGE', 'Upload image'),
        ('DELETE_IMAGE', 'Suppression image'),
        ('SEARCH_PROBE', 'Recherche (probe)'),
        ('MATCH_CONFIRM', 'Validation match'),
        ('MATCH_REJECT', 'Rejet match'),
        ('DATA_EXPORT', 'Export de données'),
        ('DATA_PURGE', 'Purge de données'),
        ('ACCESS_VIEW', 'Consultation'),
        ('SYSTEM_ERROR', 'Erreur système'),
    ]
    
    # Identification de l'action
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name='UUID du log'
    )
    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
        verbose_name='Type d\'action'
    )
    
    # Qui a fait l'action
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ifrs_audit_logs',
        verbose_name='Utilisateur'
    )
    user_role = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='Rôle de l\'utilisateur'
    )
    
    # Cible de l'action
    target_type = models.CharField(
        max_length=50,
        verbose_name='Type de cible',
        help_text='Person, BiometricImage, FaceEncoding, etc.'
    )
    target_id = models.CharField(
        max_length=100,
        verbose_name='ID de la cible'
    )
    target_matricule = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Matricule de la cible'
    )
    
    # Contexte
    timestamp = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Horodatage'
    )
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name='Adresse IP'
    )
    user_agent = models.TextField(
        blank=True,
        verbose_name='User Agent'
    )
    
    # Détails de l'opération
    details = models.JSONField(
        null=True,
        blank=True,
        verbose_name='Détails de l\'opération',
        help_text='Informations additionnelles au format JSON'
    )
    result_status = models.CharField(
        max_length=20,
        choices=[
            ('SUCCESS', 'Succès'),
            ('FAILURE', 'Échec'),
            ('PARTIAL', 'Partiel'),
        ],
        default='SUCCESS',
        verbose_name='Statut du résultat'
    )
    error_message = models.TextField(
        blank=True,
        verbose_name='Message d\'erreur'
    )
    
    # Pour les recherches (SEARCH_PROBE)
    search_probe_hash = models.CharField(
        max_length=64,
        blank=True,
        null=True,
        verbose_name='Hash de l\'image probe',
        help_text='SHA-256 de l\'image de recherche'
    )
    search_result_count = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Nombre de résultats'
    )
    search_top_match_score = models.FloatField(
        null=True,
        blank=True,
        verbose_name='Score du meilleur match'
    )
    
    # Conformité légale
    legal_basis_cited = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Base légale invoquée'
    )
    case_reference = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Référence dossier/affaire'
    )
    
    class Meta:
        db_table = 'interpol_audit_log'
        verbose_name = 'Log d\'audit INTERPOL'
        verbose_name_plural = 'Logs d\'audit INTERPOL'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['action', '-timestamp']),
            models.Index(fields=['target_type', 'target_id']),
            models.Index(fields=['search_probe_hash']),
        ]

    def __str__(self):
        return f"{self.get_action_display()} par {self.user} à {self.timestamp}"


class SearchResult(models.Model):
    """
    Résultat de recherche biométrique - Stocke les matches pour review humain
    """
    # Identification
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name='UUID du résultat'
    )
    
    # Probe (image de recherche)
    probe_hash = models.CharField(
        max_length=64,
        verbose_name='Hash SHA-256 de l\'image probe'
    )
    probe_uploaded_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de recherche'
    )
    search_performed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ifrs_searches',
        verbose_name='Recherche effectuée par'
    )
    
    # Candidat (match trouvé)
    candidate_person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name='search_results',
        verbose_name='Candidat trouvé'
    )
    rank = models.IntegerField(
        verbose_name='Rang du candidat',
        help_text='Position dans la liste des résultats (1 = meilleur match)'
    )
    
    # Scores et métriques
    similarity_score = models.FloatField(
        verbose_name='Score de similarité',
        help_text='Score de correspondance (0.0 = aucune ressemblance, 1.0 = identique)'
    )
    distance = models.FloatField(
        verbose_name='Distance euclidienne',
        help_text='Distance entre les vecteurs d\'encodage'
    )
    algorithm_used = models.CharField(
        max_length=50,
        verbose_name='Algorithme utilisé'
    )
    threshold_met = models.BooleanField(
        verbose_name='Seuil atteint',
        help_text='Si True, le score dépasse le seuil opérationnel'
    )
    
    # Review humain (Human-in-the-loop)
    reviewed = models.BooleanField(
        default=False,
        verbose_name='Revu',
        help_text='Si True, un analyste a revu ce résultat'
    )
    reviewed_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Date de revue'
    )
    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ifrs_reviews',
        verbose_name='Revu par'
    )
    review_decision = models.CharField(
        max_length=20,
        choices=[
            ('CONFIRMED', 'Confirmé - Match correct'),
            ('REJECTED', 'Rejeté - Pas un match'),
            ('UNCERTAIN', 'Incertain - Nécessite plus d\'infos'),
            ('PENDING', 'En attente de revue'),
        ],
        default='PENDING',
        verbose_name='Décision de revue'
    )
    review_notes = models.TextField(
        blank=True,
        verbose_name='Notes de revue',
        help_text='Commentaires de l\'analyste'
    )
    
    # Conformité
    case_reference = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Référence dossier'
    )
    legal_basis = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Base légale de la recherche'
    )
    
    class Meta:
        db_table = 'interpol_search_result'
        verbose_name = 'Résultat de recherche INTERPOL'
        verbose_name_plural = 'Résultats de recherche INTERPOL'
        ordering = ['probe_uploaded_at', 'rank']
        indexes = [
            models.Index(fields=['probe_hash', 'rank']),
            models.Index(fields=['candidate_person']),
            models.Index(fields=['reviewed', 'review_decision']),
            models.Index(fields=['-probe_uploaded_at']),
        ]

    def __str__(self):
        return f"Match #{self.rank} pour {self.candidate_person.matricule} (score: {self.similarity_score:.2%})"
