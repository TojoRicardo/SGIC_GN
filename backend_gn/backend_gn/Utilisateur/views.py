from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UtilisateurCreateSerializer, UtilisateurReadSerializer, LoginSerializer, ChangePasswordSerializer
from .permissions import get_user_permissions, ROLES_PREDEFINIS, PERMISSIONS
from .session_tracker import SessionTracker

User = get_user_model()

class UtilisateurViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        """Utiliser différents serializers pour la lecture et l'écriture"""
        if self.action in ['list', 'retrieve']:
            return UtilisateurReadSerializer
        return UtilisateurCreateSerializer
    
    @action(detail=False, methods=['get'], url_path='actifs')
    def active_users(self, request):
        """Récupère la liste de tous les utilisateurs actuellement connectés"""
        active_users = SessionTracker.get_all_active_users()
        return Response({
            'count': len(active_users),
            'users': active_users
        })
    
    @action(detail=False, methods=['get'], url_path='actifs/enqueteurs-principaux')
    def active_investigators(self, request):
        """Récupère spécifiquement les Enquêteurs Principaux actuellement connectés"""
        investigators = SessionTracker.get_active_investigators()
        return Response({
            'count': len(investigators),
            'investigators': investigators
        })
    
    @action(detail=False, methods=['get'], url_path='actifs/par-role')
    def active_by_role(self, request):
        """Récupère les utilisateurs actifs groupés par rôle"""
        role = request.query_params.get('role', None)
        
        if role:
            users = SessionTracker.get_active_users_by_role(role)
            return Response({
                'role': role,
                'count': len(users),
                'users': users
            })
        else:
            # Retourner tous les rôles avec leurs utilisateurs actifs
            result = {}
            for role_name in ROLES_PREDEFINIS.keys():
                users = SessionTracker.get_active_users_by_role(role_name)
                result[role_name] = {
                    'count': len(users),
                    'users': users
                }
            
            return Response(result)


class LoginView(APIView):
    permission_classes = [AllowAny]  # Autoriser l'accès sans authentification
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            
            # Marquer l'utilisateur comme actif
            SessionTracker.mark_user_active(user)
            
            # Récupérer les permissions de l'utilisateur
            permissions = get_user_permissions(user)
            
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': {
                    'id': user.id,
                    'email': user.email,
                    'username': user.username,
                    'nom': getattr(user, 'nom', ''),
                    'prenom': getattr(user, 'prenom', ''),
                    'role': getattr(user, 'role', ''),
                    'grade': getattr(user, 'grade', ''),
                    'matricule': getattr(user, 'matricule', ''),
                    'permissions': permissions,
                }
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CurrentUserView(APIView):
    """
    Vue pour récupérer les informations de l'utilisateur actuellement connecté
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        
        # Rafraîchir l'activité de l'utilisateur
        SessionTracker.refresh_user_activity(user)
        
        # Récupérer les permissions
        permissions = get_user_permissions(user)
        
        return Response({
            'id': user.id,
            'email': user.email,
            'username': user.username,
            'nom': getattr(user, 'nom', ''),
            'prenom': getattr(user, 'prenom', ''),
            'role': getattr(user, 'role', ''),
            'grade': getattr(user, 'grade', ''),
            'matricule': getattr(user, 'matricule', ''),
            'telephone': getattr(user, 'telephone', ''),
            'adresse': getattr(user, 'adresse', ''),
            'statut': getattr(user, 'statut', 'actif'),
            'permissions': permissions,
        })


class ChangePasswordView(APIView):
    """
    Vue pour permettre à l'utilisateur de changer son mot de passe
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Mot de passe modifié avec succès.'
            }, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):
    """
    Vue pour déconnecter un utilisateur
    Permissif : fonctionne même si le token est expiré
    """
    permission_classes = [AllowAny]  # Permettre le logout même avec token expiré
    
    def post(self, request):
        try:
            # Marquer l'utilisateur comme inactif (si authentifié)
            if request.user and request.user.is_authenticated:
                SessionTracker.mark_user_inactive(request.user)
            
            # Blacklister le refresh token si fourni
            refresh_token = request.data.get('refresh_token')
            if refresh_token:
                try:
                    token = RefreshToken(refresh_token)
                    token.blacklist()
                except Exception as e:
                    print(f"Erreur lors du blacklistage du token: {e}")
                    # Continuer même si le blacklistage échoue
            
            return Response({
                'message': 'Déconnexion réussie'
            }, status=status.HTTP_200_OK)
        except Exception as e:
            # Toujours retourner succès pour le logout
            return Response({
                'message': 'Déconnexion réussie'
            }, status=status.HTTP_200_OK)


class PermissionsView(APIView):
    """
    Vue pour récupérer la liste des permissions et rôles disponibles
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        return Response({
            'permissions': PERMISSIONS,
            'roles': ROLES_PREDEFINIS,
        })