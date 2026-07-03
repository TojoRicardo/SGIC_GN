"""
Views pour le système de centralisation
API REST (backend → backend) et interface web d'administration
"""

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.shortcuts import render
from django.utils import timezone

from .models import Province, Synchronisation
from .serializers import ProvinceSerializer, SynchronisationSerializer
from .permissions import IsSuperAdmin
from .utils.synchronisation import sync_data_from_province


class SyncDataView(APIView):
    """
    Vue API pour recevoir les données envoyées par les serveurs provinciaux
    POST /api/sync/
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        Reçoit les données JSON depuis une province et les synchronise
        
        Format attendu:
        {
            "province_code": "PA",
            "data": [...]
        }
        """
        province_code = request.data.get('province_code')
        data = request.data.get('data')
        
        if not province_code:
            return Response(
                {'error': 'province_code est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if data is None:
            return Response(
                {'error': 'data est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Appeler la fonction de synchronisation
        success = sync_data_from_province(province_code, data)
        
        if success:
            return Response(
                {
                    'status': 'success',
                    'message': f'Données synchronisées avec succès depuis {province_code}'
                },
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {
                    'status': 'error',
                    'message': 'Erreur lors de la synchronisation'
                },
                status=status.HTTP_400_BAD_REQUEST
            )


class SyncStatusView(APIView):
    """
    Vue API pour renvoyer l'historique des synchronisations
    GET /api/status/
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """
        Retourne l'historique des synchronisations
        Peut être filtré par province via ?province_code=XX
        """
        province_code = request.query_params.get('province_code')
        
        queryset = Synchronisation.objects.select_related('province').all()
        
        if province_code:
            queryset = queryset.filter(province__code=province_code)
        
        # Trier par date décroissante
        queryset = queryset.order_by('-date_sync')
        
        serializer = SynchronisationSerializer(queryset, many=True)
        
        return Response({
            'count': queryset.count(),
            'results': serializer.data
        }, status=status.HTTP_200_OK)


class AdminDashboardView(APIView):
    """
    Vue pour le tableau de bord d'administration
    GET /admin/dashboard/
    Accessible uniquement au super admin
    """
    permission_classes = [IsAuthenticated, IsSuperAdmin]
    
    def get(self, request):
        """
        Rend le template dashboard.html avec les données des synchronisations
        """
        # Récupérer toutes les provinces
        provinces = Province.objects.all().order_by('nom')
        
        # Récupérer les dernières synchronisations
        synchronisations = Synchronisation.objects.select_related('province').all().order_by('-date_sync')[:50]
        
        # Statistiques par province
        stats_provinces = []
        total_termine = 0
        total_erreur = 0
        
        for province in provinces:
            syncs = Synchronisation.objects.filter(province=province)
            termine_count = syncs.filter(statut='termine').count()
            erreur_count = syncs.filter(statut='erreur').count()
            total_termine += termine_count
            total_erreur += erreur_count
            
            stats_provinces.append({
                'province': province,
                'total_syncs': syncs.count(),
                'termine': termine_count,
                'en_cours': syncs.filter(statut='en_cours').count(),
                'erreur': erreur_count,
                'derniere_sync': province.derniere_sync
            })
        
        context = {
            'user': request.user,
            'provinces': provinces,
            'synchronisations': synchronisations,
            'stats_provinces': stats_provinces,
            'total_termine': total_termine,
            'total_erreur': total_erreur
        }
        
        return render(request, 'centralisation/dashboard.html', context)
