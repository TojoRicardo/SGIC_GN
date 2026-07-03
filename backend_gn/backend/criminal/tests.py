"""
Tests for criminal app
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Criminal, FicheCriminelle, Antecedent

User = get_user_model()


class CriminalModelTest(TestCase):
    """Tests pour le modèle Criminal"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            email='test@example.com',
            password='testpass123',
            matricule='MAT001'
        )
    
    def test_create_criminal(self):
        """Test de création d'un criminel"""
        criminal = Criminal.objects.create(
            nom='Dupont',
            prenom='Jean',
            sexe='M',
            status='RECHERCHE',
            niveau_dangerosité=5,
            created_by=self.user
        )
        
        self.assertEqual(criminal.nom, 'Dupont')
        self.assertEqual(str(criminal), 'Dupont Jean')
    
    def test_create_antecedent(self):
        """Test de création d'un antécédent"""
        criminal = Criminal.objects.create(
            nom='Dupont',
            prenom='Jean',
            sexe='M',
            created_by=self.user
        )
        
        antecedent = Antecedent.objects.create(
            criminel=criminal,
            type_infraction='DELIT',
            description='Vol simple',
            date_infraction='2023-01-15'
        )
        
        self.assertEqual(antecedent.criminel, criminal)
        self.assertEqual(criminal.antecedents.count(), 1)

