"""
URL configuration for referentiels app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RefStatutFicheViewSet, RefTypeInfractionViewSet,
    RefStatutAffaireViewSet, RefTypePhotoViewSet,
    RefTypeRapportViewSet, RefFormatRapportViewSet,
    RefTypeNotificationViewSet, RefStatutCompteViewSet,
    RefTypeSessionViewSet, RefTypeBiometrieViewSet,
    RefTypePredictionViewSet
)

router = DefaultRouter()
router.register('statuts-fiches', RefStatutFicheViewSet, basename='statut-fiche')
router.register('types-infractions', RefTypeInfractionViewSet, basename='type-infraction')
router.register('statuts-affaires', RefStatutAffaireViewSet, basename='statut-affaire')
router.register('types-photos', RefTypePhotoViewSet, basename='type-photo')
router.register('types-rapports', RefTypeRapportViewSet, basename='type-rapport')
router.register('formats-rapports', RefFormatRapportViewSet, basename='format-rapport')
router.register('types-notifications', RefTypeNotificationViewSet, basename='type-notification')
router.register('statuts-comptes', RefStatutCompteViewSet, basename='statut-compte')
router.register('types-sessions', RefTypeSessionViewSet, basename='type-session')
router.register('types-biometrie', RefTypeBiometrieViewSet, basename='type-biometrie')
router.register('types-predictions', RefTypePredictionViewSet, basename='type-prediction')

urlpatterns = [
    path('', include(router.urls)),
]

