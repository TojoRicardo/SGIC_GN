"""
Fichier de services centralisé pour l'Intelligence Artificielle
Fonctions principales pour analyse prédictive et corrélations

La reconnaissance faciale utilise ArcFace via le module Biometrie.
"""

from .ai_services.analyse_predictive import AnalysePredictiveService
from .ai_services.pattern_correlation import PatternCorrelationService
from .ai_services.analyse_statistique import AnalyseStatistiqueService
from .ai_services.prediction_recherche import PredictionRechercheService
from .ai_services.matching_intelligent import MatchingIntelligentService
from .ai_services.alert_system import AlertSystemService
from .models import (
    IAReconnaissanceFaciale, IAPrediction, IAPattern, IACorrelation
)
from Criminel.models import CriminalFicheCriminelle
from django.core.files.base import ContentFile


# Instances globales des services
predictive_service = AnalysePredictiveService()
correlation_service = PatternCorrelationService()
statistique_service = AnalyseStatistiqueService()
prediction_recherche_service = PredictionRechercheService()
matching_service = MatchingIntelligentService()
alert_service = AlertSystemService()


def analyser_visage(criminel_id=None, image_file=None, image_path=None):
    """
    Fonction centralisée pour analyser un visage
    
    Utilise le service ArcFace pour la reconnaissance faciale.
    
    Args:
        criminel_id: ID optionnel du criminel pour comparaison ciblée
        image_file: Fichier image uploadé (Django UploadedFile)
        image_path: Chemin vers une image locale
        
    Returns:
        dict: Résultats de l'analyse
    """
    from Biometrie.services import ReconnaissanceFacialeService
    
    service = ReconnaissanceFacialeService()
    
    if image_file:
        return service.rechercher_dans_bd(image_source=image_file)
    elif image_path:
        return service.rechercher_dans_bd(image_source=image_path)
    elif criminel_id:
        return {
            'success': False,
            'error': 'Une image est requise pour la comparaison'
        }
    else:
        return {
            'success': False,
            'error': 'Paramètres manquants: image_file ou image_path requis'
        }


def predire_risque(criminel_id, type_prediction='recidive'):
    """
    Fonction centralisée pour prédire les risques
    
    Args:
        criminel_id: ID du criminel à analyser
        type_prediction: Type de prédiction ('recidive', 'zone_risque', 'dangerosite', 'association')
        
    Returns:
        dict: Résultats de la prédiction
    """
    try:
        criminel = CriminalFicheCriminelle.objects.get(id=criminel_id)
        
        # Choisir le type de prédiction
        if type_prediction == 'recidive':
            resultat = predictive_service.predire_risque_recidive(criminel)
        elif type_prediction == 'zone_risque':
            resultat = predictive_service.predire_zone_risque(criminel)
        elif type_prediction == 'dangerosite':
            resultat = predictive_service.predire_profil_dangerosite(criminel)
        elif type_prediction == 'association':
            resultat = predictive_service.predire_association_criminelle(criminel)
        else:
            return {
                'success': False,
                'error': f'Type de prédiction inconnu: {type_prediction}'
            }
        
        # Enregistrer dans la base de données
        if resultat.get('success'):
            IAPrediction.objects.create(
                fiche_criminelle=criminel,
                type_prediction=type_prediction,
                resultat_prediction=resultat,
                score_confiance=resultat.get('risque_recidive', 
                                           resultat.get('score_global', 0))
            )
        
        return resultat
        
    except CriminalFicheCriminelle.DoesNotExist:
        return {
            'success': False,
            'error': f'Criminel avec ID {criminel_id} introuvable'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Erreur lors de la prédiction: {str(e)}'
        }


