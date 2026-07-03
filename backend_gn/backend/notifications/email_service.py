"""
Email service for sending different types of emails
"""
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings


class EmailService:
    """Service spécialisé pour l'envoi d'emails"""
    
    @staticmethod
    def envoyer_email_enquete_assignee(destinataire, enquete):
        """Envoie un email lorsqu'une enquête est assignée"""
        sujet = f"Nouvelle enquête assignée: {enquete.numero_enquete}"
        
        context = {
            'destinataire': destinataire,
            'enquete': enquete,
        }
        
        # TODO: Créer le template HTML
        # html_content = render_to_string('email/enquete_assignee.html', context)
        html_content = f"<p>Bonjour {destinataire.get_full_name()},</p>"
        html_content += f"<p>Une nouvelle enquête vous a été assignée: {enquete.titre}</p>"
        
        text_content = f"Bonjour {destinataire.get_full_name()},\n\n"
        text_content += f"Une nouvelle enquête vous a été assignée: {enquete.titre}"
        
        email = EmailMultiAlternatives(
            subject=sujet,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[destinataire.email]
        )
        email.attach_alternative(html_content, "text/html")
        email.send()
    
    @staticmethod
    def envoyer_email_correspondance_faciale(destinataire, correspondance):
        """Envoie un email pour une correspondance faciale trouvée"""
        sujet = f"Correspondance faciale trouvée - Score: {correspondance.score_confiance:.2f}"
        
        text_content = f"Une correspondance faciale a été trouvée.\n"
        text_content += f"Criminel: {correspondance.criminel}\n"
        text_content += f"Score de confiance: {correspondance.score_confiance:.2f}"
        
        email = EmailMultiAlternatives(
            subject=sujet,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[destinataire.email]
        )
        email.send()

