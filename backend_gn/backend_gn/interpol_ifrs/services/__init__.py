"""
Services INTERPOL IFRS
Modules de traitement biométrique conforme aux standards internationaux
"""

from .face_processor import FaceProcessorService
from .quality_validator import QualityValidatorService
from .search_engine import SearchEngineService

__all__ = [
    'FaceProcessorService',
    'QualityValidatorService',
    'SearchEngineService',
]

