"""
Tests for investigation app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Enquete, TypeInfraction, Infraction
from datetime import date

User = get_user_model()


class EnqueteModelTest(TestCase):
    """Tests pour le modèle Enquete"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='enqueteur',
            email='enqueteur@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_enquete(self):
        """Test de création d'une enquête"""
        enquete = Enquete.objects.create(
            numero_enquete='ENQ-2024-001',
            titre='Vol avec effraction',
            description='Enquête sur un vol',
            date_ouverture=date.today(),
            status='OUVERTE',
            priorite='HAUTE',
            enqueteur_principal=self.user,
            created_by=self.user
        )
        
        self.assertEqual(enquete.numero_enquete, 'ENQ-2024-001')
        self.assertEqual(enquete.status, 'OUVERTE')


class TypeInfractionModelTest(TestCase):
    """Tests pour le modèle TypeInfraction"""
    
    def test_create_type_infraction(self):
        """Test de création d'un type d'infraction"""
        type_infraction = TypeInfraction.objects.create(
            nom='Vol simple',
            code='VOL001',
            categorie='Vol',
            gravite=3
        )
        
        self.assertEqual(str(type_infraction), 'Vol simple (VOL001)')

