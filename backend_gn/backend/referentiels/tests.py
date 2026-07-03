"""
Tests for referentiels app
"""
from django.test import TestCase
from .models import RefStatutFiche, RefTypeInfraction


class RefStatutFicheModelTest(TestCase):
    def test_create_statut_fiche(self):
        statut = RefStatutFiche.objects.create(
            nom='Actif',
            description='Fiche active',
            ordre=1
        )
        self.assertEqual(str(statut), 'Actif')


class RefTypeInfractionModelTest(TestCase):
    def test_create_type_infraction(self):
        type_inf = RefTypeInfraction.objects.create(
            nom='Vol',
            description='Vol simple',
            ordre=1
        )
        self.assertEqual(str(type_inf), 'Vol')

