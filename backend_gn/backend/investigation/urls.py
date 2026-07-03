"""
URL configuration for investigation app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EnqueteViewSet, InfractionViewSet,
    SuspectViewSet, TypeInfractionViewSet
)

router = DefaultRouter()
router.register('enquetes', EnqueteViewSet, basename='enquete')
router.register('infractions', InfractionViewSet, basename='infraction')
router.register('suspects', SuspectViewSet, basename='suspect')
router.register('types-infractions', TypeInfractionViewSet, basename='type-infraction')

urlpatterns = [
    path('', include(router.urls)),
]

