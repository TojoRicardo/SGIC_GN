"""
URL configuration for authentication app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import UserViewSet, GendarmerieViewSet, GradeViewSet, RoleViewSet

router = DefaultRouter()
router.register('users', UserViewSet, basename='user')
router.register('gendarmeries', GendarmerieViewSet, basename='gendarmerie')
router.register('grades', GradeViewSet, basename='grade')
router.register('roles', RoleViewSet, basename='role')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', obtain_auth_token, name='login'),
]

