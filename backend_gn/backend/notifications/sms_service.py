"""
SMS service for sending SMS notifications
"""


class SMSService:
    """Service spécialisé pour l'envoi de SMS"""
    
    @staticmethod
    def envoyer_alerte_criminel_recherche(telephone, criminel):
        """Envoie une alerte SMS pour un criminel recherché"""
        message = f"ALERTE: Le criminel {criminel.nom} {criminel.prenom} est recherché. "
        message += f"Niveau de dangerosité: {criminel.niveau_dangerosité}/10"
        
        # TODO: Implémenter l'envoi SMS réel
        # Exemple avec Twilio:
        """
        from twilio.rest import Client
        
        account_sid = settings.TWILIO_ACCOUNT_SID
        auth_token = settings.TWILIO_AUTH_TOKEN
        from_number = settings.TWILIO_PHONE_NUMBER
        
        client = Client(account_sid, auth_token)
        
        message = client.messages.create(
            body=message,
            from_=from_number,
            to=telephone
        )
        
        return message.sid
        """
        pass
    
    @staticmethod
    def envoyer_code_verification(telephone, code):
        """Envoie un code de vérification par SMS"""
        message = f"Votre code de vérification SGIC: {code}"
        
        # TODO: Implémenter l'envoi SMS réel
        pass

