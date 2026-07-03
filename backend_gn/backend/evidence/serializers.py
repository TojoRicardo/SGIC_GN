"""
Serializers for evidence app
"""
from rest_framework import serializers
from .models import Preuve, TypePreuve, RapportScientifique


class TypePreuveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypePreuve
        fields = '__all__'


class RapportScientifiqueSerializer(serializers.ModelSerializer):
    from authentication.serializers import UserSerializer
    
    analyste_detail = UserSerializer(source='analyste', read_only=True)
    valide_par_detail = UserSerializer(source='valide_par', read_only=True)
    
    class Meta:
        model = RapportScientifique
        fields = '__all__'


class PreuveSerializer(serializers.ModelSerializer):
    from authentication.serializers import UserSerializer
    
    type_preuve_detail = TypePreuveSerializer(source='type_preuve', read_only=True)
    collecte_par_detail = UserSerializer(source='collecte_par', read_only=True)
    rapports = RapportScientifiqueSerializer(many=True, read_only=True)
    rapports_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Preuve
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
    
    def get_rapports_count(self, obj):
        return obj.rapports.count()


class PreuveListSerializer(serializers.ModelSerializer):
    """Serializer léger pour les listes"""
    type_preuve_nom = serializers.CharField(source='type_preuve.nom', read_only=True)
    
    class Meta:
        model = Preuve
        fields = [
            'id', 'numero_preuve', 'description', 'type_preuve_nom',
            'date_collecte', 'status', 'photo'
        ]

