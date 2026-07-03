"""
Views for ai_integration app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import PredictionIA, ResultatAnalyse
from .serializers import PredictionIASerializer, ResultatAnalyseSerializer


class PredictionIAViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des prédictions IA
    """
    queryset = PredictionIA.objects.all()
    serializer_class = PredictionIASerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type_prediction', 'validee', 'enquete', 'criminel']
    search_fields = ['titre', 'description']
    ordering_fields = ['created_at', 'score_confiance']
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def valider(self, request, pk=None):
        """Valide une prédiction"""
        prediction = self.get_object()
        prediction.validee = True
        prediction.validee_par = request.user
        prediction.save()
        
        serializer = self.get_serializer(prediction)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def haute_confiance(self, request):
        """Liste les prédictions avec haute confiance (>0.8)"""
        predictions = self.queryset.filter(score_confiance__gte=0.8)
        serializer = self.get_serializer(predictions, many=True)
        return Response(serializer.data)


class ResultatAnalyseViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des résultats d'analyses
    """
    queryset = ResultatAnalyse.objects.all()
    serializer_class = ResultatAnalyseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type_analyse', 'analyste']
    search_fields = ['titre', 'description']
    ordering_fields = ['date_analyse', 'accuracy']
    
    def perform_create(self, serializer):
        serializer.save(analyste=self.request.user)

