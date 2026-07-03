"""
URL configuration for audit app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AuditTrailViewSet, HistoriqueModificationViewSet

router = DefaultRouter()
router.register('trails', AuditTrailViewSet, basename='audit-trail')
router.register('historique', HistoriqueModificationViewSet, basename='historique-modification')

urlpatterns = [
    path('', include(router.urls)),
]

