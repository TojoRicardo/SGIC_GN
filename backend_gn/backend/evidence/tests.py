"""
Tests for evidence app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone
from .models import Preuve, TypePreuve, RapportScientifique
from investigation.models import Enquete
from datetime import date

User = get_user_model()


class PreuveModelTest(TestCase):
    """Tests pour le modèle Preuve"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
        
        self.enquete = Enquete.objects.create(
            numero_enquete='ENQ-2024-001',
            titre='Test Enquête',
            description='Description test',
            date_ouverture=date.today(),
            enqueteur_principal=self.user,
            created_by=self.user
        )
        
        self.type_preuve = TypePreuve.objects.create(
            nom='Empreinte digitale',
            code='EMP001',
            categorie='Biométrie',
            necessite_analyse=True
        )
    
    def test_create_preuve(self):
        """Test de création d'une preuve"""
        preuve = Preuve.objects.create(
            enquete=self.enquete,
            type_preuve=self.type_preuve,
            numero_preuve='PREV-2024-001',
            description='Empreinte trouvée sur la scène',
            date_collecte=timezone.now(),
            lieu_collecte='Alger',
            collecte_par=self.user,
            chaine_possession='Collectée par Agent MAT001',
            status='COLLECTEE'
        )
        
        self.assertEqual(preuve.numero_preuve, 'PREV-2024-001')
        self.assertEqual(preuve.status, 'COLLECTEE')

