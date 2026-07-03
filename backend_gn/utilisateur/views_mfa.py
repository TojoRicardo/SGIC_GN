"""
Vues pour la gestion du MFA (Multi-Factor Authentication)
"""

import logging
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.decorators import action
from django.utils import timezone
from .mfa_otp import (
    generate_otp_email,
    verify_otp,
    get_qr_code_for_user,
    verify_totp_code,
    is_mfa_required,
    get_or_create_totp_secret
)
import logging

logger = logging.getLogger(__name__)
from .models_otp import OTPVerification, MFASecret
from audit.middleware import get_current_request

logger = logging.getLogger(__name__)


class VerifyOTPView(APIView):
    """
    Vue pour vérifier un code OTP après la connexion.
    POST /api/utilisateur/verify-otp/
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Vérifie un code OTP.
        
        Body:
        {
            "user_id": 1,
            "otp_code": "123456",
            "secret_key": "optional_secret_key"
        }
        """
        user_id = request.data.get('user_id')
        otp_code = request.data.get('otp_code')
        secret_key = request.data.get('secret_key')
        
        if not user_id or not otp_code:
            return Response({
                'error': 'user_id et otp_code sont requis'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({
                'error': 'Utilisateur non trouvé'
            }, status=status.HTTP_404_NOT_FOUND)
        
        # Récupérer l'adresse IP
        ip_address = None
        if request:
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip_address = x_forwarded_for.split(',')[0]
            else:
                ip_address = request.META.get('REMOTE_ADDR')
        
        # Nettoyer le code OTP (enlever les espaces)
        otp_code = str(otp_code).strip().replace(' ', '')
        
        # Logger pour le débogage
        logger.info(f"Tentative de vérification OTP pour {user.username}: code={otp_code[:2]}**, user_id={user_id}, has_secret_key={bool(secret_key)}")
        
        # Vérifier que le code a 6 chiffres
        if len(otp_code) != 6 or not otp_code.isdigit():
            logger.warning(f"Code OTP invalide pour {user.username}: longueur={len(otp_code)}, est_digit={otp_code.isdigit()}")
            return Response({
                'success': False,
                'error': 'Le code OTP doit contenir exactement 6 chiffres'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Vérifier l'OTP
        success, message, otp_verification = verify_otp(
            user=user,
            otp_code=otp_code,
            secret_key=secret_key,
            ip_address=ip_address
        )
        
        if success:
            # Générer les tokens JWT
            from rest_framework_simplejwt.tokens import RefreshToken
            from .permissions import get_user_permissions
            
            refresh = RefreshToken.for_user(user)
            
            # Mettre le statut de l'utilisateur à "actif"
            user.statut = 'actif'
            user.save(update_fields=['statut'])
            
            # Récupérer les permissions
            permissions = get_user_permissions(user)
            
            return Response({
                'success': True,
                'message': message,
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
                    'statut': user.statut,
                    'permissions': permissions,
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': message
            }, status=status.HTTP_400_BAD_REQUEST)


class ResendOTPView(APIView):
    """
    Vue pour renvoyer un code OTP.
    POST /api/utilisateur/resend-otp/
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Renvoie un nouveau code OTP.
        
        Body:
        {
            "user_id": 1
        }
        """
        user_id = request.data.get('user_id')
        
        if not user_id:
            return Response({
                'error': 'user_id est requis'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({
                'error': 'Utilisateur non trouvé'
            }, status=status.HTTP_404_NOT_FOUND)
        
        # Récupérer l'adresse IP
        ip_address = None
        if request:
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip_address = x_forwarded_for.split(',')[0]
            else:
                ip_address = request.META.get('REMOTE_ADDR')
        
        # Générer un nouveau code OTP
        secret_key, otp_code = generate_otp_email(user, ip_address=ip_address)
        
        if secret_key:
            return Response({
                'success': True,
                'message': 'Un nouveau code OTP a été envoyé à votre adresse email.',
                'secret_key': secret_key  # Pour le frontend
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': 'Erreur lors de l\'envoi du code OTP. Veuillez réessayer.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class TOTPQRCodeView(APIView):
    """
    Vue pour générer un QR Code pour Google Authenticator.
    GET /api/utilisateur/totp-qrcode/
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Génère un QR Code pour configurer Google Authenticator."""
        user = request.user
        
        qr_code_base64, provisioning_uri = get_qr_code_for_user(user)
        
        if qr_code_base64:
            return Response({
                'success': True,
                'qr_code': qr_code_base64,
                'provisioning_uri': provisioning_uri,
                'message': 'Scannez ce QR Code avec Google Authenticator'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': 'Erreur lors de la génération du QR Code'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ActivateTOTPView(APIView):
    """
    Vue pour activer le TOTP (Google Authenticator) pour un utilisateur.
    POST /api/utilisateur/activate-totp/
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        Active le TOTP après vérification d'un code de test.
        
        Body:
        {
            "totp_code": "123456"
        }
        """
        totp_code = request.data.get('totp_code')
        
        if not totp_code:
            return Response({
                'error': 'totp_code est requis'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        user = request.user
        
        # Vérifier le code TOTP
        success, message = verify_totp_code(user, totp_code)
        
        if success:
            # Activer le TOTP
            mfa_secret, _ = get_or_create_totp_secret(user)
            mfa_secret.is_active = True
            mfa_secret.save(update_fields=['is_active'])
            
            # Activer le MFA pour l'utilisateur
            user.mfa_enabled = True
            user.save(update_fields=['mfa_enabled'])
            
            # Enregistrer dans l'audit
            try:
                from audit.signals import enregistrer_action_audit
                ip_address = request.META.get('REMOTE_ADDR')
                enregistrer_action_audit(
                    user=user,
                    action='creation',
                    ressource='MFA TOTP',
                    ip_address=ip_address,
                    details={'action': 'activation', 'method': 'totp'}
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            return Response({
                'success': True,
                'message': 'Authentification TOTP activée avec succès.'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': message
            }, status=status.HTTP_400_BAD_REQUEST)


class DisableMFAView(APIView):
    """
    Vue pour désactiver le MFA pour un utilisateur.
    POST /api/utilisateur/disable-mfa/
    Nécessite une vérification OTP pour confirmer.
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        Désactive le MFA après vérification d'un code OTP.
        
        Body:
        {
            "otp_code": "123456",  // Code OTP ou TOTP pour confirmer
            "method": "email"  // ou "totp"
        }
        """
        otp_code = request.data.get('otp_code')
        method = request.data.get('method', 'email')
        
        if not otp_code:
            return Response({
                'error': 'otp_code est requis pour désactiver le MFA'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        user = request.user
        
        # Vérifier le code selon la méthode
        if method == 'totp':
            success, message = verify_totp_code(user, otp_code)
        else:
            # Vérifier un code OTP par email
            success, message, _ = verify_otp(
                user=user,
                otp_code=otp_code,
                ip_address=request.META.get('REMOTE_ADDR')
            )
        
        if success:
            # Désactiver le MFA
            user.mfa_enabled = False
            user.save(update_fields=['mfa_enabled'])
            
            # Désactiver le TOTP si activé
            try:
                from .models_otp import MFASecret
                mfa_secret = MFASecret.objects.get(user=user)
                mfa_secret.is_active = False
                mfa_secret.save(update_fields=['is_active'])
            except MFASecret.DoesNotExist:
                pass
            
            # Enregistrer dans l'audit
            try:
                from audit.signals import enregistrer_action_audit
                ip_address = request.META.get('REMOTE_ADDR')
                enregistrer_action_audit(
                    user=user,
                    action='suppression',
                    ressource='MFA',
                    ip_address=ip_address,
                    details={'action': 'desactivation', 'method': method}
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            return Response({
                'success': True,
                'message': 'MFA désactivé avec succès.'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': f'Code invalide. {message}'
            }, status=status.HTTP_400_BAD_REQUEST)


class EnableMFAView(APIView):
    """
    Vue pour activer le MFA pour un utilisateur.
    POST /api/utilisateur/enable-mfa/
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        Active le MFA pour l'utilisateur.
        
        Body:
        {
            "method": "email"  // ou "totp"
        }
        """
        method = request.data.get('method', 'email')
        user = request.user
        
        # Activer le MFA
        user.mfa_enabled = True
        user.save(update_fields=['mfa_enabled'])
        
        # Si méthode TOTP, s'assurer que la clé secrète existe
        if method == 'totp':
            get_or_create_totp_secret(user)
        
        # Enregistrer dans l'audit
        try:
            from audit.signals import enregistrer_action_audit
            ip_address = request.META.get('REMOTE_ADDR')
            enregistrer_action_audit(
                user=user,
                action='creation',
                ressource='MFA',
                ip_address=ip_address,
                details={'action': 'activation', 'method': method}
            )
        except Exception as audit_error:
            logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
        
        return Response({
            'success': True,
            'message': f'MFA activé avec succès (méthode: {method}).'
        }, status=status.HTTP_200_OK)


class VerifyTOTPView(APIView):
    """
    Vue pour vérifier un code TOTP lors de la connexion.
    POST /api/utilisateur/verify-totp/
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Vérifie un code TOTP pour la connexion.
        
        Body:
        {
            "user_id": 1,
            "totp_code": "123456"
        }
        """
        user_id = request.data.get('user_id')
        totp_code = request.data.get('totp_code')
        
        if not user_id or not totp_code:
            return Response({
                'error': 'user_id et totp_code sont requis'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({
                'error': 'Utilisateur non trouvé'
            }, status=status.HTTP_404_NOT_FOUND)
        
        # Vérifier le code TOTP
        success, message = verify_totp_code(user, totp_code)
        
        if success:
            # Générer les tokens JWT
            from rest_framework_simplejwt.tokens import RefreshToken
            from .permissions import get_user_permissions
            
            refresh = RefreshToken.for_user(user)
            
            # Mettre le statut de l'utilisateur à "actif"
            user.statut = 'actif'
            user.save(update_fields=['statut'])
            
            # Récupérer les permissions
            permissions = get_user_permissions(user)
            
            return Response({
                'success': True,
                'message': message,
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
                    'statut': user.statut,
                    'permissions': permissions,
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': message
            }, status=status.HTTP_400_BAD_REQUEST)


class MFAStatusView(APIView):
    """
    Vue pour vérifier le statut MFA d'un utilisateur.
    GET /api/utilisateur/mfa-status/
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Retourne le statut MFA de l'utilisateur."""
        user = request.user
        
        mfa_required = is_mfa_required(user)
        mfa_enabled = getattr(user, 'mfa_enabled', False)
        
        # Vérifier si TOTP est activé
        totp_active = False
        try:
            mfa_secret = MFASecret.objects.get(user=user)
            totp_active = mfa_secret.is_active
        except MFASecret.DoesNotExist:
            pass
        
        return Response({
            'mfa_required': mfa_required,
            'mfa_enabled': mfa_enabled,
            'totp_active': totp_active,
            'has_pending_otp': OTPVerification.objects.filter(
                user=user,
                is_verified=False,
                expires_at__gt=timezone.now()
            ).exists()
        }, status=status.HTTP_200_OK)

