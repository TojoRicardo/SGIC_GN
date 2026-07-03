"""
Business logic services for notifications app
"""
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from .models import Notification, EmailLog, SMSLog


class NotificationService:
    """Service pour gérer l'envoi de notifications"""
    
    @staticmethod
    def envoyer_notification(destinataire, titre, message, type_notification='INFO', canal='IN_APP', lien=''):
        """
        Envoie une notification à un utilisateur
        """
        notification = Notification.objects.create(
            destinataire=destinataire,
            titre=titre,
            message=message,
            type_notification=type_notification,
            canal=canal,
            lien=lien
        )
        
        # Envoyer selon le canal
        if canal == 'EMAIL':
            NotificationService.envoyer_email(destinataire.email, titre, message)
        elif canal == 'SMS':
            if destinataire.telephone:
                NotificationService.envoyer_sms(destinataire.telephone, message)
        
        notification.envoye = True
        notification.date_envoi = timezone.now()
        notification.save()
        
        return notification
    
    @staticmethod
    def envoyer_email(email, sujet, message):
        """
        Envoie un email
        """
        email_log = EmailLog.objects.create(
            destinataire_email=email,
            sujet=sujet,
            corps=message
        )
        
        try:
            send_mail(
                subject=sujet,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            
            email_log.status = 'SENT'
            email_log.date_envoi = timezone.now()
            email_log.save()
            
            return True
        
        except Exception as e:
            email_log.status = 'FAILED'
            email_log.erreur = str(e)
            email_log.tentatives += 1
            email_log.save()
            
            return False
    
    @staticmethod
    def envoyer_sms(telephone, message):
        """
        Envoie un SMS
        
        TODO: Intégrer avec un fournisseur SMS (Twilio, etc.)
        """
        sms_log = SMSLog.objects.create(
            destinataire_telephone=telephone,
            message=message
        )
        
        try:
            # TODO: Implémenter l'envoi SMS réel
            # Exemple avec Twilio:
            # from twilio.rest import Client
            # client = Client(account_sid, auth_token)
            # client.messages.create(to=telephone, from_=from_number, body=message)
            
            sms_log.status = 'SENT'
            sms_log.date_envoi = timezone.now()
            sms_log.save()
            
            return True
        
        except Exception as e:
            sms_log.status = 'FAILED'
            sms_log.erreur = str(e)
            sms_log.tentatives += 1
            sms_log.save()
            
            return False

