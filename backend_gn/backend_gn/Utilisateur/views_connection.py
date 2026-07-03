"""
Vues API pour la détection et gestion des connexions utilisateurs
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.db.models import Q, Count
from datetime import timedelta
import re

from .models_connection import UserConnectionLog, UserConnectionStats
from .serializers_connection import (
    UserConnectionLogSerializer,
    UserConnectionLogCreateSerializer,
    UserConnectionStatsSerializer,
    ActiveConnectionSerializer,
    ConnectionDetectionSerializer
)
from .permissions import get_user_permissions, get_role_permissions, ROLES_PREDEFINIS

User = get_user_model()


def get_client_ip(request):
    """Extrait l'adresse IP du client"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def parse_user_agent(user_agent_string):
    """Parse le user agent pour extraire des informations (version simplifiée)"""
    if not user_agent_string:
        return {
            'device_type': 'Desktop',
            'browser': 'Unknown',
            'os': 'Unknown'
        }
    
    ua_lower = user_agent_string.lower()
    
    # Détecter le type d'appareil
    if 'mobile' in ua_lower or 'android' in ua_lower or 'iphone' in ua_lower:
        device_type = 'Mobile'
    elif 'tablet' in ua_lower or 'ipad' in ua_lower:
        device_type = 'Tablet'
    else:
        device_type = 'Desktop'
    
    # Détecter le navigateur
    if 'chrome' in ua_lower and 'edg' not in ua_lower:
        browser = 'Chrome'
    elif 'firefox' in ua_lower:
        browser = 'Firefox'
    elif 'safari' in ua_lower and 'chrome' not in ua_lower:
        browser = 'Safari'
    elif 'edg' in ua_lower:
        browser = 'Edge'
    elif 'opera' in ua_lower or 'opr' in ua_lower:
        browser = 'Opera'
    else:
        browser = 'Unknown'
    
    # Détecter l'OS
    if 'windows' in ua_lower:
        os = 'Windows'
    elif 'mac' in ua_lower or 'darwin' in ua_lower:
        os = 'MacOS'
    elif 'linux' in ua_lower:
        os = 'Linux'
    elif 'android' in ua_lower:
        os = 'Android'
    elif 'ios' in ua_lower or 'iphone' in ua_lower or 'ipad' in ua_lower:
        os = 'iOS'
    else:
        os = 'Unknown'
    
    return {
        'device_type': device_type,
        'browser': browser,
        'os': os
    }


def get_redirect_url_for_role(role):
    """Détermine l'URL de redirection selon le rôle"""
    role_redirects = {
        'Administrateur Système': '/admin/dashboard',
        'Enquêteur Principal': '/enquetes/dashboard',
        'Enquêteur Junior': '/enquetes/liste',
        'Analyste': '/rapports/dashboard',
        'Opérateur de Saisie': '/fiches-criminelles/creation',
        'Superviseur': '/supervision/dashboard',
    }
    return role_redirects.get(role, '/dashboard')


class UserConnectionLogViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD complet pour les logs de connexion
    """
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Filtre les logs selon le rôle de l'utilisateur"""
        user = self.request.user
        
        # Admin voit tout
        if user.is_superuser or user.role == 'Administrateur Système':
            return UserConnectionLog.objects.all().select_related('user')
        
        # Superviseur voit tout sauf admin
        if user.role == 'Superviseur':
            return UserConnectionLog.objects.exclude(
                user__role='Administrateur Système'
            ).select_related('user')
        
        # Les autres voient uniquement leurs propres logs
        return UserConnectionLog.objects.filter(user=user)

    def get_serializer_class(self):
        """Utilise différents serializers selon l'action"""
        if self.action == 'create':
            return UserConnectionLogCreateSerializer
        return UserConnectionLogSerializer

    @action(detail=False, methods=['get'])
    def active(self, request):
        """Liste toutes les connexions actives"""
        active_connections = UserConnectionLog.get_active_connections()
        serializer = ActiveConnectionSerializer(active_connections, many=True)
        return Response({
            'count': active_connections.count(),
            'connections': serializer.data
        })

    @action(detail=False, methods=['get'])
    def by_role(self, request):
        """Liste les connexions actives par rôle"""
        role = request.query_params.get('role')
        
        if not role:
            # Retourner toutes les connexions groupées par rôle
            result = {}
            for role_name in ROLES_PREDEFINIS.keys():
                connections = UserConnectionLog.get_active_connections_by_role(role_name)
                result[role_name] = {
                    'count': connections.count(),
                    'connections': ActiveConnectionSerializer(connections, many=True).data
                }
            return Response(result)
        
        # Retourner les connexions pour un rôle spécifique
        connections = UserConnectionLog.get_active_connections_by_role(role)
        serializer = ActiveConnectionSerializer(connections, many=True)
        return Response({
            'role': role,
            'count': connections.count(),
            'connections': serializer.data
        })

    @action(detail=False, methods=['get'])
    def my_sessions(self, request):
        """Liste les sessions de l'utilisateur connecté"""
        user = request.user
        sessions = UserConnectionLog.objects.filter(user=user)[:10]
        serializer = UserConnectionLogSerializer(sessions, many=True)
        return Response({
            'count': sessions.count(),
            'sessions': serializer.data
        })

    @action(detail=True, methods=['post'])
    def end_session(self, request, pk=None):
        """Termine une session spécifique"""
        connection = self.get_object()
        
        # Vérifier les permissions
        if connection.user != request.user and not request.user.is_superuser:
            return Response(
                {'error': 'Vous ne pouvez terminer que vos propres sessions'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        connection.end_session()
        serializer = UserConnectionLogSerializer(connection)
        return Response({
            'message': 'Session terminée avec succès',
            'connection': serializer.data
        })

    @action(detail=False, methods=['post'])
    def end_all_my_sessions(self, request):
        """Termine toutes les sessions de l'utilisateur connecté"""
        user = request.user
        UserConnectionLog.end_all_user_sessions(user)
        return Response({
            'message': 'Toutes vos sessions ont été terminées'
        })

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques globales des connexions"""
        # Total de connexions actives
        active_count = UserConnectionLog.objects.filter(is_active=True).count()
        
        # Connexions par rôle
        by_role = {}
        for role_name in ROLES_PREDEFINIS.keys():
            count = UserConnectionLog.objects.filter(
                is_active=True,
                user_role=role_name
            ).count()
            by_role[role_name] = count
        
        # Connexions des dernières 24h
        last_24h = timezone.now() - timedelta(hours=24)
        recent_connections = UserConnectionLog.objects.filter(
            login_time__gte=last_24h
        ).count()
        
        # Durée moyenne des sessions
        completed_sessions = UserConnectionLog.objects.filter(
            logout_time__isnull=False,
            session_duration__isnull=False
        )
        
        avg_duration = 0
        if completed_sessions.exists():
            total_duration = sum(s.session_duration for s in completed_sessions)
            avg_duration = total_duration // completed_sessions.count()
        
        return Response({
            'active_connections': active_count,
            'connections_by_role': by_role,
            'connections_last_24h': recent_connections,
            'average_session_duration': avg_duration,
            'average_session_formatted': f"{avg_duration // 60}m {avg_duration % 60}s"
        })


class UserConnectionStatsViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet en lecture seule pour les statistiques de connexion
    """
    queryset = UserConnectionStats.objects.all().select_related('user')
    serializer_class = UserConnectionStatsSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def my_stats(self, request):
        """Statistiques de l'utilisateur connecté"""
        user = request.user
        stats, created = UserConnectionStats.objects.get_or_create(user=user)
        
        if not created:
            stats.update_stats()
        
        serializer = UserConnectionStatsSerializer(stats)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_stats(self, request, pk=None):
        """Force la mise à jour des statistiques"""
        stats = self.get_object()
        stats.update_stats()
        serializer = UserConnectionStatsSerializer(stats)
        return Response({
            'message': 'Statistiques mises à jour',
            'stats': serializer.data
        })


class ConnectionDetectionView(APIView):
    """
    Vue pour détecter la connexion et déterminer la redirection
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Enregistre une nouvelle connexion et retourne les informations de redirection
        """
        user = request.user
        
        # Extraire les informations de la requête
        ip_address = get_client_ip(request)
        user_agent_string = request.META.get('HTTP_USER_AGENT', '')
        ua_info = parse_user_agent(user_agent_string)
        
        # Déterminer l'URL de redirection
        redirect_url = get_redirect_url_for_role(user.role)
        
        # Créer le log de connexion
        connection_log = UserConnectionLog.objects.create(
            user=user,
            ip_address=ip_address,
            user_agent=user_agent_string,
            device_type=ua_info['device_type'],
            browser=ua_info['browser'],
            user_role=user.role,
            user_email=user.email,
            user_name=f"{user.prenom} {user.nom}" if user.prenom and user.nom else user.username,
            redirect_url=redirect_url,
            redirect_success=True,
            is_active=True
        )
        
        # Obtenir ou créer les statistiques
        stats, created = UserConnectionStats.objects.get_or_create(user=user)
        stats.increment_connections()
        stats.reset_failed_attempts()
        
        # Mettre à jour les informations de dernière connexion
        stats.last_login_ip = ip_address
        stats.last_login_device = ua_info['device_type']
        stats.save()
        
        # Obtenir les permissions
        permissions = get_user_permissions(user)
        
        # Préparer la réponse
        response_data = {
            'user_id': user.id,
            'user_email': user.email,
            'user_role': user.role,
            'redirect_url': redirect_url,
            'permissions': permissions,
            'should_redirect': True,
            'connection_log_id': str(connection_log.id),
            'device_info': ua_info,
            'session_info': {
                'login_time': connection_log.login_time,
                'ip_address': ip_address,
            }
        }
        
        serializer = ConnectionDetectionSerializer(data=response_data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(response_data, status=status.HTTP_201_CREATED)

    def get(self, request):
        """
        Obtient les informations de connexion actuelle de l'utilisateur
        """
        user = request.user
        
        # Trouver la session active
        active_session = UserConnectionLog.objects.filter(
            user=user,
            is_active=True
        ).first()
        
        if not active_session:
            return Response(
                {'error': 'Aucune session active trouvée'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = UserConnectionLogSerializer(active_session)
        return Response({
            'current_session': serializer.data,
            'redirect_url': get_redirect_url_for_role(user.role),
            'permissions': get_user_permissions(user)
        })


class DisconnectionView(APIView):
    """
    Vue pour enregistrer la déconnexion
    """
    permission_classes = [AllowAny]  # Permettre même avec token expiré

    def post(self, request):
        """Enregistre la déconnexion de l'utilisateur"""
        if request.user and request.user.is_authenticated:
            # Terminer toutes les sessions actives
            UserConnectionLog.end_all_user_sessions(request.user)
            
            return Response({
                'message': 'Déconnexion enregistrée avec succès'
            })
        
        return Response({
            'message': 'Déconnexion effectuée'
        })

