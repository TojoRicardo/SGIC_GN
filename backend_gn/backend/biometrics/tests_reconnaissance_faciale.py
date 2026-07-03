"""
Tests unitaires pour le système de reconnaissance faciale
"""
import os
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from criminal.models import Criminal
from .models import PhotoCriminelle, ReconnaissanceFaciale, CorrespondanceFaciale
from .services import biometric_service
from .ai_face_recognition import FaceRecognitionAI

User = get_user_model()


class FaceRecognitionAITests(TestCase):
    """Tests pour le module IA de reconnaissance faciale"""
    
    def setUp(self):
        self.face_ai = FaceRecognitionAI()
    
    def test_initialization(self):
        """Test l'initialisation du module IA"""
        self.assertIsNotNone(self.face_ai)
        # Note: available peut être False si DeepFace n'est pas installé
    
    def test_compare_faces_with_invalid_encodings(self):
        """Test la comparaison avec des encodages invalides"""
        match, distance = self.face_ai.compare_faces(None, None)
        self.assertFalse(match)
        self.assertEqual(distance, float('inf'))


class BiometricServiceTests(TestCase):
    """Tests pour les services biométriques"""
    
    def setUp(self):
        # Créer un utilisateur de test
        self.user = User.objects.create_user(
            username='test_agent',
            email='agent@test.com',
            password='testpass123'
        )
        
        # Créer un criminel de test
        self.criminel = Criminal.objects.create(
            nom='TEST',
            prenom='Criminel',
            date_naissance='1990-01-01'
        )
    
    def test_service_initialization(self):
        """Test l'initialisation du service"""
        self.assertIsNotNone(biometric_service)
        self.assertIsNotNone(biometric_service.face_ai)
    
    def test_encode_face_photo_without_image(self):
        """Test l'encodage d'une photo sans image"""
        photo = PhotoCriminelle.objects.create(
            criminel=self.criminel,
            type_photo='FACE'
        )
        
        result = biometric_service.encode_face_photo(photo)
        self.assertIsNone(result)


class PhotoCriminelleModelTests(TestCase):
    """Tests pour le modèle PhotoCriminelle"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_agent',
            password='testpass123'
        )
        
        self.criminel = Criminal.objects.create(
            nom='DUPONT',
            prenom='Jean',
            date_naissance='1985-05-15'
        )
    
    def test_create_photo_criminelle(self):
        """Test la création d'une photo criminelle"""
        photo = PhotoCriminelle.objects.create(
            criminel=self.criminel,
            type_photo='FACE',
            prise_par=self.user
        )
        
        self.assertEqual(photo.criminel, self.criminel)
        self.assertEqual(photo.type_photo, 'FACE')
        self.assertEqual(photo.prise_par, self.user)
    
    def test_photo_str_representation(self):
        """Test la représentation string d'une photo"""
        photo = PhotoCriminelle.objects.create(
            criminel=self.criminel,
            type_photo='FACE'
        )
        
        expected = f"{self.criminel} - Face"
        self.assertEqual(str(photo), expected)


class ReconnaissanceFacialeModelTests(TestCase):
    """Tests pour le modèle ReconnaissanceFaciale"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_agent',
            password='testpass123'
        )
    
    def test_create_reconnaissance(self):
        """Test la création d'une reconnaissance faciale"""
        reconnaissance = ReconnaissanceFaciale.objects.create(
            recherche_par=self.user,
            notes='Test de reconnaissance'
        )
        
        self.assertEqual(reconnaissance.recherche_par, self.user)
        self.assertEqual(reconnaissance.notes, 'Test de reconnaissance')
        self.assertIsNotNone(reconnaissance.date_recherche)


class CorrespondanceFacialeModelTests(TestCase):
    """Tests pour le modèle CorrespondanceFaciale"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_agent',
            password='testpass123'
        )
        
        self.criminel = Criminal.objects.create(
            nom='MARTIN',
            prenom='Pierre',
            date_naissance='1980-03-20'
        )
        
        self.photo = PhotoCriminelle.objects.create(
            criminel=self.criminel,
            type_photo='FACE'
        )
        
        self.reconnaissance = ReconnaissanceFaciale.objects.create(
            recherche_par=self.user
        )
    
    def test_create_correspondance(self):
        """Test la création d'une correspondance faciale"""
        correspondance = CorrespondanceFaciale.objects.create(
            reconnaissance=self.reconnaissance,
            criminel=self.criminel,
            photo_correspondante=self.photo,
            score_confiance=0.85,
            distance_euclidienne=0.25
        )
        
        self.assertEqual(correspondance.reconnaissance, self.reconnaissance)
        self.assertEqual(correspondance.criminel, self.criminel)
        self.assertEqual(correspondance.score_confiance, 0.85)
        self.assertFalse(correspondance.validee)
    
    def test_correspondance_str_representation(self):
        """Test la représentation string d'une correspondance"""
        correspondance = CorrespondanceFaciale.objects.create(
            reconnaissance=self.reconnaissance,
            criminel=self.criminel,
            photo_correspondante=self.photo,
            score_confiance=0.92,
            distance_euclidienne=0.15
        )
        
        expected = f"{self.criminel} - Score: 0.92"
        self.assertEqual(str(correspondance), expected)


class BiometricAPITests(TestCase):
    """Tests pour les API REST de biométrie"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_api',
            password='testpass123'
        )
        self.client.force_login(self.user)
        
        self.criminel = Criminal.objects.create(
            nom='BERNARD',
            prenom='Sophie',
            date_naissance='1992-08-10'
        )
    
    def test_photo_list_endpoint(self):
        """Test l'endpoint de liste des photos"""
        response = self.client.get('/api/biometrics/photos/')
        self.assertEqual(response.status_code, 200)
    
    def test_reconnaissance_list_endpoint(self):
        """Test l'endpoint de liste des reconnaissances"""
        response = self.client.get('/api/biometrics/reconnaissances/')
        self.assertEqual(response.status_code, 200)
    
    def test_correspondance_list_endpoint(self):
        """Test l'endpoint de liste des correspondances"""
        response = self.client.get('/api/biometrics/correspondances/')
        self.assertEqual(response.status_code, 200)


# Tests d'intégration (nécessitent DeepFace installé)
class IntegrationTests(TestCase):
    """Tests d'intégration complets (optionnels)"""
    
    def setUp(self):
        self.face_ai = FaceRecognitionAI()
        
        # Skip tests si DeepFace n'est pas disponible
        if not self.face_ai.available:
            self.skipTest("DeepFace n'est pas installé")
    
    # Ces tests nécessiteraient des vraies images de test
    # À implémenter avec des fixtures d'images

