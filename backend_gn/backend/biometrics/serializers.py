"""
Serializers for biometrics app
"""
from rest_framework import serializers
from .models import Empreinte, PhotoCriminelle, ReconnaissanceFaciale, CorrespondanceFaciale


class EmpreinteSerializer(serializers.ModelSerializer):
    type_doigt_display = serializers.CharField(source='get_type_doigt_display', read_only=True)
    
    class Meta:
        model = Empreinte
        fields = '__all__'
        read_only_fields = ['capture_par', 'created_at', 'updated_at']


class PhotoCriminelleSerializer(serializers.ModelSerializer):
    type_photo_display = serializers.CharField(source='get_type_photo_display', read_only=True)
    
    class Meta:
        model = PhotoCriminelle
        fields = '__all__'
        read_only_fields = ['prise_par', 'created_at', 'updated_at']


class CorrespondanceFacialeSerializer(serializers.ModelSerializer):
    from criminal.serializers import CriminalListSerializer
    
    criminel_detail = CriminalListSerializer(source='criminel', read_only=True)
    photo_correspondante_detail = PhotoCriminelleSerializer(source='photo_correspondante', read_only=True)
    
    class Meta:
        model = CorrespondanceFaciale
        fields = '__all__'


class ReconnaissanceFacialeSerializer(serializers.ModelSerializer):
    correspondances = CorrespondanceFacialeSerializer(
        source='correspondancefaciale_set',
        many=True,
        read_only=True
    )
    correspondances_count = serializers.SerializerMethodField()
    
    class Meta:
        model = ReconnaissanceFaciale
        fields = '__all__'
        read_only_fields = ['recherche_par', 'date_recherche']
    
    def get_correspondances_count(self, obj):
        return obj.correspondances_trouvees.count()

