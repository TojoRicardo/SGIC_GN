"""
Service MFA/OTP pour l'authentification à deux facteurs
"""

import pyotp
import qrcode
import io
import base64
import logging
import hashlib
import secrets
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models_otp import OTPVerification, MFASecret

logger = logging.getLogger(__name__)

# Durée de validité des codes OTP (en secondes)
OTP_VALIDITY_DURATION = 30  # 30 secondes (selon spécification)
OTP_INTERVAL = 30  # Intervalle pour TOTP (30 secondes)
OTP_MAX_ATTEMPTS = 5  # Nombre maximum de tentatives
OTP_BLOCK_DURATION = 300  # Blocage de 5 minutes après échecs répétés

# Clé de chiffrement pour les secrets MFA (générée automatiquement ou depuis settings)
def get_encryption_key():
    """Récupère ou génère une clé de chiffrement pour les secrets MFA."""
    try:
        from cryptography.fernet import Fernet
        key = getattr(settings, 'MFA_ENCRYPTION_KEY', None)
        if not key:
            # Générer une clé si elle n'existe pas (pour développement uniquement)
            key = Fernet.generate_key().decode()
            logger.warning("MFA_ENCRYPTION_KEY non configurée, génération automatique (à configurer en production)")
        return key.encode() if isinstance(key, str) else key
    except ImportError:
        logger.error("cryptography non installé, chiffrement désactivé")
        return None


def hash_secret(secret_key):
    """Hache une clé secrète pour le stockage."""
    return hashlib.sha256(secret_key.encode()).hexdigest()


def encrypt_secret(secret_key):
    """Encrypte une clé secrète pour le stockage."""
    try:
        from cryptography.fernet import Fernet
        key = get_encryption_key()
        if not key:
            return None
        f = Fernet(key)
        return f.encrypt(secret_key.encode()).decode()
    except Exception as e:
        logger.error(f"Erreur lors du chiffrement du secret: {e}")
        return None


def decrypt_secret(encrypted_secret):
    """Déchiffre une clé secrète."""
    try:
        from cryptography.fernet import Fernet
        key = get_encryption_key()
        if not key:
            return None
        f = Fernet(key)
        return f.decrypt(encrypted_secret.encode()).decode()
    except Exception as e:
        logger.error(f"Erreur lors du déchiffrement du secret: {e}")
        return None


