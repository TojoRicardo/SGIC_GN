"""
Serializers for investigation app
"""
from rest_framework import serializers
from .models import Enquete, Infraction, Suspect, TypeInfraction


class TypeInfractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeInfraction
        fields = '__all__'


class InfractionSerializer(serializers.ModelSerializer):
    type_infraction_detail = TypeInfractionSerializer(source='type_infraction', read_only=True)
    
    class Meta:
        model = Infraction
        fields = '__all__'


class SuspectSerializer(serializers.ModelSerializer):
    from criminal.serializers import CriminalListSerializer
    criminel_detail = CriminalListSerializer(source='criminel', read_only=True)
    
    class Meta:
        model = Suspect
        fields = '__all__'


class EnqueteSerializer(serializers.ModelSerializer):
    from authentication.serializers import UserSerializer
    
    infractions = InfractionSerializer(many=True, read_only=True)
    suspects = SuspectSerializer(many=True, read_only=True)
    enqueteur_principal_detail = UserSerializer(source='enqueteur_principal', read_only=True)
    equipe_details = UserSerializer(source='equipe', many=True, read_only=True)
    
    infractions_count = serializers.SerializerMethodField()
    suspects_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Enquete
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']
    
    def get_infractions_count(self, obj):
        return obj.infractions.count()
    
    def get_suspects_count(self, obj):
        return obj.suspects.count()


class EnqueteListSerializer(serializers.ModelSerializer):
    """Serializer léger pour les listes"""
    enqueteur_principal_name = serializers.CharField(source='enqueteur_principal.get_full_name', read_only=True)
    
    class Meta:
        model = Enquete
        fields = [
            'id', 'numero_enquete', 'titre', 'status', 'priorite',
            'date_ouverture', 'enqueteur_principal_name', 'wilaya'
        ]

