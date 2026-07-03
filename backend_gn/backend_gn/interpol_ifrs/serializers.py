"""
Serializers pour INTERPOL IFRS
Validation et sérialisation des données biométriques
"""

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Person, BiometricImage, FaceEncoding, AuditLog, SearchResult

User = get_user_model()


class BiometricImageSerializer(serializers.ModelSerializer):
    """Serializer pour les images biométriques"""
    uploaded_by_username = serializers.CharField(source='uploaded_by.username', read_only=True)
    view_type_display = serializers.CharField(source='get_view_type_display', read_only=True)
    file_size_kb = serializers.SerializerMethodField()
    
    class Meta:
        model = BiometricImage
        fields = [
            'id', 'person', 'image', 'view_type', 'view_type_display',
            'quality_score', 'iso_compliant', 'resolution_x', 'resolution_y',
            'file_size_bytes', 'file_size_kb', 'sha256_hash', 'encrypted',
            'uploaded_at', 'uploaded_by', 'uploaded_by_username',
            'liveness_check_passed', 'liveness_score',
        ]
        read_only_fields = [
            'sha256_hash', 'file_size_bytes', 'quality_score', 'iso_compliant',
            'resolution_x', 'resolution_y', 'uploaded_at', 'uploaded_by',
        ]
    
    def get_file_size_kb(self, obj):
        if obj.file_size_bytes:
            return round(obj.file_size_bytes / 1024, 2)
        return None


class FaceEncodingSerializer(serializers.ModelSerializer):
    """Serializer pour les encodages faciaux"""
    algorithm_display = serializers.CharField(source='get_algorithm_display', read_only=True)
    
    class Meta:
        model = FaceEncoding
        fields = [
            'id', 'person', 'biometric_image', 'algorithm', 'algorithm_display',
            'algorithm_version', 'vector_dimension', 'extraction_confidence',
            'face_detected', 'multiple_faces_detected', 'created_at', 'indexed',
        ]
        read_only_fields = [
            'vector_dimension', 'extraction_confidence', 'face_detected',
            'multiple_faces_detected', 'created_at',
        ]


