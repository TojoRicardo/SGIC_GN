"""
Tests for audit app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import AuditTrail, HistoriqueModification

User = get_user_model()


class AuditTrailModelTest(TestCase):
    """Tests pour le modèle AuditTrail"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_audit_trail(self):
        """Test de création d'une trace d'audit"""
        trail = AuditTrail.objects.create(
            user=self.user,
            action='CREATE',
            description='Création d\'un criminel',
            ip_address='192.168.1.1'
        )
        
        self.assertEqual(trail.action, 'CREATE')
        self.assertEqual(trail.user, self.user)

