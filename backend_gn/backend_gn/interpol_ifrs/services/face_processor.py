"""
Service de traitement facial conforme INTERPOL IFRS
Utilise ArcFace (InceptionResnetV1) pour l'encodage des visages
"""

import logging
from typing import Optional, Dict, Any
from django.core.files.uploadedfile import UploadedFile

logger = logging.getLogger(__name__)


class FaceProcessorService:
    """
    Service de traitement facial pour INTERPOL IFRS
    Délègue le traitement au module Biometrie qui utilise ArcFace
    """
    
    def __init__(self):
        """Initialise le service"""
        self.service_biometrie = None
        logger.info("FaceProcessorService initialisé (utilise ArcFace via Biometrie)")
    
    def _get_service(self):
        """Récupère le service de reconnaissance faciale (lazy loading)"""
        if self.service_biometrie is None:
            from Biometrie.services import ReconnaissanceFacialeService
            self.service_biometrie = ReconnaissanceFacialeService()
        return self.service_biometrie
    
    def encode_face(self, image_source) -> Optional[list]:
        """
        Encode un visage en vecteur biométrique (embedding)
        
        Args:
            image_source: Chemin d'image ou fichier uploadé
            
        Returns:
            list: Vecteur d'encodage facial ou None si échec
        """
        try:
            service = self._get_service()
            encodage = service.generer_encodage_facial(image_source)
            
            if encodage is not None:
                logger.info(f"Visage encodé avec succès (dimension: {len(encodage)})")
                return encodage.tolist() if hasattr(encodage, 'tolist') else list(encodage)
            else:
                logger.warning("Aucun visage détecté dans l'image")
                return None
                
        except Exception as e:
            logger.error(f"Erreur lors de l'encodage du visage: {e}")
            return None
    
    def detect_face(self, image_source) -> Dict[str, Any]:
        """
        Détecte un visage dans une image
        
        Args:
            image_source: Chemin d'image ou fichier uploadé
            
        Returns:
            dict: Informations sur le visage détecté
        """
        try:
            service = self._get_service()
            
            # Utiliser l'encodage pour détecter si un visage est présent
            encodage = service.generer_encodage_facial(image_source)
            
            if encodage is not None:
                return {
                    'success': True,
                    'face_detected': True,
                    'encoding_dimension': len(encodage),
                    'message': 'Visage détecté avec succès'
                }
            else:
                return {
                    'success': False,
                    'face_detected': False,
                    'message': 'Aucun visage détecté'
                }
                
        except Exception as e:
            logger.error(f"Erreur lors de la détection du visage: {e}")
            return {
                'success': False,
                'face_detected': False,
                'error': str(e),
                'message': 'Erreur lors de la détection'
            }
    
    def compare_faces(self, image1, image2) -> Dict[str, Any]:
        """
        Compare deux visages
        
        Args:
            image1: Première image
            image2: Deuxième image
            
        Returns:
            dict: Résultat de la comparaison
        """
        try:
            service = self._get_service()
            resultat = service.comparer_visages(image1, image2)
            
            return resultat
                
        except Exception as e:
            logger.error(f"Erreur lors de la comparaison: {e}")
            return {
                'success': False,
                'error': str(e),
                'message': 'Erreur lors de la comparaison'
            }
    
    def search_in_database(self, image_source, limit=10) -> Dict[str, Any]:
        """
        Recherche un visage dans la base de données
        
        Args:
            image_source: Image à rechercher
            limit: Nombre maximum de résultats
            
        Returns:
            dict: Résultats de la recherche
        """
        try:
            service = self._get_service()
            resultats = service.rechercher_dans_bd(
                image_source=image_source,
                limite_resultats=limit
            )
            
            return resultats
                
        except Exception as e:
            logger.error(f"Erreur lors de la recherche: {e}")
            return {
                'success': False,
                'error': str(e),
                'message': 'Erreur lors de la recherche'
            }

