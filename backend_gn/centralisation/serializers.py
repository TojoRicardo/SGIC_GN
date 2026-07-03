"""
Serializers DRF pour l'API de centralisation
Gestion de la sérialisation/désérialisation des modèles
"""

from rest_framework import serializers
from .models import Province, Synchronisation


class ProvinceSerializer(serializers.ModelSerializer):
    """
    Serializer pour le modèle Province
    Permet d'envoyer et recevoir les données JSON pour la centralisation
    """
    
    class Meta:
        model = Province
        fields = ['id', 'nom', 'code', 'adresse_ip', 'derniere_sync']
        read_only_fields = ['id']


class SynchronisationSerializer(serializers.ModelSerializer):
    """
    Serializer pour le modèle Synchronisation
    Permet d'envoyer et recevoir les données JSON pour la centralisation
    """
    province_nom = serializers.CharField(source='province.nom', read_only=True)
    province_code = serializers.CharField(source='province.code', read_only=True)
    statut_display = serializers.CharField(source='get_statut_display', read_only=True)
    
    class Meta:
        model = Synchronisation
        fields = [
            'id', 'province', 'province_nom', 'province_code',
            'date_sync', 'donnees_envoyees', 'statut', 'statut_display', 'message'
        ]
        read_only_fields = ['id', 'date_sync']
