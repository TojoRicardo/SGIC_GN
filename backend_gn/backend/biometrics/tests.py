"""
Tests for biometrics app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Empreinte, PhotoCriminelle
from criminal.models import Criminal

User = get_user_model()


class EmpreinteModelTest(TestCase):
    """Tests pour le modèle Empreinte"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
        
        self.criminal = Criminal.objects.create(
            nom='Test',
            prenom='Criminal',
            sexe='M',
            created_by=self.user
        )
    
    def test_create_empreinte(self):
        """Test de création d'une empreinte"""
        empreinte = Empreinte.objects.create(
            criminel=self.criminal,
            type_doigt='INDEX_DROIT',
            donnees_encodees='encoded_data_here',
            hash_empreinte='hash123',
            qualite=85,
            capture_par=self.user
        )
        
        self.assertEqual(empreinte.type_doigt, 'INDEX_DROIT')
        self.assertEqual(empreinte.qualite, 85)


class PhotoCriminelleModelTest(TestCase):
    """Tests pour le modèle PhotoCriminelle"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
        
        self.criminal = Criminal.objects.create(
            nom='Test',
            prenom='Criminal',
            sexe='M',
            created_by=self.user
        )
    
    def test_create_photo(self):
        """Test de création d'une photo criminelle"""
        photo = PhotoCriminelle.objects.create(
            criminel=self.criminal,
            type_photo='FACE',
            prise_par=self.user
        )
        
        self.assertEqual(photo.type_photo, 'FACE')
        self.assertEqual(photo.criminel, self.criminal)

