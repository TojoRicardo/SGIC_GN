"""
Serializers for audit app
"""
from rest_framework import serializers
from .models import AuditTrail, HistoriqueModification


class AuditTrailSerializer(serializers.ModelSerializer):
    from authentication.serializers import UserSerializer
    
    user_detail = UserSerializer(source='user', read_only=True)
    action_display = serializers.CharField(source='get_action_display', read_only=True)
    
    class Meta:
        model = AuditTrail
        fields = '__all__'
        read_only_fields = ['timestamp']


class HistoriqueModificationSerializer(serializers.ModelSerializer):
    from authentication.serializers import UserSerializer
    
    modifie_par_detail = UserSerializer(source='modifie_par', read_only=True)
    
    class Meta:
        model = HistoriqueModification
        fields = '__all__'
        read_only_fields = ['date_modification']

