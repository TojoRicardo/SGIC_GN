"""
Views for evidence app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Preuve, TypePreuve, RapportScientifique
from .serializers import (
    PreuveSerializer, PreuveListSerializer,
    TypePreuveSerializer, RapportScientifiqueSerializer
)


class PreuveViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des preuves
    """
    queryset = Preuve.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['enquete', 'type_preuve', 'status', 'collecte_par']
    search_fields = ['numero_preuve', 'description', 'lieu_collecte']
    ordering_fields = ['date_collecte', 'status']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PreuveListSerializer
        return PreuveSerializer
    
    @action(detail=False, methods=['get'])
    def en_analyse(self, request):
        """Liste les preuves en cours d'analyse"""
        preuves = self.queryset.filter(status='EN_ANALYSE')
        serializer = self.get_serializer(preuves, many=True)
        return Response(serializer.data)


class TypePreuveViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des types de preuves
    """
    queryset = TypePreuve.objects.all()
    serializer_class = TypePreuveSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nom', 'code', 'categorie']


class RapportScientifiqueViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des rapports scientifiques
    """
    queryset = RapportScientifique.objects.all()
    serializer_class = RapportScientifiqueSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['preuve', 'type_analyse', 'analyste', 'valide']
    search_fields = ['numero_rapport', 'resultats', 'conclusions']
    ordering_fields = ['date_debut_analyse', 'date_fin_analyse']
    
    @action(detail=True, methods=['post'])
    def valider(self, request, pk=None):
        """Valide un rapport scientifique"""
        rapport = self.get_object()
        from django.utils import timezone
        
        rapport.valide = True
        rapport.valide_par = request.user
        rapport.date_validation = timezone.now()
        rapport.save()
        
        # Met à jour le statut de la preuve
        rapport.preuve.status = 'ANALYSEE'
        rapport.preuve.save()
        
        serializer = self.get_serializer(rapport)
        return Response(serializer.data)

