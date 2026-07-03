"""
Service de synchronisation des données
Gère la réception et le traitement des paquets JSON depuis les provinces
"""

import json
from django.utils import timezone
from datetime import datetime
from ..models import Province, DataSync, AuditLog
from .audit_service import AuditService


class SyncService:
    """
    Service pour gérer la synchronisation des données depuis les provinces
    """
    
    @staticmethod
    def recevoir_donnees(province_id, type_donnee, contenu_json, date_envoi=None, utilisateur=None, request=None):
        """
        Reçoit un paquet de données JSON depuis une province et l'enregistre
        
        Args:
            province_id: ID de la province source
            type_donnee: Type de données (criminel, enquete, rapport, etc.)
            contenu_json: Données JSON à synchroniser
            date_envoi: Date d'envoi depuis la province (optionnel)
            utilisateur: Utilisateur effectuant la synchronisation (optionnel)
            request: Requête HTTP pour extraire IP et User-Agent (optionnel)
        
        Returns:
            DataSync: Instance DataSync créée
        """
        try:
            # Récupérer la province
            try:
                province = Province.objects.get(id=province_id, est_actif=True)
            except Province.DoesNotExist:
                raise ValueError(f"Province avec ID {province_id} non trouvée ou inactive")
            
            # Parser le contenu JSON si c'est une chaîne
            if isinstance(contenu_json, str):
                try:
                    contenu = json.loads(contenu_json)
                except json.JSONDecodeError:
                    raise ValueError("Le contenu JSON est invalide")
            else:
                contenu = contenu_json
            
            # Calculer le nombre d'éléments
            nombre_elements = SyncService._compter_elements(contenu)
            
            # Parser la date d'envoi si fournie
            date_envoi_parsed = None
            if date_envoi:
                if isinstance(date_envoi, str):
                    try:
                        if date_envoi.endswith('Z'):
                            date_envoi = date_envoi.replace('Z', '+00:00')
                        date_envoi_parsed = datetime.fromisoformat(date_envoi)
                    except ValueError:
                        pass
                else:
                    date_envoi_parsed = date_envoi
            
            # Créer l'enregistrement DataSync
            data_sync = DataSync.objects.create(
                type_donnee=type_donnee,
                province=province,
                statut_sync='recu',
                date_envoi=timezone.make_aware(date_envoi_parsed) if date_envoi_parsed and timezone.is_naive(date_envoi_parsed) else date_envoi_parsed,
                contenu=contenu,
                nombre_elements=nombre_elements,
            )
            
            # Enregistrer dans l'audit
            ip_address = None
            user_agent = None
            if request:
                ip_address = SyncService._get_client_ip(request)
                user_agent = request.META.get('HTTP_USER_AGENT', '')
            
            AuditService.enregistrer_action(
                action='sync_reception',
                utilisateur=utilisateur,
                description=f"Réception de {nombre_elements} {type_donnee}(s) depuis {province.nom}",
                province=province,
                data_sync=data_sync,
                details={'type_donnee': type_donnee, 'nombre_elements': nombre_elements},
                ip_address=ip_address,
                user_agent=user_agent
            )
            
            return data_sync
        
        except Exception as e:
            # Enregistrer l'erreur dans l'audit
            try:
                province = Province.objects.get(id=province_id)
                AuditService.enregistrer_action(
                    action='sync_erreur',
                    utilisateur=utilisateur,
                    description=f"Erreur lors de la réception de données: {str(e)}",
                    province=province,
                    details={'type_donnee': type_donnee, 'erreur': str(e)},
                    ip_address=ip_address if request else None,
                    user_agent=request.META.get('HTTP_USER_AGENT', '') if request else None
                )
            except:
                pass
            
            raise
    
    @staticmethod
    def traiter_synchronisation(data_sync_id, utilisateur=None):
        """
        Traite une synchronisation reçue
        
        Args:
            data_sync_id: ID de la synchronisation à traiter
            utilisateur: Utilisateur effectuant le traitement
        
        Returns:
            DataSync: Instance DataSync traitée
        """
        try:
            data_sync = DataSync.objects.get(id=data_sync_id)
            
            # Ici, vous pouvez ajouter la logique de traitement spécifique
            # Par exemple, sauvegarder les données dans les modèles appropriés
            
            # Marquer comme traité
            data_sync.marquer_traite(utilisateur)
            
            # Enregistrer dans l'audit
            AuditService.enregistrer_action(
                action='sync_traitement',
                utilisateur=utilisateur,
                description=f"Traitement de {data_sync.nombre_elements} {data_sync.type_donnee}(s) de {data_sync.province.nom}",
                province=data_sync.province,
                data_sync=data_sync,
                details={'type_donnee': data_sync.type_donnee, 'nombre_elements': data_sync.nombre_elements}
            )
            
            return data_sync
        
        except DataSync.DoesNotExist:
            raise ValueError(f"Synchronisation avec ID {data_sync_id} non trouvée")
    
    @staticmethod
    def rejeter_synchronisation(data_sync_id, raison, utilisateur=None):
        """
        Rejette une synchronisation
        
        Args:
            data_sync_id: ID de la synchronisation à rejeter
            raison: Raison du rejet
            utilisateur: Utilisateur effectuant le rejet
        
        Returns:
            DataSync: Instance DataSync rejetée
        """
        try:
            data_sync = DataSync.objects.get(id=data_sync_id)
            data_sync.statut_sync = 'rejete'
            data_sync.message_erreur = raison
            data_sync.date_traitement = timezone.now()
            data_sync.traite_par = utilisateur
            data_sync.save()
            
            # Enregistrer dans l'audit
            AuditService.enregistrer_action(
                action='sync_rejet',
                utilisateur=utilisateur,
                description=f"Rejet de synchronisation de {data_sync.province.nom}: {raison}",
                province=data_sync.province,
                data_sync=data_sync,
                details={'raison': raison}
            )
            
            return data_sync
        
        except DataSync.DoesNotExist:
            raise ValueError(f"Synchronisation avec ID {data_sync_id} non trouvée")
    
    @staticmethod
    def _compter_elements(contenu):
        """Compte le nombre d'éléments dans le contenu JSON"""
        if isinstance(contenu, list):
            return len(contenu)
        elif isinstance(contenu, dict):
            # Si c'est un dictionnaire avec une clé 'data' ou 'items', compter les éléments
            if 'data' in contenu and isinstance(contenu['data'], list):
                return len(contenu['data'])
            elif 'items' in contenu and isinstance(contenu['items'], list):
                return len(contenu['items'])
            elif 'elements' in contenu and isinstance(contenu['elements'], list):
                return len(contenu['elements'])
            else:
                return 1
        else:
            return 1
    
    @staticmethod
    def _get_client_ip(request):
        """Récupère l'adresse IP du client"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    @staticmethod
    def sync_with_central(province_code, type_donnee, donnees, api_url, token=None):
        """
        Méthode utilitaire pour les sous-systèmes provinciaux
        Permet d'envoyer des données vers le serveur central
        
        Args:
            province_code: Code de la province
            type_donnee: Type de données à synchroniser
            donnees: Données à envoyer (dict ou list)
            api_url: URL de l'API centrale
            token: Token d'authentification (optionnel)
        
        Returns:
            dict: Réponse de l'API centrale
        """
        import requests
        
        headers = {'Content-Type': 'application/json'}
        if token:
            headers['Authorization'] = f'Bearer {token}'
        
        payload = {
            'province_code': province_code,
            'type_donnee': type_donnee,
            'contenu': donnees,
            'date_envoi': timezone.now().isoformat()
        }
        
        try:
            response = requests.post(
                f"{api_url}/api/centralisation/sync/",
                json=payload,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Erreur lors de la synchronisation: {str(e)}")

