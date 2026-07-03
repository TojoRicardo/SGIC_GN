# pylint: disable=import-error
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    IAReconnaissanceFacialeViewSet,
    IAAnalyseStatistiqueViewSet,
    IAMatchBiometriqueViewSet,
    IAPredictionViewSet,
    IAPatternViewSet,
    IACorrelationViewSet,
    # Nouveaux endpoints IA fonctionnels
    ReconnaissanceViewSet,
    ReconnaissanceStreamingViewSet,
    PredictionViewSet,
    PatternsViewSet,
    StatistiquesIAViewSet,
    # Reconnaissance faciale ArcFace
    FaceRecognitionView,
    GenerateEmbeddingView
)

router = DefaultRouter()

# Enregistrement des ViewSets existants (gestion des données)
router.register(r'reconnaissance-faciale', IAReconnaissanceFacialeViewSet, basename='reconnaissance-faciale')
router.register(r'analyses-statistiques', IAAnalyseStatistiqueViewSet, basename='analyses-statistiques')
router.register(r'matches-biometriques', IAMatchBiometriqueViewSet, basename='matches-biometriques')
router.register(r'predictions-db', IAPredictionViewSet, basename='predictions-db')
router.register(r'patterns-db', IAPatternViewSet, basename='patterns-db')
router.register(r'correlations-db', IACorrelationViewSet, basename='correlations-db')

# URLs pour les endpoints IA fonctionnels (analyse en temps réel)
urlpatterns = [
    path('', include(router.urls)),
    # Nouveaux endpoints IA
    path('reconnaissance/', ReconnaissanceViewSet.as_view(), name='reconnaissance'),
    path('reconnaissance-streaming/', ReconnaissanceStreamingViewSet.as_view(), name='reconnaissance-streaming'),
    path('prediction/', PredictionViewSet.as_view(), name='prediction'),
    path('patterns/', PatternsViewSet.as_view(), name='patterns'),
    path('statistiques/', StatistiquesIAViewSet.as_view(), name='statistiques-ia'),
    
    # ===== RECONNAISSANCE FACIALE ARCFACE =====
    path('arcface/reconnaître/', FaceRecognitionView.as_view(), name='arcface-reconnaissance'),
    path('arcface/generer-embedding/<int:criminel_id>/', GenerateEmbeddingView.as_view(), name='arcface-generer-embedding'),
]
