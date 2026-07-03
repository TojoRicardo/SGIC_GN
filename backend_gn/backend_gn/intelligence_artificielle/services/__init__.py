"""
Services d'Intelligence Artificielle pour la Gendarmerie Nationale
Modules : Reconnaissance faciale, Analyse prédictive, Patterns & Corrélations
"""

from .reconnaissance_faciale import ReconnaissanceFacialeService
from .analyse_predictive import AnalysePredictiveService
from .pattern_correlation import PatternCorrelationService

__all__ = [
    'ReconnaissanceFacialeService',
    'AnalysePredictiveService',
    'PatternCorrelationService',
]

