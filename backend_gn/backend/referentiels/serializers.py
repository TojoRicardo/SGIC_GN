"""
Serializers for referentiels app
"""
from rest_framework import serializers
from .models import (
    RefStatutFiche, RefTypeInfraction, RefStatutAffaire,
    RefTypePhoto, RefTypeRapport, RefFormatRapport,
    RefTypeNotification, RefStatutCompte, RefTypeSession,
    RefTypeBiometrie, RefTypePrediction
)


class RefStatutFicheSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefStatutFiche
        fields = '__all__'


class RefTypeInfractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypeInfraction
        fields = '__all__'


class RefStatutAffaireSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefStatutAffaire
        fields = '__all__'


class RefTypePhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypePhoto
        fields = '__all__'


class RefTypeRapportSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypeRapport
        fields = '__all__'


class RefFormatRapportSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefFormatRapport
        fields = '__all__'


class RefTypeNotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypeNotification
        fields = '__all__'


class RefStatutCompteSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefStatutCompte
        fields = '__all__'


class RefTypeSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypeSession
        fields = '__all__'


class RefTypeBiometrieSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypeBiometrie
        fields = '__all__'


class RefTypePredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefTypePrediction
        fields = '__all__'

