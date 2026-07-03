"""
Views for criminal app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Criminal, FicheCriminelle, Antecedent
from .serializers import (
    CriminalSerializer, CriminalListSerializer,
    FicheCriminelleSerializer, AntecedentSerializer
)
from .filters import CriminalFilter


class CriminalViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des criminels
    """
    queryset = Criminal.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CriminalFilter
    search_fields = ['nom', 'prenom', 'surnoms', 'numero_identite']
    ordering_fields = ['nom', 'prenom', 'date_naissance', 'created_at', 'niveau_dangerosité']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return CriminalListSerializer
        return CriminalSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['get'])
    def antecedents(self, request, pk=None):
        """Récupère tous les antécédents d'un criminel"""
        criminal = self.get_object()
        antecedents = criminal.antecedents.all()
        serializer = AntecedentSerializer(antecedents, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recherches(self, request):
        """Liste les criminels recherchés"""
        criminals = self.queryset.filter(status='RECHERCHE')
        serializer = self.get_serializer(criminals, many=True)
        return Response(serializer.data)


class FicheCriminelleViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des fiches criminelles
    """
    queryset = FicheCriminelle.objects.all()
    serializer_class = FicheCriminelleSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['numero_fiche', 'criminel__nom', 'criminel__prenom']
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class AntecedentViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des antécédents
    """
    queryset = Antecedent.objects.all()
    serializer_class = AntecedentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['criminel', 'type_infraction']
    ordering_fields = ['date_infraction', 'date_jugement']