class PersonListSerializer(serializers.ModelSerializer):
    """Serializer minimal pour liste de Person"""
    images_count = serializers.IntegerField(source='biometric_images.count', read_only=True)
    encodings_count = serializers.IntegerField(source='face_encodings.count', read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Person
        fields = [
            'uuid', 'matricule', 'full_name', 'interpol_reference',
            'nationality', 'is_active', 'is_flagged', 'created_at',
            'images_count', 'encodings_count', 'created_by_username',
        ]


class PersonDetailSerializer(serializers.ModelSerializer):
    """Serializer détaillé pour Person avec images et encodages"""
    biometric_images = BiometricImageSerializer(many=True, read_only=True)
    face_encodings = FaceEncodingSerializer(many=True, read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    should_be_purged = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Person
        fields = [
            'uuid', 'matricule', 'full_name', 'interpol_reference',
            'nationality', 'date_of_birth', 'metadata',
            'legal_basis', 'consent_obtained', 'data_retention_date',
            'created_by', 'created_by_username', 'created_at', 'updated_at',
            'is_active', 'is_flagged', 'criminel_fiche',
            'biometric_images', 'face_encodings', 'should_be_purged',
        ]
        read_only_fields = ['uuid', 'created_at', 'updated_at', 'created_by']


class PersonCreateSerializer(serializers.ModelSerializer):
    """Serializer pour créer un Person avec upload d'images"""
    # Images à uploader (optionnel à la création)
    image_frontal = serializers.ImageField(required=False, write_only=True)
    image_left_profile = serializers.ImageField(required=False, write_only=True)
    image_right_profile = serializers.ImageField(required=False, write_only=True)
    
    class Meta:
        model = Person
        fields = [
            'matricule', 'full_name', 'interpol_reference',
            'nationality', 'date_of_birth', 'metadata',
            'legal_basis', 'consent_obtained', 'data_retention_date',
            'is_flagged', 'criminel_fiche',
            'image_frontal', 'image_left_profile', 'image_right_profile',
        ]
    
    def validate_matricule(self, value):
        """Valider l'unicité du matricule"""
        if Person.objects.filter(matricule=value).exists():
            raise serializers.ValidationError("Ce matricule existe déjà")
        return value
    
    def validate(self, data):
        """Validation globale"""
        # Vérifier qu'une base légale est fournie
        if not data.get('legal_basis'):
            raise serializers.ValidationError({
                'legal_basis': 'La base légale est obligatoire (conformité RGPD/INTERPOL)'
            })
        
        return data


class AuditLogSerializer(serializers.ModelSerializer):
    """Serializer pour les logs d'audit"""
    user_username = serializers.CharField(source='user.username', read_only=True)
    action_display = serializers.CharField(source='get_action_display', read_only=True)
    result_status_display = serializers.CharField(source='get_result_status_display', read_only=True)
    
    class Meta:
        model = AuditLog
        fields = [
            'uuid', 'action', 'action_display', 'user', 'user_username', 'user_role',
            'target_type', 'target_id', 'target_matricule', 'timestamp',
            'ip_address', 'user_agent', 'details', 'result_status',
            'result_status_display', 'error_message', 'search_probe_hash',
            'search_result_count', 'search_top_match_score',
            'legal_basis_cited', 'case_reference',
        ]
        read_only_fields = '__all__'  # Tous les champs en lecture seule


class SearchResultSerializer(serializers.ModelSerializer):
    """Serializer pour les résultats de recherche"""
    candidate_person_details = PersonListSerializer(source='candidate_person', read_only=True)
    search_performed_by_username = serializers.CharField(source='search_performed_by.username', read_only=True)
    reviewed_by_username = serializers.CharField(source='reviewed_by.username', read_only=True)
    review_decision_display = serializers.CharField(source='get_review_decision_display', read_only=True)
    confidence_level = serializers.SerializerMethodField()
    similarity_percentage = serializers.SerializerMethodField()
    
    class Meta:
        model = SearchResult
        fields = [
            'uuid', 'probe_hash', 'probe_uploaded_at',
            'search_performed_by', 'search_performed_by_username',
            'candidate_person', 'candidate_person_details', 'rank',
            'similarity_score', 'similarity_percentage', 'distance',
            'algorithm_used', 'threshold_met', 'confidence_level',
            'reviewed', 'reviewed_at', 'reviewed_by', 'reviewed_by_username',
            'review_decision', 'review_decision_display', 'review_notes',
            'case_reference', 'legal_basis',
        ]
        read_only_fields = [
            'uuid', 'probe_hash', 'probe_uploaded_at', 'search_performed_by',
            'candidate_person', 'rank', 'similarity_score', 'distance',
            'algorithm_used', 'threshold_met',
        ]
    
    def get_confidence_level(self, obj):
        """Retourne HIGH, MEDIUM, ou LOW"""
        if obj.similarity_score >= 0.9:
            return 'HIGH'
        elif obj.similarity_score >= 0.7:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def get_similarity_percentage(self, obj):
        """Retourne le score en pourcentage"""
        return round(obj.similarity_score * 100, 2)


class SearchProbeSerializer(serializers.Serializer):
    """Serializer pour l'upload d'une image probe"""
    image = serializers.ImageField(required=True)
    max_results = serializers.IntegerField(default=10, min_value=1, max_value=50)
    threshold = serializers.FloatField(default=0.6, min_value=0.0, max_value=1.0)
    only_flagged = serializers.BooleanField(default=False)
    case_reference = serializers.CharField(required=False, allow_blank=True, max_length=100)
    legal_basis = serializers.CharField(required=True, max_length=200)
    
    def validate_legal_basis(self, value):
        """La base légale est obligatoire pour une recherche"""
        if not value or len(value.strip()) < 10:
            raise serializers.ValidationError(
                "La base légale doit être fournie (min 10 caractères) - Conformité INTERPOL"
            )
        return value


class ReviewMatchSerializer(serializers.Serializer):
    """Serializer pour la validation humaine d'un match"""
    review_decision = serializers.ChoiceField(
        choices=['CONFIRMED', 'REJECTED', 'UNCERTAIN'],
        required=True
    )
    review_notes = serializers.CharField(required=False, allow_blank=True)
    
    def validate_review_notes(self, value):
        """Les notes sont recommandées pour CONFIRMED et REJECTED"""
        decision = self.initial_data.get('review_decision')
        if decision in ['CONFIRMED', 'REJECTED'] and not value:
            raise serializers.ValidationError(
                "Des notes sont fortement recommandées pour une décision confirmée ou rejetée"
            )
        return value