def generate_otp_email(user, ip_address=None):
    """
    Génère un code OTP et l'envoie par email à l'utilisateur.
    Code valide pendant 30 secondes.
    
    Args:
        user: Instance de l'utilisateur
        ip_address: Adresse IP de la requête (optionnel)
    
    Returns:
        tuple: (secret_key, otp_code) ou (None, None) en cas d'erreur
    """
    try:
        # Vérifier si l'utilisateur n'est pas bloqué
        recent_failed = OTPVerification.objects.filter(
            user=user,
            is_verified=False,
            blocked_until__gt=timezone.now()
        ).exists()
        
        if recent_failed:
            logger.warning(f"Tentative de génération OTP pour utilisateur bloqué: {user.username}")
            return None, None
        
        # Générer une clé secrète
        secret_key = pyotp.random_base32()
        
        # Créer un TOTP avec validité de 30 secondes
        totp = pyotp.TOTP(secret_key, interval=OTP_INTERVAL)
        otp_code = totp.now()
        
        # Calculer la date d'expiration (30 secondes)
        expires_at = timezone.now() + timedelta(seconds=OTP_VALIDITY_DURATION)
        
        # Créer l'enregistrement OTP
        otp_verification = OTPVerification.objects.create(
            user=user,
            secret_key=secret_key,
            otp_code=otp_code,
            expires_at=expires_at,
            method='email',
            ip_address=ip_address
        )
        
        # Envoyer l'email
        try:
            # Vérifier si l'email est configuré
            email_backend = getattr(settings, 'EMAIL_BACKEND', None)
            email_host = getattr(settings, 'EMAIL_HOST', None)
            
            # En mode développement, si l'email n'est pas configuré, logger le code dans la console
            if email_backend == 'django.core.mail.backends.console.EmailBackend' or not email_host:
                logger.warning(f"EMAIL non configuré - Code OTP pour {user.username}: {otp_code}")
                # Ne pas supprimer l'enregistrement, permettre la vérification manuelle
            else:
                send_mail(
                    subject='Code de verification SGIC',
                    message=f"""Bonjour {user.get_full_name() or user.username},

Votre code de vérification pour accéder au système SGIC est :

    {otp_code}

[IMPORTANT] Ce code est valide pendant 30 secondes seulement (jusqu'a {expires_at.strftime('%H:%M:%S')}).

Vous avez 5 tentatives maximum. Après 5 échecs, votre compte sera temporairement bloqué.

Si vous n'avez pas demandé ce code, veuillez ignorer cet email.

Sécurité : Ne partagez jamais ce code avec personne.

Cordialement,
Système SGIC - Gendarmerie Nationale""",
                    from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'sgic@systeme.gov'),
                    recipient_list=[user.email],
                    fail_silently=False,
                )
                logger.info(f"OTP envoyé par email à {user.email} pour {user.username}")
            
            # Enregistrer dans le journal d'audit
            try:
                from audit.signals import enregistrer_action_audit
                enregistrer_action_audit(
                    user=user,
                    action='creation',
                    ressource='Code OTP',
                    ip_address=ip_address,
                    details={'method': 'email', 'otp_id': otp_verification.id, 'otp_code': otp_code if not email_host else 'envoyé'}
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            return secret_key, otp_code
            
        except Exception as email_error:
            logger.error(f"Erreur lors de l'envoi de l'email OTP: {email_error}", exc_info=True)
            # En mode développement, ne pas supprimer l'enregistrement pour permettre la vérification
            # En production, supprimer l'enregistrement si l'email échoue
            if getattr(settings, 'DEBUG', False):
                logger.warning(f"Mode DEBUG - Code OTP conservé malgré l'erreur email: {otp_code}")
                return secret_key, otp_code
            else:
                # Supprimer l'enregistrement OTP si l'email n'a pas pu être envoyé (production)
                otp_verification.delete()
                return None, None
            
    except Exception as e:
        logger.error(f"Erreur lors de la génération de l'OTP: {e}")
        return None, None


def verify_otp(user, otp_code, secret_key=None, ip_address=None):
    """
    Vérifie un code OTP pour un utilisateur.
    
    Args:
        user: Instance de l'utilisateur
        otp_code: Code OTP à vérifier
        secret_key: Clé secrète (optionnel, sera récupérée depuis la base)
        ip_address: Adresse IP de la requête (optionnel)
    
    Returns:
        tuple: (success: bool, message: str, otp_verification: OTPVerification or None)
    """
    try:
        # Nettoyer le code OTP
        otp_code = str(otp_code).strip().replace(' ', '')
        
        # Vérifier que le code a 6 chiffres
        if len(otp_code) != 6 or not otp_code.isdigit():
            return False, "Le code OTP doit contenir exactement 6 chiffres.", None
        
        # Si secret_key n'est pas fourni, récupérer le dernier OTP non vérifié de l'utilisateur
        if secret_key is None:
            otp_verification = OTPVerification.objects.filter(
                user=user,
                is_verified=False
            ).order_by('-created_at').first()
            
            if not otp_verification:
                return False, "Aucun code OTP en attente de vérification. Veuillez en demander un nouveau.", None
            
            if not otp_verification.is_valid():
                if otp_verification.is_expired():
                    return False, "Le code OTP a expiré (valide 30 secondes). Veuillez en demander un nouveau.", None
                if otp_verification.is_blocked():
                    blocked_until = otp_verification.blocked_until.strftime('%H:%M:%S')
                    return False, f"Compte temporairement bloqué jusqu'à {blocked_until} après 5 tentatives échouées.", None
                if otp_verification.attempts >= otp_verification.max_attempts:
                    return False, "Nombre maximum de tentatives atteint (5). Votre compte est temporairement bloqué.", None
                return False, "Le code OTP n'est plus valide.", None
            
            secret_key = otp_verification.secret_key
        else:
            # Récupérer l'enregistrement OTP correspondant
            otp_verification = OTPVerification.objects.filter(
                user=user,
                secret_key=secret_key,
                is_verified=False
            ).order_by('-created_at').first()
            
            if not otp_verification:
                return False, "Code OTP invalide ou déjà utilisé. Veuillez en demander un nouveau.", None
            
            if not otp_verification.is_valid():
                if otp_verification.is_expired():
                    return False, "Le code OTP a expiré (valide 30 secondes). Veuillez en demander un nouveau.", None
                if otp_verification.is_blocked():
                    blocked_until = otp_verification.blocked_until.strftime('%H:%M:%S')
                    return False, f"Compte temporairement bloqué jusqu'à {blocked_until} après 5 tentatives échouées.", None
                if otp_verification.attempts >= otp_verification.max_attempts:
                    return False, "Nombre maximum de tentatives atteint (5). Votre compte est temporairement bloqué.", None
                return False, "Le code OTP n'est plus valide.", None
        
        # Vérifier le code OTP
        # IMPORTANT : Comparer avec le code stocké dans la base, pas avec le code TOTP actuel
        # car le code TOTP change toutes les 30 secondes, mais nous avons stocké le code exact
        # généré au moment de la création
        stored_code = otp_verification.otp_code
        
        # Logger pour le débogage
        logger.debug(f"Vérification OTP pour {user.username}: code_saisi={otp_code}, code_stocke={stored_code}, expires_at={otp_verification.expires_at}")
        
        # Vérifier d'abord si le code saisi correspond exactement au code stocké
        if stored_code and str(otp_code) == str(stored_code):
            is_valid = True
            logger.info(f"Code OTP correspond au code stocké pour {user.username}")
        else:
            # Si le code stocké n'existe pas ou ne correspond pas, utiliser la vérification TOTP
            # (pour compatibilité avec les anciens codes ou si le code stocké n'a pas été sauvegardé)
            totp = pyotp.TOTP(secret_key, interval=OTP_INTERVAL)
            current_totp_code = totp.now()
            is_valid = totp.verify(otp_code, valid_window=1)  # valid_window=1 permet une tolérance de 1 période
            
            logger.debug(f"Vérification TOTP pour {user.username}: code_saisi={otp_code}, code_totp_actuel={current_totp_code}, is_valid={is_valid}")
            
            # Si la vérification TOTP échoue, mais qu'on a un code stocké, c'est probablement que le code a changé
            if not is_valid and stored_code:
                logger.warning(f"Code OTP ne correspond ni au code stocké ni au code TOTP actuel pour {user.username}")
        
        if is_valid:
            # Marquer comme vérifié
            otp_verification.mark_as_verified(ip_address=ip_address)
            
            # Enregistrer dans le journal d'audit
            try:
                from audit.signals import enregistrer_action_audit
                enregistrer_action_audit(
                    user=user,
                    action='validation',
                    ressource='Code OTP',
                    ip_address=ip_address,
                    details={'method': otp_verification.method, 'otp_id': otp_verification.id, 'success': True}
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            logger.info(f"OTP vérifié avec succès pour {user.username}")
            return True, "Code OTP vérifié avec succès.", otp_verification
        else:
            # Incrémenter le nombre de tentatives
            otp_verification.increment_attempts()
            
            # Enregistrer la tentative échouée dans l'audit
            try:
                from audit.signals import enregistrer_action_audit
                enregistrer_action_audit(
                    user=user,
                    action='validation',
                    ressource='Code OTP',
                    ip_address=ip_address,
                    details={'method': otp_verification.method, 'otp_id': otp_verification.id, 'success': False, 'attempts': otp_verification.attempts},
                    reussi=False,
                    message_erreur=f"Code OTP incorrect (tentative {otp_verification.attempts}/{otp_verification.max_attempts})"
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            remaining_attempts = otp_verification.max_attempts - otp_verification.attempts
            if remaining_attempts > 0:
                return False, f"Code OTP incorrect. Il vous reste {remaining_attempts} tentative(s) sur {otp_verification.max_attempts}.", otp_verification
            else:
                blocked_until = otp_verification.blocked_until.strftime('%H:%M:%S') if otp_verification.blocked_until else 'plus tard'
                return False, f"Code OTP incorrect. Nombre maximum de tentatives atteint. Compte bloqué jusqu'à {blocked_until}.", otp_verification
                
    except Exception as e:
        logger.error(f"Erreur lors de la vérification de l'OTP: {e}")
        return False, f"Erreur lors de la vérification: {str(e)}", None


def get_or_create_totp_secret(user):
    """
    Récupère ou crée une clé secrète TOTP pour un utilisateur (Google Authenticator).
    La clé secrète est hachée et encryptée pour la sécurité.
    
    Args:
        user: Instance de l'utilisateur
    
    Returns:
        tuple: (MFASecret, plain_secret) - L'instance et la clé en clair (pour générer le QR)
    """
    try:
        mfa_secret = MFASecret.objects.get(user=user)
        # Décrypter la clé secrète si elle existe
        if mfa_secret.secret_key_encrypted:
            plain_secret = decrypt_secret(mfa_secret.secret_key_encrypted)
        else:
            # Si pas de clé encryptée, générer une nouvelle
            plain_secret = pyotp.random_base32()
            mfa_secret.secret_key = hash_secret(plain_secret)
            mfa_secret.secret_key_encrypted = encrypt_secret(plain_secret)
            mfa_secret.save()
        return mfa_secret, plain_secret
    except MFASecret.DoesNotExist:
        # Créer une nouvelle clé secrète
        plain_secret = pyotp.random_base32()
        hashed_secret = hash_secret(plain_secret)
        encrypted_secret = encrypt_secret(plain_secret)
        
        mfa_secret = MFASecret.objects.create(
            user=user,
            secret_key=hashed_secret,
            secret_key_encrypted=encrypted_secret,
            is_active=False
        )
        return mfa_secret, plain_secret


def get_qr_code_for_user(user):
    """
    Génère un QR Code pour configurer Google Authenticator.
    
    Args:
        user: Instance de l'utilisateur
    
    Returns:
        tuple: (qr_code_base64: str, provisioning_uri: str) ou (None, None) en cas d'erreur
    """
    try:
        # Récupérer ou créer la clé secrète (retourne la clé en clair)
        mfa_secret, plain_secret = get_or_create_totp_secret(user)
        
        # Créer l'URI de provisioning pour Google Authenticator avec la clé en clair
        totp = pyotp.TOTP(plain_secret)
        provisioning_uri = totp.provisioning_uri(
            name=user.email or user.username,
            issuer_name="SGIC - Gendarmerie Nationale"
        )
        
        # Générer le QR Code
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(provisioning_uri)
        qr.make(fit=True)
        
        # Créer l'image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convertir en base64 pour l'API
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        qr_code_base64 = base64.b64encode(buffer.read()).decode('utf-8')
        
        return f"data:image/png;base64,{qr_code_base64}", provisioning_uri
        
    except Exception as e:
        logger.error(f"Erreur lors de la génération du QR Code: {e}")
        return None, None


def verify_totp_code(user, totp_code):
    """
    Vérifie un code TOTP généré par Google Authenticator.
    
    Args:
        user: Instance de l'utilisateur
        totp_code: Code TOTP à vérifier
    
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        mfa_secret, plain_secret = get_or_create_totp_secret(user)
        
        if not mfa_secret.is_active:
            return False, "L'authentification TOTP n'est pas activée pour votre compte."
        
        # Utiliser la clé secrète en clair (décryptée) pour vérifier
        totp = pyotp.TOTP(plain_secret, interval=OTP_INTERVAL)
        is_valid = totp.verify(totp_code, valid_window=1)
        
        if is_valid:
            mfa_secret.last_used = timezone.now()
            mfa_secret.save(update_fields=['last_used'])
            
            # Enregistrer dans l'audit
            try:
                from audit.signals import enregistrer_action_audit
                enregistrer_action_audit(
                    user=user,
                    action='validation',
                    ressource='Code TOTP',
                    details={'method': 'totp', 'success': True}
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            return True, "Code TOTP vérifié avec succès."
        else:
            # Enregistrer la tentative échouée
            try:
                from audit.signals import enregistrer_action_audit
                enregistrer_action_audit(
                    user=user,
                    action='validation',
                    ressource='Code TOTP',
                    details={'method': 'totp', 'success': False},
                    reussi=False,
                    message_erreur="Code TOTP incorrect"
                )
            except Exception as audit_error:
                logger.warning(f"Erreur lors de l'enregistrement dans l'audit: {audit_error}")
            
            return False, "Code TOTP incorrect."
            
    except Exception as e:
        logger.error(f"Erreur lors de la vérification du code TOTP: {e}")
        return False, f"Erreur lors de la vérification: {str(e)}"


def is_mfa_required(user):
    """
    Vérifie si le MFA est requis pour un utilisateur selon son rôle.
    
    Args:
        user: Instance de l'utilisateur
    
    Returns:
        bool: True si le MFA est requis, False sinon
    """
    # Vérifier si l'utilisateur a activé le MFA
    if hasattr(user, 'mfa_enabled') and user.mfa_enabled:
        return True
    
    # Vérifier selon le rôle
    role = getattr(user, 'role', '')
    if not role:
        return False
    
    role_lower = role.lower()
    
    # MFA obligatoire pour les administrateurs et enquêteurs principaux
    mfa_required_roles = [
        'administrateur système',
        'administrateur',
        'admin',
        'enquêteur principal',
        'enqueteur principal',
    ]
    
    return any(required_role in role_lower for required_role in mfa_required_roles)


def cleanup_expired_otps():
    """
    Nettoie les codes OTP expirés (à appeler périodiquement via une tâche cron).
    """
    try:
        expired_otps = OTPVerification.objects.filter(
            expires_at__lt=timezone.now(),
            is_verified=False
        )
        count = expired_otps.count()
        expired_otps.delete()
        logger.info(f"Nettoyage: {count} codes OTP expirés supprimés")
        return count
    except Exception as e:
        logger.error(f"Erreur lors du nettoyage des OTP expirés: {e}")
        return 0

