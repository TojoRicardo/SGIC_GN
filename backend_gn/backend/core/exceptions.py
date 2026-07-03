"""
Custom exceptions for the SGIC system
"""
from rest_framework.exceptions import APIException
from rest_framework import status


class SGICException(APIException):
    """Exception de base pour SGIC"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Une erreur est survenue'
    default_code = 'sgic_error'


class InsufficientPermissionException(SGICException):
    """Exception levée quand l'utilisateur n'a pas les permissions nécessaires"""
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'Vous n\'avez pas les permissions nécessaires pour cette action'
    default_code = 'insufficient_permission'


class ResourceNotFoundException(SGICException):
    """Exception levée quand une ressource n'est pas trouvée"""
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'Ressource non trouvée'
    default_code = 'resource_not_found'


class ValidationException(SGICException):
    """Exception levée pour les erreurs de validation"""
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    default_detail = 'Erreur de validation des données'
    default_code = 'validation_error'


class BiometricException(SGICException):
    """Exception levée pour les erreurs biométriques"""
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = 'Erreur lors du traitement biométrique'
    default_code = 'biometric_error'


class AIProcessingException(SGICException):
    """Exception levée pour les erreurs de traitement IA"""
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = 'Erreur lors du traitement IA'
    default_code = 'ai_processing_error'

