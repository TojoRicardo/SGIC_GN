"""
Tests for authentication app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Gendarmerie, Grade, Role

User = get_user_model()


class UserModelTest(TestCase):
    """Tests pour le modèle User"""
    
    def setUp(self):
        self.grade = Grade.objects.create(
            nom="Adjudant",
            code="ADJ",
            niveau=5
        )
        self.role = Role.objects.create(
            nom="INVESTIGATOR",
            description="Enquêteur"
        )
        self.gendarmerie = Gendarmerie.objects.create(
            nom="Gendarmerie de Test",
            code="GT001",
            wilaya="Alger"
        )
    
    def test_create_user(self):
        """Test de création d'un utilisateur"""
        user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001',
            grade=self.grade,
            role=self.role,
            gendarmerie=self.gendarmerie
        )
        
        self.assertEqual(user.username, 'test_user')
        self.assertEqual(user.matricule, 'MAT001')
        self.assertTrue(user.check_password('testpass123'))


class GendarmerieModelTest(TestCase):
    """Tests pour le modèle Gendarmerie"""
    
    def test_create_gendarmerie(self):
        """Test de création d'une gendarmerie"""
        gendarmerie = Gendarmerie.objects.create(
            nom="Gendarmerie Centrale",
            code="GC001",
            wilaya="Alger",
            commune="Bab El Oued"
        )
        
        self.assertEqual(str(gendarmerie), "Gendarmerie Centrale - Alger")

