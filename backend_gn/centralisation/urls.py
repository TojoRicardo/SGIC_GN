"""
URLs pour l'application centralisation
Configuration des routes API REST et interface web
"""

from django.urls import path
from . import views

urlpatterns = [
    # API REST (backend → backend)
    path('api/sync/', views.SyncDataView.as_view(), name='sync_data'),
    path('api/status/', views.SyncStatusView.as_view(), name='sync_status'),
    
    # Interface web d'administration
    path('admin/dashboard/', views.AdminDashboardView.as_view(), name='centralisation_dashboard'),
]
