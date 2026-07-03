"""
Views for audit app
"""
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import AuditTrail, HistoriqueModification
from .serializers import AuditTrailSerializer, HistoriqueModificationSerializer


class AuditTrailViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour la consultation des traces d'audit (lecture seule)
    """
    queryset = AuditTrail.objects.all()
    serializer_class = AuditTrailSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['user', 'action', 'content_type']
    search_fields = ['description', 'user__username']
    ordering_fields = ['timestamp']
    
    @action(detail=False, methods=['get'])
    def mes_actions(self, request):
        """Retourne les actions de l'utilisateur connecté"""
        actions = self.queryset.filter(user=request.user)
        serializer = self.get_serializer(actions, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistiques(self, request):
        """Retourne des statistiques sur les actions"""
        from django.db.models import Count
        
        stats = self.queryset.values('action').annotate(count=Count('id'))
        return Response(stats)


class HistoriqueModificationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour la consultation de l'historique des modifications (lecture seule)
    """
    queryset = HistoriqueModification.objects.all()
    serializer_class = HistoriqueModificationSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['modifie_par', 'content_type', 'champ_modifie']
    search_fields = ['champ_modifie', 'ancienne_valeur', 'nouvelle_valeur']
    ordering_fields = ['date_modification']

