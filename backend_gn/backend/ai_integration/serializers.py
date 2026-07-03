"""
Serializers for ai_integration app
"""
from rest_framework import serializers
from .models import PredictionIA, ResultatAnalyse


class PredictionIASerializer(serializers.ModelSerializer):
    type_prediction_display = serializers.CharField(source='get_type_prediction_display', read_only=True)
    
    class Meta:
        model = PredictionIA
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']


class ResultatAnalyseSerializer(serializers.ModelSerializer):
    type_analyse_display = serializers.CharField(source='get_type_analyse_display', read_only=True)
    
    class Meta:
        model = ResultatAnalyse
        fields = '__all__'
        read_only_fields = ['analyste', 'date_analyse']

