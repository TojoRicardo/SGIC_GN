"""
URL configuration for evidence app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PreuveViewSet, TypePreuveViewSet, RapportScientifiqueViewSet

router = DefaultRouter()
router.register('preuves', PreuveViewSet, basename='preuve')
router.register('types-preuves', TypePreuveViewSet, basename='type-preuve')
router.register('rapports', RapportScientifiqueViewSet, basename='rapport-scientifique')

urlpatterns = [
    path('', include(router.urls)),
]

