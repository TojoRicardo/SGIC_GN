"""
Signals Django pour l'audit automatique
Enregistre automatiquement les actions critiques dans AuditLog
"""

from django.db.models.signals import post_save, post_delete, pre_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import Person, BiometricImage, FaceEncoding, AuditLog

User = get_user_model()


@receiver(post_save, sender=Person)
def log_person_creation_update(sender, instance, created, **kwargs):
    """Log la création ou mise à jour d'un Person"""
    action = 'CREATE_PERSON' if created else 'UPDATE_PERSON'
    
    AuditLog.objects.create(
        action=action,
        user=instance.created_by if created else None,
        target_type='Person',
        target_id=str(instance.uuid),
        target_matricule=instance.matricule,
        result_status='SUCCESS',
        details={
            'matricule': instance.matricule,
            'full_name': instance.full_name,
            'is_flagged': instance.is_flagged,
            'is_active': instance.is_active,
        }
    )


@receiver(pre_delete, sender=Person)
def log_person_deletion(sender, instance, **kwargs):
    """Log la suppression d'un Person"""
    AuditLog.objects.create(
        action='DELETE_PERSON',
        user=None,  # Sera rempli par le middleware
        target_type='Person',
        target_id=str(instance.uuid),
        target_matricule=instance.matricule,
        result_status='SUCCESS',
        details={
            'matricule': instance.matricule,
            'full_name': instance.full_name,
        }
    )


@receiver(post_save, sender=BiometricImage)
def log_image_upload(sender, instance, created, **kwargs):
    """Log l'upload d'une image biométrique"""
    if created:
        AuditLog.objects.create(
            action='UPLOAD_IMAGE',
            user=instance.uploaded_by,
            target_type='BiometricImage',
            target_id=str(instance.id),
            target_matricule=instance.person.matricule,
            result_status='SUCCESS',
            details={
                'person_matricule': instance.person.matricule,
                'view_type': instance.view_type,
                'quality_score': instance.quality_score,
                'iso_compliant': instance.iso_compliant,
                'sha256_hash': instance.sha256_hash,
                'file_size_bytes': instance.file_size_bytes,
            }
        )


@receiver(pre_delete, sender=BiometricImage)
def log_image_deletion(sender, instance, **kwargs):
    """Log la suppression d'une image biométrique"""
    AuditLog.objects.create(
        action='DELETE_IMAGE',
        user=None,  # Sera rempli par le middleware
        target_type='BiometricImage',
        target_id=str(instance.id),
        target_matricule=instance.person.matricule,
        result_status='SUCCESS',
        details={
            'person_matricule': instance.person.matricule,
            'view_type': instance.view_type,
            'sha256_hash': instance.sha256_hash,
        }
    )

