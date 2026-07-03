"""
Serializers pour les connexions et détections utilisateurs
"""
from rest_framework import serializers
from .models_connection import UserConnectionLog, UserConnectionStats
from django.contrib.auth import get_user_model

User = get_user_model()


class UserConnectionLogSerializer(serializers.ModelSerializer):
    """
    Serializer pour les logs de connexion
    """
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_name = serializers.SerializerMethodField()
    session_duration_formatted = serializers.SerializerMethodField()
    is_currently_active = serializers.BooleanField(source='is_active', read_only=True)
    
    class Meta:
        model = UserConnectionLog
        fields = [
            'id',
            'user',
            'user_email',
            'user_name',
            'user_role',
            'login_time',
            'logout_time',
            'is_active',
            'is_currently_active',
            'ip_address',
            'user_agent',
            'device_type',
            'browser',
            'country',
            'city',
            'redirect_url',
            'redirect_success',
            'session_duration',
            'session_duration_formatted',
            'last_activity',
        ]
        read_only_fields = ['id', 'login_time', 'session_duration']

    def get_user_name(self, obj):
        """Retourne le nom complet de l'utilisateur"""
        if obj.user.nom and obj.user.prenom:
            return f"{obj.user.prenom} {obj.user.nom}"
        return obj.user.username

    def get_session_duration_formatted(self, obj):
        """Formate la durée de session en format lisible"""
        if obj.session_duration:
            hours = obj.session_duration // 3600
            minutes = (obj.session_duration % 3600) // 60
            seconds = obj.session_duration % 60
            
            if hours > 0:
                return f"{hours}h {minutes}m {seconds}s"
            elif minutes > 0:
                return f"{minutes}m {seconds}s"
            else:
                return f"{seconds}s"
        return "En cours" if obj.is_active else "N/A"


class UserConnectionLogCreateSerializer(serializers.ModelSerializer):
    """
    Serializer pour créer un log de connexion
    """
    class Meta:
        model = UserConnectionLog
        fields = [
            'user',
            'ip_address',
            'user_agent',
            'device_type',
            'browser',
            'country',
            'city',
            'user_role',
            'redirect_url',
        ]

    def create(self, validated_data):
        """Crée un nouveau log de connexion"""
        user = validated_data.get('user')
        
        # Récupérer les informations utilisateur
        validated_data['user_email'] = user.email
        validated_data['user_name'] = f"{user.prenom} {user.nom}" if user.prenom and user.nom else user.username
        validated_data['user_role'] = user.role
        
        return super().create(validated_data)


class UserConnectionStatsSerializer(serializers.ModelSerializer):
    """
    Serializer pour les statistiques de connexion
    """
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_name = serializers.SerializerMethodField()
    average_session_formatted = serializers.SerializerMethodField()
    longest_session_formatted = serializers.SerializerMethodField()
    is_account_locked = serializers.BooleanField(source='is_locked', read_only=True)
    
    class Meta:
        model = UserConnectionStats
        fields = [
            'user',
            'user_email',
            'user_name',
            'total_connections',
            'failed_login_attempts',
            'last_failed_login',
            'average_session_duration',
            'average_session_formatted',
            'longest_session_duration',
            'longest_session_formatted',
            'last_login_ip',
            'last_login_device',
            'last_login_location',
            'suspicious_login_count',
            'is_locked',
            'is_account_locked',
            'locked_until',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'total_connections',
            'average_session_duration',
            'longest_session_duration',
            'created_at',
            'updated_at',
        ]

    def get_user_name(self, obj):
        """Retourne le nom complet de l'utilisateur"""
        if obj.user.nom and obj.user.prenom:
            return f"{obj.user.prenom} {obj.user.nom}"
        return obj.user.username

    def get_average_session_formatted(self, obj):
        """Formate la durée moyenne en format lisible"""
        if obj.average_session_duration:
            hours = obj.average_session_duration // 3600
            minutes = (obj.average_session_duration % 3600) // 60
            return f"{hours}h {minutes}m" if hours > 0 else f"{minutes}m"
        return "N/A"

    def get_longest_session_formatted(self, obj):
        """Formate la durée la plus longue en format lisible"""
        if obj.longest_session_duration:
            hours = obj.longest_session_duration // 3600
            minutes = (obj.longest_session_duration % 3600) // 60
            return f"{hours}h {minutes}m" if hours > 0 else f"{minutes}m"
        return "N/A"


class ActiveConnectionSerializer(serializers.Serializer):
    """
    Serializer pour les connexions actives (format simplifié)
    """
    id = serializers.UUIDField()
    user_id = serializers.IntegerField(source='user.id')
    user_email = serializers.EmailField(source='user.email')
    user_name = serializers.SerializerMethodField()
    user_role = serializers.CharField()
    login_time = serializers.DateTimeField()
    last_activity = serializers.DateTimeField()
    ip_address = serializers.IPAddressField()
    device_type = serializers.CharField()
    session_duration = serializers.SerializerMethodField()

    def get_user_name(self, obj):
        """Retourne le nom complet de l'utilisateur"""
        if obj.user.nom and obj.user.prenom:
            return f"{obj.user.prenom} {obj.user.nom}"
        return obj.user.username

    def get_session_duration(self, obj):
        """Calcule la durée actuelle de la session"""
        return obj.calculate_session_duration()


class ConnectionDetectionSerializer(serializers.Serializer):
    """
    Serializer pour la détection de connexion et redirection
    """
    user_id = serializers.IntegerField()
    user_email = serializers.EmailField()
    user_role = serializers.CharField()
    redirect_url = serializers.CharField()
    permissions = serializers.ListField(child=serializers.CharField())
    should_redirect = serializers.BooleanField(default=True)
    connection_log_id = serializers.UUIDField()

