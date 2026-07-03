"""
Django signals for biometrics app
Signaux pour l'encodage automatique des photos biométriques
"""
import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import PhotoCriminelle
from .services import biometric_service

logger = logging.getLogger(__name__)


@receiver(post_save, sender=PhotoCriminelle)
def auto_encode_photo(sender, instance, created, **kwargs):
    """
    Encode automatiquement une photo après sa création ou modification
    
    Args:
        sender: La classe du modèle (PhotoCriminelle)
        instance: L'instance de PhotoCriminelle sauvegardée
        created: True si l'objet vient d'être créé
        **kwargs: Arguments supplémentaires
    """
    # Éviter la récursion infinie lors de la sauvegarde
    if kwargs.get('raw', False):
        return
    
    # N'encoder que si l'image existe et qu'il n'y a pas encore d'encodage
    if instance.image and not instance.encodage_facial:
        logger.info(f"Encodage automatique de la photo {instance.id}")
        
        try:
            # Encoder la photo
            encoding = biometric_service.encode_face_photo(instance)
            
            if encoding:
                # Extraire aussi les landmarks
                landmarks = biometric_service.extract_face_landmarks(instance)
                
                # Sauvegarder sans déclencher à nouveau le signal
                PhotoCriminelle.objects.filter(pk=instance.pk).update(
                    encodage_facial=encoding,
                    points_faciaux=landmarks or {}
                )
                
                logger.info(f"Photo {instance.id} encodée avec succès")
            else:
                logger.warning(f"Impossible d'encoder la photo {instance.id} - Aucun visage détecté")
        
        except Exception as e:
            logger.error(f"Erreur lors de l'encodage automatique de la photo {instance.id}: {str(e)}")

