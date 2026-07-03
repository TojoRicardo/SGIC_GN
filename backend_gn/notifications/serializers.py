from rest_framework import serializers

from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id',
            'utilisateur',
            'titre',
            'message',
            'type',
            'lue',
            'lien',
            'date_creation',
            'date_lecture',
        ]
        read_only_fields = ['id', 'date_creation', 'date_lecture', 'lue']
