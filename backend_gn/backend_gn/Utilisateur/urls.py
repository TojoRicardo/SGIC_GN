from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UtilisateurViewSet, LoginView, CurrentUserView, LogoutView, PermissionsView, ChangePasswordView
from .views_connection import (
    UserConnectionLogViewSet, 
    UserConnectionStatsViewSet,
    ConnectionDetectionView,
    DisconnectionView
)

router = DefaultRouter()
router.register(r'utilisateurs', UtilisateurViewSet, basename='utilisateur')
router.register(r'connections', UserConnectionLogViewSet, basename='connection')
router.register(r'connection-stats', UserConnectionStatsViewSet, basename='connection-stats')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('me/', CurrentUserView.as_view(), name='current-user'),
    path('permissions/', PermissionsView.as_view(), name='permissions'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    
    # Nouvelles routes pour la détection de connexion
    path('detect-connection/', ConnectionDetectionView.as_view(), name='detect-connection'),
    path('disconnect/', DisconnectionView.as_view(), name='disconnect'),
]
