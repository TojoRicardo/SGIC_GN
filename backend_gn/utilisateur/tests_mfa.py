"""
Tests unitaires pour le système MFA/OTP
"""

import unittest
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from .mfa_otp import (
    generate_otp_email,
    verify_otp,
    get_qr_code_for_user,
    verify_totp_code,
    is_mfa_required,
    get_or_create_totp_secret,
    hash_secret,
    encrypt_secret,
    decrypt_secret,
    cleanup_expired_otps
)
from .models_otp import OTPVerification, MFASecret

User = get_user_model()


class MFAServiceTests(TestCase):
    """Tests pour le service MFA"""
    
    def setUp(self):
        """Créer un utilisateur de test"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.user.role = 'Enquêteur Principal'
        self.user.save()
    
    def test_generate_otp_email(self):
        """Test la génération d'un code OTP par email"""
        secret_key, otp_code = generate_otp_email(self.user)
        
        self.assertIsNotNone(secret_key)
        self.assertIsNotNone(otp_code)
        self.assertEqual(len(otp_code), 6)  # Code OTP à 6 chiffres
        
        # Vérifier qu'un enregistrement OTP a été créé
        otp_verification = OTPVerification.objects.filter(user=self.user).latest('created_at')
        self.assertIsNotNone(otp_verification)
        self.assertEqual(otp_verification.method, 'email')
        self.assertFalse(otp_verification.is_verified)
    
    def test_verify_otp_success(self):
        """Test la vérification réussie d'un code OTP"""
        # Générer un OTP
        secret_key, otp_code = generate_otp_email(self.user)
        
        # Vérifier le code
        success, message, otp_verification = verify_otp(
            user=self.user,
            otp_code=otp_code,
            secret_key=secret_key
        )
        
        self.assertTrue(success)
        self.assertIn('succès', message.lower())
        self.assertIsNotNone(otp_verification)
        self.assertTrue(otp_verification.is_verified)
    
    def test_verify_otp_failure(self):
        """Test la vérification échouée d'un code OTP"""
        # Générer un OTP
        secret_key, _ = generate_otp_email(self.user)
        
        # Essayer avec un code incorrect
        success, message, otp_verification = verify_otp(
            user=self.user,
            otp_code='000000',
            secret_key=secret_key
        )
        
        self.assertFalse(success)
        self.assertIn('incorrect', message.lower())
        self.assertEqual(otp_verification.attempts, 1)
    
    def test_otp_expiration(self):
        """Test l'expiration d'un code OTP après 30 secondes"""
        # Générer un OTP
        secret_key, otp_code = generate_otp_email(self.user)
        
        # Modifier la date d'expiration pour qu'elle soit passée
        otp_verification = OTPVerification.objects.filter(user=self.user).latest('created_at')
        otp_verification.expires_at = timezone.now() - timedelta(seconds=1)
        otp_verification.save()
        
        # Essayer de vérifier
        success, message, _ = verify_otp(
            user=self.user,
            otp_code=otp_code,
            secret_key=secret_key
        )
        
        self.assertFalse(success)
        self.assertIn('expiré', message.lower())
    
    def test_max_attempts(self):
        """Test le blocage après 5 tentatives échouées"""
        # Générer un OTP
        secret_key, _ = generate_otp_email(self.user)
        
        # Faire 5 tentatives incorrectes
        for i in range(5):
            verify_otp(
                user=self.user,
                otp_code='000000',
                secret_key=secret_key
            )
        
        # Vérifier que l'utilisateur est bloqué
        otp_verification = OTPVerification.objects.filter(user=self.user).latest('created_at')
        self.assertEqual(otp_verification.attempts, 5)
        self.assertTrue(otp_verification.is_blocked())
        self.assertIsNotNone(otp_verification.blocked_until)
    
    def test_get_qr_code(self):
        """Test la génération d'un QR Code pour Google Authenticator"""
        qr_code, provisioning_uri = get_qr_code_for_user(self.user)
        
        self.assertIsNotNone(qr_code)
        self.assertIsNotNone(provisioning_uri)
        self.assertTrue(qr_code.startswith('data:image/png;base64,'))
        self.assertIn('otpauth://totp', provisioning_uri)
    
    def test_verify_totp_code(self):
        """Test la vérification d'un code TOTP"""
        # Créer et activer un secret TOTP
        mfa_secret, plain_secret = get_or_create_totp_secret(self.user)
        mfa_secret.is_active = True
        mfa_secret.save()
        
        # Générer un code TOTP valide
        import pyotp
        totp = pyotp.TOTP(plain_secret, interval=30)
        valid_code = totp.now()
        
        # Vérifier le code
        success, message = verify_totp_code(self.user, valid_code)
        
        self.assertTrue(success)
        self.assertIn('succès', message.lower())
    
    def test_is_mfa_required(self):
        """Test la détection si MFA est requis selon le rôle"""
        # Test avec un administrateur
        admin_user = User.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        admin_user.role = 'Administrateur Système'
        admin_user.save()
        
        self.assertTrue(is_mfa_required(admin_user))
        
        # Test avec un utilisateur normal
        normal_user = User.objects.create_user(
            username='normal',
            email='normal@example.com',
            password='normal123'
        )
        normal_user.role = 'Observateur'
        normal_user.save()
        
        self.assertFalse(is_mfa_required(normal_user))
    
    def test_secret_hashing(self):
        """Test le hachage des secrets"""
        secret = "TEST_SECRET_KEY"
        hashed = hash_secret(secret)
        
        self.assertNotEqual(secret, hashed)
        self.assertEqual(len(hashed), 64)  # SHA256 produit 64 caractères hex
    
    def test_secret_encryption(self):
        """Test le chiffrement et déchiffrement des secrets"""
        secret = "TEST_SECRET_KEY"
        encrypted = encrypt_secret(secret)
        
        self.assertIsNotNone(encrypted)
        self.assertNotEqual(secret, encrypted)
        
        # Déchiffrer
        decrypted = decrypt_secret(encrypted)
        self.assertEqual(secret, decrypted)
    
    def test_cleanup_expired_otps(self):
        """Test le nettoyage des codes OTP expirés"""
        # Créer plusieurs OTP expirés
        for i in range(5):
            OTPVerification.objects.create(
                user=self.user,
                secret_key=f'secret_{i}',
                expires_at=timezone.now() - timedelta(hours=1),
                is_verified=False
            )
        
        # Nettoyer
        count = cleanup_expired_otps()
        
        self.assertEqual(count, 5)
        self.assertEqual(OTPVerification.objects.filter(
            expires_at__lt=timezone.now(),
            is_verified=False
        ).count(), 0)


class MFAViewTests(TestCase):
    """Tests pour les vues MFA"""
    
    def setUp(self):
        """Créer un utilisateur de test"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_mfa_status_view(self):
        """Test la vue de statut MFA"""
        from rest_framework.test import APIClient
        from rest_framework_simplejwt.tokens import RefreshToken
        
        client = APIClient()
        refresh = RefreshToken.for_user(self.user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        response = client.get('/api/utilisateur/mfa-status/')
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('mfa_required', response.data)
        self.assertIn('mfa_enabled', response.data)
    
    def test_enable_mfa_view(self):
        """Test l'activation du MFA"""
        from rest_framework.test import APIClient
        from rest_framework_simplejwt.tokens import RefreshToken
        
        client = APIClient()
        refresh = RefreshToken.for_user(self.user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        response = client.post('/api/utilisateur/enable-mfa/', {
            'method': 'email'
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data['success'])
        
        # Vérifier que le MFA est activé
        self.user.refresh_from_db()
        self.assertTrue(self.user.mfa_enabled)

