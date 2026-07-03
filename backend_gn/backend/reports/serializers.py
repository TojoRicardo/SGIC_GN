"""
Serializers for reports app
"""
from rest_framework import serializers
from .models import Rapport, Statistique


class RapportSerializer(serializers.ModelSerializer):
    type_rapport_display = serializers.CharField(source='get_type_rapport_display', read_only=True)
    format_sortie_display = serializers.CharField(source='get_format_sortie_display', read_only=True)
    
    class Meta:
        model = Rapport
        fields = '__all__'
        read_only_fields = ['genere_par', 'date_generation', 'duree_generation']


class StatistiqueSerializer(serializers.ModelSerializer):
    categorie_display = serializers.CharField(source='get_categorie_display', read_only=True)
    periode_display = serializers.CharField(source='get_periode_display', read_only=True)
    
    class Meta:
        model = Statistique
        fields = '__all__'
        read_only_fields = ['created_at']