def detecter_correlation(type_analyse='global', periode_jours=365, criminel_id=None):
    """
    Fonction centralisée pour détecter les corrélations
    
    Args:
        type_analyse: Type d'analyse ('global', 'temporel', 'geographique', 'statistiques')
        periode_jours: Période d'analyse en jours
        criminel_id: ID optionnel pour analyse ciblée
        
    Returns:
        dict: Résultats de l'analyse de corrélations
    """
    try:
        # Récupérer les criminels
        if criminel_id:
            criminels = CriminalFicheCriminelle.objects.filter(id=criminel_id)
        else:
            criminels = CriminalFicheCriminelle.objects.all()
        
        # Choisir le type d'analyse
        if type_analyse == 'global':
            resultat = correlation_service.detecter_correlations(criminels, periode_jours)
        elif type_analyse == 'temporel':
            # Récupérer toutes les infractions
            from Criminel.models import CriminalInfraction
            infractions = CriminalInfraction.objects.filter(
                fiche_criminelle__in=criminels
            )
            resultat = correlation_service.analyser_patterns_temporels(infractions)
        elif type_analyse == 'geographique':
            from Criminel.models import CriminalInfraction
            infractions = CriminalInfraction.objects.filter(
                fiche_criminelle__in=criminels
            )
            resultat = correlation_service.analyser_patterns_geographiques(infractions)
        elif type_analyse == 'statistiques':
            resultat = correlation_service.generer_statistiques_globales(criminels)
        else:
            return {
                'success': False,
                'error': f'Type d\'analyse inconnu: {type_analyse}'
            }
        
        # Enregistrer les patterns et corrélations importantes
        if resultat.get('success') and type_analyse == 'global':
            correlations_data = resultat.get('correlations', {})
            
            # Créer des patterns pour les corrélations importantes
            for type_corr, items in correlations_data.items():
                for item in items[:3]:  # Top 3 de chaque type
                    if isinstance(item, dict) and 'degre_correlation' in item:
                        pattern = IAPattern.objects.create(
                            nom_pattern=f"Pattern {type_corr}",
                            type_pattern=type_corr if type_corr != 'modus' else 'modus_operandi',
                            frequence=item.get('nb_criminels', 0),
                            niveau_risque=item.get('degre_correlation', 0),
                            donnees_sources=item
                        )
        
        return resultat
        
    except Exception as e:
        return {
            'success': False,
            'error': f'Erreur lors de la détection de corrélations: {str(e)}'
        }


# Fonctions utilitaires supplémentaires

def comparer_deux_visages(image1, image2):
    """Compare directement deux images de visages"""
    from Biometrie.services import ReconnaissanceFacialeService
    
    service = ReconnaissanceFacialeService()
    return service.comparer_visages(image1, image2)


def extraire_caracteristiques_faciales(image_path):
    """Extrait les caractéristiques d'un visage (encodage ArcFace)"""
    from Biometrie.services import ReconnaissanceFacialeService
    
    service = ReconnaissanceFacialeService()
    encodage = service.generer_encodage_facial(image_path)
    
    if encodage:
        return {
            'success': True,
            'encodage': encodage,
            'longueur': len(encodage)
        }
    else:
        return {
            'success': False,
            'error': 'Aucun visage détecté dans l\'image'
        }


def obtenir_statistiques_ia():
    """Retourne des statistiques globales sur les analyses IA"""
    try:
        stats = {
            'reconnaissance_faciale': {
                'total_analyses': IAReconnaissanceFaciale.objects.count(),
                'correspondances_trouvees': IAReconnaissanceFaciale.objects.filter(
                    statut='correspondance_trouvee'
                ).count(),
                'en_attente': IAReconnaissanceFaciale.objects.filter(
                    statut='en_attente'
                ).count()
            },
            'predictions': {
                'total_predictions': IAPrediction.objects.count(),
                'par_type': {}
            },
            'patterns': {
                'total_patterns': IAPattern.objects.count(),
                'par_type': {}
            },
            'correlations': {
                'total_correlations': IACorrelation.objects.count(),
                'par_type': {}
            }
        }
        
        # Compter par type de prédiction
        for choice in IAPrediction._meta.get_field('type_prediction').choices:
            type_val = choice[0]
            count = IAPrediction.objects.filter(type_prediction=type_val).count()
            stats['predictions']['par_type'][type_val] = count
        
        # Compter par type de pattern
        for choice in IAPattern._meta.get_field('type_pattern').choices:
            type_val = choice[0]
            count = IAPattern.objects.filter(type_pattern=type_val).count()
            stats['patterns']['par_type'][type_val] = count
        
        # Compter par type de corrélation
        for choice in IACorrelation._meta.get_field('type_correlation').choices:
            type_val = choice[0]
            count = IACorrelation.objects.filter(type_correlation=type_val).count()
            stats['correlations']['par_type'][type_val] = count
        
        return {
            'success': True,
            'statistiques': stats
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


# Export des fonctions principales
__all__ = [
    'analyser_visage',
    'predire_risque',
    'detecter_correlation',
    'comparer_deux_visages',
    'extraire_caracteristiques_faciales',
    'obtenir_statistiques_ia',
    'predictive_service',
    'correlation_service',
    'statistique_service',
    'prediction_recherche_service',
    'matching_service',
    'alert_service'
]

