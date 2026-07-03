"""
Moteur de recherche biométrique conforme INTERPOL IFRS
Effectue les recherches avec ranking, scoring, et gestion des seuils
"""

import logging
from typing import List, Dict, Tuple
import numpy as np
from django.db.models import Q

from ..models import Person, FaceEncoding, SearchResult

logger = logging.getLogger(__name__)


class SearchEngineService:
    """
    Moteur de recherche pour probe images
    Conforme INTERPOL IFRS Best Practices
    """
    
    # Seuils opérationnels INTERPOL
    THRESHOLDS = {
        'high_confidence': 0.9,  # 90%+ similarité
        'medium_confidence': 0.7,  # 70-90% similarité
        'low_confidence': 0.6,  # 60-70% similarité (seuil minimum)
    }
    
    def __init__(self, algorithm='disabled'):
        """
        Initialize le moteur de recherche
        
        Utilise ArcFace par défaut pour la reconnaissance faciale.
        """
        self.algorithm = algorithm
        logger.info(f"SearchEngineService initialisé avec {algorithm}")
    
    def search(
        self,
        probe_encoding: List[float],
        max_results: int = 10,
        threshold: float = 0.6,
        only_flagged: bool = False,
    ) -> List[Dict]:
        """
        Effectue une recherche biométrique
        
        Args:
            probe_encoding: Vecteur d'encodage de l'image probe
            max_results: Nombre maximum de résultats
            threshold: Seuil de distance minimum
            only_flagged: Si True, chercher uniquement dans les personnes signalées
        
        Returns:
            Liste de dict avec candidats triés par score
        """
        try:
            # Récupérer tous les encodages actifs
            query = FaceEncoding.objects.filter(
                person__is_active=True,
                algorithm=self.algorithm,
                face_detected=True,
            ).select_related('person', 'biometric_image')
            
            if only_flagged:
                query = query.filter(person__is_flagged=True)
            
            candidates = []
            probe_array = np.array(probe_encoding)
            
            # Comparer avec tous les encodages
            for face_enc in query:
                stored_encoding = face_enc.get_vector_as_list()
                stored_array = np.array(stored_encoding)
                
                # Calculer la distance euclidienne
                distance = float(np.linalg.norm(probe_array - stored_array))
                
                # Convertir en score de similarité (0-1)
                similarity_score = max(0.0, 1.0 - (distance / 1.0))
                
                # Filtrer selon le seuil
                if distance < threshold:
                    candidates.append({
                        'person': face_enc.person,
                        'face_encoding': face_enc,
                        'distance': distance,
                        'similarity_score': similarity_score,
                        'threshold_met': True,
                    })
            
            # Trier par distance (plus petite distance = meilleur match)
            candidates.sort(key=lambda x: x['distance'])
            
            # Limiter au nombre max de résultats
            candidates = candidates[:max_results]
            
            # Ajouter le rang
            for i, candidate in enumerate(candidates, 1):
                candidate['rank'] = i
            
            logger.info(f"Recherche terminée: {len(candidates)} candidat(s) trouvé(s)")
            return candidates
        
        except Exception as e:
            logger.error(f"Erreur lors de la recherche: {str(e)}", exc_info=True)
            return []
    
    def save_search_results(
        self,
        probe_hash: str,
        candidates: List[Dict],
        performed_by,
        case_reference: str = None,
        legal_basis: str = None,
    ) -> List[SearchResult]:
        """
        Sauvegarde les résultats de recherche pour review humain
        
        Args:
            probe_hash: Hash SHA-256 de l'image probe
            candidates: Liste des candidats trouvés
            performed_by: Utilisateur qui effectue la recherche
            case_reference: Référence du dossier
            legal_basis: Base légale de la recherche
        
        Returns:
            Liste des SearchResult créés
        """
        search_results = []
        
        try:
            for candidate in candidates:
                search_result = SearchResult.objects.create(
                    probe_hash=probe_hash,
                    search_performed_by=performed_by,
                    candidate_person=candidate['person'],
                    rank=candidate['rank'],
                    similarity_score=candidate['similarity_score'],
                    distance=candidate['distance'],
                    algorithm_used=self.algorithm,
                    threshold_met=candidate['threshold_met'],
                    case_reference=case_reference,
                    legal_basis=legal_basis,
                )
                search_results.append(search_result)
            
            logger.info(f"{len(search_results)} résultat(s) de recherche sauvegardé(s)")
            return search_results
        
        except Exception as e:
            logger.error(f"Erreur sauvegarde résultats: {str(e)}")
            return []
    
    def get_confidence_level(self, similarity_score: float) -> str:
        """
        Retourne le niveau de confiance basé sur le score
        
        Args:
            similarity_score: Score de similarité (0-1)
        
        Returns:
            'HIGH', 'MEDIUM', 'LOW'
        """
        if similarity_score >= self.THRESHOLDS['high_confidence']:
            return 'HIGH'
        elif similarity_score >= self.THRESHOLDS['medium_confidence']:
            return 'MEDIUM'
        else:
            return 'LOW'

