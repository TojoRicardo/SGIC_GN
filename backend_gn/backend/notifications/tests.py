"""
Tests for notifications app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Notification, EmailLog, SMSLog

User = get_user_model()


class NotificationModelTest(TestCase):
    """Tests pour le modèle Notification"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_notification(self):
        """Test de création d'une notification"""
        notification = Notification.objects.create(
            destinataire=self.user,
            type_notification='INFO',
            titre='Test Notification',
            message='Ceci est un test',
            canal='IN_APP'
        )
        
        self.assertEqual(notification.titre, 'Test Notification')
        self.assertEqual(notification.destinataire, self.user)
        self.assertFalse(notification.lu)

