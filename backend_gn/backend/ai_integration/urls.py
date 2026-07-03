"""
URL configuration for ai_integration app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PredictionIAViewSet, ResultatAnalyseViewSet

router = DefaultRouter()
router.register('predictions', PredictionIAViewSet, basename='prediction-ia')
router.register('analyses', ResultatAnalyseViewSet, basename='resultat-analyse')

urlpatterns = [
    path('', include(router.urls)),
]

