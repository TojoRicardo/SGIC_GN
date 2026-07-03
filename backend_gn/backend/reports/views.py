"""
Views for reports app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Rapport, Statistique
from .serializers import RapportSerializer, StatistiqueSerializer


class RapportViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des rapports
    """
    queryset = Rapport.objects.all()
    serializer_class = RapportSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type_rapport', 'format_sortie', 'genere_par']
    search_fields = ['titre', 'description']
    ordering_fields = ['date_generation', 'titre']
    
    def perform_create(self, serializer):
        serializer.save(genere_par=self.request.user)
    
    @action(detail=False, methods=['post'])
    def generer(self, request):
        """Génère un nouveau rapport"""
        # TODO: Implémenter la génération de rapport
        type_rapport = request.data.get('type_rapport')
        
        # Logique de génération selon le type
        # from .generators import RapportGenerator
        # rapport = RapportGenerator.generer(type_rapport, request.data)
        
        return Response({
            'message': 'Rapport en cours de génération',
            'status': 'pending'
        })


class StatistiqueViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des statistiques
    """
    queryset = Statistique.objects.all()
    serializer_class = StatistiqueSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['categorie', 'periode', 'date_periode']
    ordering_fields = ['date_periode', 'valeur']
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Retourne les statistiques pour le tableau de bord"""
        from django.utils import timezone
        from datetime import timedelta
        
        today = timezone.now().date()
        last_month = today - timedelta(days=30)
        
        stats = {
            'total_criminels': 0,
            'total_enquetes': 0,
            'enquetes_ouvertes': 0,
            'criminels_recherches': 0,
        }
        
        # TODO: Calculer les vraies statistiques
        
        return Response(stats)

