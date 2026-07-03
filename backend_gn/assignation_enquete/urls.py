from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AssignationEnqueteViewSet, EmailNotificationViewSet

router = DefaultRouter()
router.register('assignations', AssignationEnqueteViewSet, basename='assignation-enquete')
router.register('emails-journal', EmailNotificationViewSet, basename='assignation-emails-log')

urlpatterns = [
    path('', include(router.urls)),
]

