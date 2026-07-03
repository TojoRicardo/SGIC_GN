"""
Views for notifications app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Notification, EmailLog, SMSLog
from .serializers import NotificationSerializer, EmailLogSerializer, SMSLogSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des notifications
    """
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['type_notification', 'canal', 'lu', 'envoye']
    ordering_fields = ['created_at']
    
    def get_queryset(self):
        """Retourne les notifications de l'utilisateur connecté"""
        return self.queryset.filter(destinataire=self.request.user)
    
    @action(detail=False, methods=['get'])
    def non_lues(self, request):
        """Liste les notifications non lues"""
        notifications = self.get_queryset().filter(lu=False)
        serializer = self.get_serializer(notifications, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def marquer_lu(self, request, pk=None):
        """Marque une notification comme lue"""
        notification = self.get_object()
        notification.lu = True
        notification.date_lecture = timezone.now()
        notification.save()
        
        serializer = self.get_serializer(notification)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def tout_marquer_lu(self, request):
        """Marque toutes les notifications comme lues"""
        count = self.get_queryset().filter(lu=False).update(
            lu=True,
            date_lecture=timezone.now()
        )
        return Response({'message': f'{count} notifications marquées comme lues'})


class EmailLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour la consultation des logs d'emails
    """
    queryset = EmailLog.objects.all()
    serializer_class = EmailLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status']
    ordering_fields = ['date_creation', 'date_envoi']


class SMSLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour la consultation des logs de SMS
    """
    queryset = SMSLog.objects.all()
    serializer_class = SMSLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status']
    ordering_fields = ['date_creation', 'date_envoi']

