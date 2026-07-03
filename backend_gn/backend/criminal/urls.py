"""
URL configuration for criminal app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CriminalViewSet, FicheCriminelleViewSet, AntecedentViewSet

router = DefaultRouter()
router.register('criminals', CriminalViewSet, basename='criminal')
router.register('fiches', FicheCriminelleViewSet, basename='fiche-criminelle')
router.register('antecedents', AntecedentViewSet, basename='antecedent')

urlpatterns = [
    path('', include(router.urls)),
]

