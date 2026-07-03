"""
Mixins for views and models
"""
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class TimestampMixin(models.Model):
    """
    Mixin pour ajouter les timestamps de création et modification
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de modification")
    
    class Meta:
        abstract = True


class UserTrackingMixin(models.Model):
    """
    Mixin pour suivre quel utilisateur a créé/modifié un objet
    """
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(app_label)s_%(class)s_created',
        verbose_name="Créé par"
    )
    modified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(app_label)s_%(class)s_modified',
        verbose_name="Modifié par"
    )
    
    class Meta:
        abstract = True


class SoftDeleteMixin(models.Model):
    """
    Mixin pour implémenter le soft delete
    """
    is_deleted = models.BooleanField(default=False, verbose_name="Supprimé")
    deleted_at = models.DateTimeField(null=True, blank=True, verbose_name="Date de suppression")
    deleted_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(app_label)s_%(class)s_deleted',
        verbose_name="Supprimé par"
    )
    
    class Meta:
        abstract = True
    
    def soft_delete(self, user=None):
        """Marque l'objet comme supprimé"""
        from django.utils import timezone
        self.is_deleted = True
        self.deleted_at = timezone.now()
        if user:
            self.deleted_by = user
        self.save()
    
    def restore(self):
        """Restaure l'objet"""
        self.is_deleted = False
        self.deleted_at = None
        self.deleted_by = None
        self.save()


class AuditMixin:
    """
    Mixin pour les vues qui doivent créer des traces d'audit
    """
    
    def create_audit_trail(self, request, action, description, obj=None):
        """
        Crée une trace d'audit
        """
        from audit.models import AuditTrail
        from core.utils import get_client_ip
        from django.contrib.contenttypes.models import ContentType
        
        audit_data = {
            'user': request.user,
            'action': action,
            'description': description,
            'ip_address': get_client_ip(request),
            'user_agent': request.META.get('HTTP_USER_AGENT', ''),
        }
        
        if obj:
            audit_data['content_type'] = ContentType.objects.get_for_model(obj)
            audit_data['object_id'] = obj.pk
        
        AuditTrail.objects.create(**audit_data)

