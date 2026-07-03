"""
Serializers for criminal app
"""
from rest_framework import serializers
from .models import Criminal, FicheCriminelle, Antecedent


class AntecedentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Antecedent
        fields = '__all__'


class CriminalSerializer(serializers.ModelSerializer):
    antecedents = AntecedentSerializer(many=True, read_only=True)
    antecedents_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Criminal
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']
    
    def get_antecedents_count(self, obj):
        return obj.antecedents.count()


class FicheCriminelleSerializer(serializers.ModelSerializer):
    criminel_detail = CriminalSerializer(source='criminel', read_only=True)
    
    class Meta:
        model = FicheCriminelle
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']


class CriminalListSerializer(serializers.ModelSerializer):
    """Serializer léger pour les listes"""
    class Meta:
        model = Criminal
        fields = ['id', 'nom', 'prenom', 'date_naissance', 'sexe', 'status', 'photo', 'niveau_dangerosité']

