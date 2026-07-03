from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import AssignationEnquete, EmailNotification, EmailInterne

User = get_user_model()


class EnqueteurNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')


class DossierNestedSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    numero_fiche = serializers.CharField(source='numero_fiche', read_only=True)
    nom = serializers.CharField(read_only=True)
    prenom = serializers.CharField(read_only=True)


class AssignationEnqueteSerializer(serializers.ModelSerializer):
    dossier_detail = serializers.SerializerMethodField()
    enqueteur_detail = EnqueteurNestedSerializer(source='enqueteur', read_only=True)

    class Meta:
        model = AssignationEnquete
        fields = (
            'id',
            'dossier',
            'enqueteur',
            'date_assignation',
            'etat_enquete',
            'commentaire',
            'dossier_detail',
            'enqueteur_detail',
        )
        read_only_fields = ('date_assignation',)

    def get_dossier_detail(self, obj):
        dossier = obj.dossier
        if not dossier:
            return None
        return {
            'id': dossier.id,
            'titre': getattr(dossier, 'titre', None) or getattr(dossier, 'numero_fiche', ''),
            'nom': getattr(dossier, 'nom', ''),
            'prenom': getattr(dossier, 'prenom', ''),
        }

    def create(self, validated_data):
        assigned_by = validated_data.pop('_assigned_by', None)
        instance = super().create(validated_data)
        if assigned_by:
            instance._assigned_by = assigned_by
        return instance


class EmailInterneListSerializer(serializers.ModelSerializer):
    expediteur_detail = EnqueteurNestedSerializer(source='expediteur', read_only=True)
    destinataire_detail = EnqueteurNestedSerializer(source='destinataire', read_only=True)

    class Meta:
        model = EmailInterne
        fields = (
            'id',
            'sujet',
            'lu',
            'date_envoi',
            'lien_action',
            'expediteur',
            'destinataire',
            'expediteur_detail',
            'destinataire_detail',
        )
        read_only_fields = ('date_envoi',)


class EmailInterneDetailSerializer(EmailInterneListSerializer):
    reponses = serializers.SerializerMethodField()

    class Meta(EmailInterneListSerializer.Meta):
        fields = EmailInterneListSerializer.Meta.fields + (
            'message',
            'reponse_a',
            'reponses',
        )

    def get_reponses(self, obj):
        return EmailInterneListSerializer(obj.reponses.all(), many=True).data


class EmailInterneCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmailInterne
        fields = (
            'id',
            'destinataire',
            'sujet',
            'message',
            'lien_action',
            'reponse_a',
        )


class EmailNotificationSerializer(serializers.ModelSerializer):
    assignation_detail = AssignationEnqueteSerializer(source='assignation', read_only=True)
    destinataire_detail = EnqueteurNestedSerializer(source='destinataire', read_only=True)

    class Meta:
        model = EmailNotification
        fields = (
            'id',
            'assignation',
            'destinataire',
            'sujet',
            'message',
            'date_envoi',
            'assignation_detail',
            'destinataire_detail',
        )
        read_only_fields = ('date_envoi',)

