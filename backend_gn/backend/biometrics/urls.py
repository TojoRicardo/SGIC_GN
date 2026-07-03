"""
URL configuration for biometrics app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EmpreinteViewSet, PhotoCriminelleViewSet,
    ReconnaissanceFacialeViewSet, CorrespondanceFacialeViewSet
)

router = DefaultRouter()
router.register('empreintes', EmpreinteViewSet, basename='empreinte')
router.register('photos', PhotoCriminelleViewSet, basename='photo-criminelle')
router.register('reconnaissances', ReconnaissanceFacialeViewSet, basename='reconnaissance-faciale')
router.register('correspondances', CorrespondanceFacialeViewSet, basename='correspondance-faciale')

urlpatterns = [
    path('', include(router.urls)),
]

