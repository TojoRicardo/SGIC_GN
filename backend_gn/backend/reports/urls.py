"""
URL configuration for reports app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RapportViewSet, StatistiqueViewSet

router = DefaultRouter()
router.register('rapports', RapportViewSet, basename='rapport')
router.register('statistiques', StatistiqueViewSet, basename='statistique')

urlpatterns = [
    path('', include(router.urls)),
]

