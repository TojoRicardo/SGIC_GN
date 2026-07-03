"""
Tests for ai_integration app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import PredictionIA, ResultatAnalyse

User = get_user_model()


class PredictionIAModelTest(TestCase):
    """Tests pour le modèle PredictionIA"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_prediction(self):
        """Test de création d'une prédiction IA"""
        prediction = PredictionIA.objects.create(
            type_prediction='RECIDIVE',
            titre='Risque de récidive élevé',
            description='Analyse du risque de récidive',
            donnees_entree={'age': 25, 'antecedents': 3},
            resultat={'risque': 'élevé', 'score': 0.85},
            score_confiance=0.85,
            modele_ia='Random Forest',
            version_modele='v1.0',
            created_by=self.user
        )
        
        self.assertEqual(prediction.type_prediction, 'RECIDIVE')
        self.assertEqual(prediction.score_confiance, 0.85)

