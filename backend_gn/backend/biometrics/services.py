"""
Business logic services for biometrics app
"""
import json
import logging
from typing import List, Optional, Dict
from django.core.files.storage import default_storage
from .models import ReconnaissanceFaciale, CorrespondanceFaciale, PhotoCriminelle, Empreinte
from .ai_face_recognition import FaceRecognitionAI

logger = logging.getLogger(__name__)


class BiometricService:
    """Service pour la gestion de la biométrie"""
    
    def __init__(self):
        """Initialise le service avec le moteur de reconnaissance faciale"""
        self.face_ai = FaceRecognitionAI(model_name="VGG-Face", detector_backend="opencv")
    
    def perform_facial_recognition(self, reconnaissance: ReconnaissanceFaciale, 
                                   confidence_threshold: float = 0.6,
                                   max_results: int = 10) -> List[CorrespondanceFaciale]:
        """
        Effectue la reconnaissance faciale sur une photo
        
        Args:
            reconnaissance: Instance de ReconnaissanceFaciale
            confidence_threshold: Seuil de confiance minimum (0-1)
            max_results: Nombre maximum de résultats à retourner
        
        Returns:
            Liste des correspondances faciales créées
        """
        logger.info(f"Début de la reconnaissance faciale pour {reconnaissance}")
        
        if not self.face_ai.available:
            logger.error("Module de reconnaissance faciale non disponible")
            return []
        
        if not reconnaissance.photo_recherchee:
            logger.error("Aucune photo fournie pour la reconnaissance")
            return []
        
        try:
            # 1. Extraire l'encodage de la photo recherchée
            photo_path = reconnaissance.photo_recherchee.path
            encoding_recherche = self.face_ai.extract_face_encoding(photo_path)
            
            if not encoding_recherche:
                logger.warning("Aucun visage détecté dans la photo recherchée")
                return []
            
            # 2. Comparer avec toutes les photos de criminels avec encodage
            correspondances = []
            photos_db = PhotoCriminelle.objects.exclude(encodage_facial='').exclude(encodage_facial__isnull=True)
            
            logger.info(f"Comparaison avec {photos_db.count()} photos dans la base")
            
            for photo in photos_db:
                try:
                    # Décoder l'encodage stocké
                    encoding_db = json.loads(photo.encodage_facial) if isinstance(photo.encodage_facial, str) else photo.encodage_facial
                    
                    # Comparer les encodages
                    match, distance = self.face_ai.compare_faces(encoding_db, encoding_recherche)
                    
                    # Calculer le score de confiance (inverse de la distance normalisée)
                    score_confiance = 1.0 - distance
                    
                    # Créer une correspondance si le score dépasse le seuil
                    if score_confiance >= confidence_threshold:
                        correspondance = CorrespondanceFaciale.objects.create(
                            reconnaissance=reconnaissance,
                            criminel=photo.criminel,
                            photo_correspondante=photo,
                            score_confiance=score_confiance,
                            distance_euclidienne=distance
                        )
                        correspondances.append(correspondance)
                        logger.info(f"Correspondance trouvée: {photo.criminel} (score: {score_confiance:.2f})")
                
                except Exception as e:
                    logger.error(f"Erreur lors de la comparaison avec photo {photo.id}: {str(e)}")
                    continue
            
            # 3. Trier par score de confiance et limiter les résultats
            correspondances.sort(key=lambda x: x.score_confiance, reverse=True)
            correspondances = correspondances[:max_results]
            
            logger.info(f"Reconnaissance terminée: {len(correspondances)} correspondance(s) trouvée(s)")
            return correspondances
        
        except Exception as e:
            logger.error(f"Erreur lors de la reconnaissance faciale: {str(e)}")
            return []
    
    def encode_face_photo(self, photo: PhotoCriminelle) -> Optional[str]:
        """
        Encode une photo pour la reconnaissance faciale
        
        Args:
            photo: Instance de PhotoCriminelle
        
        Returns:
            Encodage facial au format JSON ou None si erreur
        """
        logger.info(f"Encodage de la photo {photo.id}")
        
        if not self.face_ai.available:
            logger.warning("Module de reconnaissance faciale non disponible")
            return None
        
        if not photo.image:
            logger.error("Aucune image associée à la photo")
            return None
        
        try:
            # Extraire l'encodage
            image_path = photo.image.path
            encoding = self.face_ai.extract_face_encoding(image_path)
            
            if encoding:
                # Convertir en JSON pour stockage
                encoding_json = json.dumps(encoding)
                logger.info(f"Photo {photo.id} encodée avec succès")
                return encoding_json
            else:
                logger.warning(f"Aucun visage détecté dans la photo {photo.id}")
                return None
        
        except Exception as e:
            logger.error(f"Erreur lors de l'encodage de la photo {photo.id}: {str(e)}")
            return None
    
    def extract_face_landmarks(self, photo: PhotoCriminelle) -> Optional[Dict]:
        """
        Extrait les points faciaux d'une photo
        
        Args:
            photo: Instance de PhotoCriminelle
        
        Returns:
            Dictionnaire des points faciaux ou None
        """
        if not self.face_ai.available or not photo.image:
            return None
        
        try:
            image_path = photo.image.path
            landmarks = self.face_ai.get_face_landmarks(image_path)
            return landmarks[0] if landmarks else None
        
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction des landmarks: {str(e)}")
            return None
    
    def analyze_face_attributes(self, photo: PhotoCriminelle) -> Optional[Dict]:
        """
        Analyse les attributs faciaux (âge, genre, émotion)
        
        Args:
            photo: Instance de PhotoCriminelle
        
        Returns:
            Dictionnaire d'attributs ou None
        """
        if not self.face_ai.available or not photo.image:
            return None
        
        try:
            image_path = photo.image.path
            analysis = self.face_ai.analyze_face(image_path)
            return analysis
        
        except Exception as e:
            logger.error(f"Erreur lors de l'analyse faciale: {str(e)}")
            return None
    
    def verify_face_match(self, photo1: PhotoCriminelle, photo2: PhotoCriminelle, 
                         threshold: float = 0.6) -> Dict:
        """
        Vérifie si deux photos correspondent au même visage
        
        Args:
            photo1: Première photo
            photo2: Deuxième photo
            threshold: Seuil de vérification
        
        Returns:
            Résultat de vérification
        """
        if not self.face_ai.available:
            return {"verified": False, "error": "Module IA non disponible"}
        
        if not photo1.image or not photo2.image:
            return {"verified": False, "error": "Images manquantes"}
        
        try:
            result = self.face_ai.verify_faces(
                photo1.image.path,
                photo2.image.path,
                threshold=threshold
            )
            return result
        
        except Exception as e:
            logger.error(f"Erreur lors de la vérification: {str(e)}")
            return {"verified": False, "error": str(e)}
    
    def batch_encode_photos(self, queryset=None) -> Dict[str, int]:
        """
        Encode en masse les photos qui n'ont pas encore d'encodage
        
        Args:
            queryset: QuerySet de PhotoCriminelle (ou None pour toutes)
        
        Returns:
            Statistiques d'encodage
        """
        if queryset is None:
            queryset = PhotoCriminelle.objects.filter(
                encodage_facial__in=['', None]
            ).exclude(image='')
        
        stats = {
            'total': queryset.count(),
            'success': 0,
            'failed': 0,
            'no_face': 0
        }
        
        logger.info(f"Début d'encodage en masse: {stats['total']} photos")
        
        for photo in queryset:
            encoding = self.encode_face_photo(photo)
            
            if encoding:
                photo.encodage_facial = encoding
                
                # Extraire aussi les landmarks si possible
                landmarks = self.extract_face_landmarks(photo)
                if landmarks:
                    photo.points_faciaux = landmarks
                
                photo.save()
                stats['success'] += 1
            else:
                if not self.face_ai.detect_faces(photo.image.path):
                    stats['no_face'] += 1
                else:
                    stats['failed'] += 1
        
        logger.info(f"Encodage terminé: {stats['success']} succès, {stats['failed']} échecs, {stats['no_face']} sans visage")
        return stats


# Instance globale du service
biometric_service = BiometricService()

