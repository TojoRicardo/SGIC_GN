"""
URLs pour INTERPOL IFRS
Routes API RESTful
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PersonViewSet,
    BiometricImageViewSet,
    FaceEncodingViewSet,
    AuditLogViewSet,
    SearchAPIView,
    SearchResultsViewSet,
)

# Router pour les ViewSets
router = DefaultRouter()
router.register(r'persons', PersonViewSet, basename='person')
router.register(r'biometric-images', BiometricImageViewSet, basename='biometric-image')
router.register(r'face-encodings', FaceEncodingViewSet, basename='face-encoding')
router.register(r'audit-logs', AuditLogViewSet, basename='audit-log')
router.register(r'search-results', SearchResultsViewSet, basename='search-result')

# URLs
urlpatterns = [
    # Router URLs
    path('', include(router.urls)),
    
    # Search endpoint (non-CRUD)
    path('search/', SearchAPIView.as_view(), name='search'),
]

