"""
Views for investigation app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Enquete, Infraction, Suspect, TypeInfraction
from .serializers import (
    EnqueteSerializer, EnqueteListSerializer,
    InfractionSerializer, SuspectSerializer,
    TypeInfractionSerializer
)


class EnqueteViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des enquêtes
    """
    queryset = Enquete.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'priorite', 'wilaya', 'enqueteur_principal']
    search_fields = ['numero_enquete', 'titre', 'description']
    ordering_fields = ['date_ouverture', 'priorite', 'status']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return EnqueteListSerializer
        return EnqueteSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def cloturer(self, request, pk=None):
        """Clôture une enquête"""
        enquete = self.get_object()
        from django.utils import timezone
        
        enquete.status = 'CLOTUREE'
        enquete.date_cloture = timezone.now().date()
        enquete.save()
        
        serializer = self.get_serializer(enquete)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def mes_enquetes(self, request):
        """Retourne les enquêtes de l'utilisateur connecté"""
        enquetes = self.queryset.filter(enqueteur_principal=request.user)
        serializer = self.get_serializer(enquetes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def urgentes(self, request):
        """Liste les enquêtes urgentes en cours"""
        enquetes = self.queryset.filter(priorite='URGENTE', status__in=['OUVERTE', 'EN_COURS'])
        serializer = self.get_serializer(enquetes, many=True)
        return Response(serializer.data)


class InfractionViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des infractions
    """
    queryset = Infraction.objects.all()
    serializer_class = InfractionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['enquete', 'type_infraction']
    ordering_fields = ['date_infraction']


class SuspectViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des suspects
    """
    queryset = Suspect.objects.all()
    serializer_class = SuspectSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['enquete', 'status', 'criminel']
    ordering_fields = ['niveau_implication', 'date_interpellation']


class TypeInfractionViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des types d'infractions
    """
    queryset = TypeInfraction.objects.all()
    serializer_class = TypeInfractionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'code', 'categorie']
    ordering_fields = ['gravite', 'nom']

