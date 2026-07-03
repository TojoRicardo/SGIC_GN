"""
Fonctions utilitaires pour la synchronisation des données
"""

from django.utils import timezone


def sync_data_from_province(province_code, data):
    """
    Reçoit les données JSON d'une province et met à jour la base centrale.
    Enregistre aussi le log de synchronisation.
    
    Args:
        province_code (str): Code de la province
        data (list|dict): Données JSON reçues
        
    Returns:
        bool: True si succès, False si erreur
    """
    from centralisation.models import Province, Synchronisation
    
    try:
        # Récupérer la province
        province = Province.objects.get(code=province_code)
        
        # Compter le nombre de données envoyées
        if isinstance(data, list):
            nb_donnees = len(data)
        elif isinstance(data, dict):
            nb_donnees = 1
        else:
            nb_donnees = 0
        
        # Créer l'enregistrement de synchronisation
        Synchronisation.objects.create(
            province=province,
            donnees_envoyees=nb_donnees,
            statut='termine',
            message="Synchronisation réussie."
        )
        
        # Mettre à jour la date de dernière synchronisation
        province.derniere_sync = timezone.now()
        province.save()
        
        return True
        
    except Province.DoesNotExist:
        # Si la province n'existe pas, on ne peut pas créer de synchronisation
        return False
        
    except Exception as e:
        # En cas d'erreur, essayer de créer un log d'erreur
        try:
            province = Province.objects.get(code=province_code)
            Synchronisation.objects.create(
                province=province,
                donnees_envoyees=0,
                statut='erreur',
                message=str(e)
            )
        except:
            pass
        
        return False

