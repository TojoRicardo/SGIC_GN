"""
Tests for reports app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Rapport, Statistique
from datetime import date

User = get_user_model()


class RapportModelTest(TestCase):
    """Tests pour le modèle Rapport"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_rapport(self):
        """Test de création d'un rapport"""
        rapport = Rapport.objects.create(
            titre='Rapport Test',
            type_rapport='STATISTIQUES',
            format_sortie='PDF',
            genere_par=self.user
        )
        
        self.assertEqual(rapport.titre, 'Rapport Test')
        self.assertEqual(rapport.type_rapport, 'STATISTIQUES')


class StatistiqueModelTest(TestCase):
    """Tests pour le modèle Statistique"""
    
    def test_create_statistique(self):
        """Test de création d'une statistique"""
        stat = Statistique.objects.create(
            categorie='CRIMINELS',
            nom_metrique='Total criminels',
            valeur=100,
            periode='MOIS',
            date_periode=date.today()
        )
        
        self.assertEqual(stat.valeur, 100)
        self.assertEqual(stat.periode, 'MOIS')

