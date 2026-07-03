from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Count, Q
from datetime import datetime, timedelta
from .models import (
    RefStatutFiche,
    RefTypeInfraction,
    RefStatutAffaire,
    CriminalFicheCriminelle,
    CriminalTypeInfraction,
    CriminalInfraction
)
from .serializers import (
    RefStatutFicheSerializer,
    RefTypeInfractionSerializer,
    RefStatutAffaireSerializer,
    CriminalFicheCriminelleSerializer,
    CriminalTypeInfractionSerializer,
    CriminalInfractionSerializer
)


class RefStatutFicheViewSet(viewsets.ModelViewSet):
    queryset = RefStatutFiche.objects.all().order_by('ordre')
    serializer_class = RefStatutFicheSerializer
    permission_classes = [AllowAny]


class RefTypeInfractionViewSet(viewsets.ModelViewSet):
    queryset = RefTypeInfraction.objects.all().order_by('ordre')
    serializer_class = RefTypeInfractionSerializer
    permission_classes = [AllowAny]


class RefStatutAffaireViewSet(viewsets.ModelViewSet):
    queryset = RefStatutAffaire.objects.all().order_by('ordre')
    serializer_class = RefStatutAffaireSerializer
    permission_classes = [AllowAny]


class CriminalFicheCriminelleViewSet(viewsets.ModelViewSet):
    queryset = CriminalFicheCriminelle.objects.all()
    serializer_class = CriminalFicheCriminelleSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        """Optimiser le queryset avec les relations et filtres"""
        try:
            # Version simplifiée pour debug
            queryset = CriminalFicheCriminelle.objects.all().order_by('-date_creation')
            
            # Récupérer les paramètres de filtrage depuis la requête
            search = self.request.query_params.get('search', None)
            
            # Recherche globale (nom, prénom, surnom, numéro fiche)
            if search:
                from django.db.models import Q
                queryset = queryset.filter(
                    Q(nom__icontains=search) |
                    Q(prenom__icontains=search) |
                    Q(surnom__icontains=search) |
                    Q(numero_fiche__icontains=search)
                )
            
            return queryset
        except Exception as e:
            # Log l'erreur pour debug
            print(f"❌ ERREUR dans get_queryset: {str(e)}")
            import traceback
            traceback.print_exc()
            # Retourner un queryset vide en cas d'erreur
            return CriminalFicheCriminelle.objects.none()
    
    def retrieve(self, request, *args, **kwargs):
        """Récupérer une fiche"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def perform_create(self, serializer):
        """Enregistrer la fiche et retourner l'instance"""
        return serializer.save()
    
    def update(self, request, *args, **kwargs):
        """Mettre à jour une fiche"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def perform_update(self, serializer):
        """Exécuter la mise à jour"""
        return serializer.save()
    
    def partial_update(self, request, *args, **kwargs):
        """Mise à jour partielle (PATCH)"""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'], url_path='stats')
    def stats(self, request):
        """
        Récupérer les statistiques des fiches criminelles
        GET /api/criminel/fiches-criminelles/stats/
        """
        try:
            # Statistiques générales
            total_fiches = CriminalFicheCriminelle.objects.count()
            
            # Statistiques par niveau de danger
            par_niveau_danger = {}
            for niveau, libelle in CriminalFicheCriminelle.NIVEAU_DANGER_CHOICES:
                count = CriminalFicheCriminelle.objects.filter(niveau_danger=niveau).count()
                par_niveau_danger[libelle] = count
            
            # Statistiques par sexe
            par_sexe = {}
            for code, libelle in CriminalFicheCriminelle.SEXE_CHOICES:
                count = CriminalFicheCriminelle.objects.filter(sexe=code).count()
                par_sexe[libelle] = count
            
            # Fiches avec photos
            fiches_avec_photo = CriminalFicheCriminelle.objects.filter(photo__isnull=False).exclude(photo='').count()
            fiches_sans_photo = total_fiches - fiches_avec_photo
            
            # Fiches récentes (30 derniers jours)
            date_limite = datetime.now() - timedelta(days=30)
            fiches_recentes = CriminalFicheCriminelle.objects.filter(date_creation__gte=date_limite).count()
            
            # Statistiques par statut de fiche
            par_statut = []
            statuts = RefStatutFiche.objects.filter(actif=True)
            for statut in statuts:
                count = CriminalFicheCriminelle.objects.filter(statut_fiche=statut).count()
                par_statut.append({
                    'statut': statut.libelle,
                    'count': count
                })
            
            # Infractions totales
            total_infractions = CriminalInfraction.objects.count()
            
            # Top 5 des types d'infractions
            top_infractions = CriminalInfraction.objects.values(
                'type_infraction__libelle'
            ).annotate(
                count=Count('id')
            ).order_by('-count')[:5]
            
            # Formater les données
            top_infractions_formatted = [
                {
                    'type': item['type_infraction__libelle'] or 'Non défini',
                    'count': item['count']
                }
                for item in top_infractions
            ]
            
            # Construire la réponse
            statistiques = {
                'total_fiches': total_fiches,
                'par_niveau_danger': par_niveau_danger,
                'par_sexe': par_sexe,
                'photos': {
                    'avec_photo': fiches_avec_photo,
                    'sans_photo': fiches_sans_photo
                },
                'fiches_recentes_30j': fiches_recentes,
                'par_statut': par_statut,
                'total_infractions': total_infractions,
                'top_infractions': top_infractions_formatted
            }
            
            return Response(statistiques, status=status.HTTP_200_OK)
            
        except Exception as e:
            print(f"❌ Erreur lors de la récupération des statistiques: {str(e)}")
            import traceback
            traceback.print_exc()
            return Response(
                {'error': f'Erreur lors de la récupération des statistiques: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class CriminalTypeInfractionViewSet(viewsets.ModelViewSet):
    queryset = CriminalTypeInfraction.objects.all().order_by('-gravite')
    serializer_class = CriminalTypeInfractionSerializer
    permission_classes = [AllowAny]


class CriminalInfractionViewSet(viewsets.ModelViewSet):
    queryset = CriminalInfraction.objects.all().order_by('-date_infraction')
    serializer_class = CriminalInfractionSerializer
    permission_classes = [AllowAny]
