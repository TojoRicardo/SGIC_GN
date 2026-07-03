"""
AI Face Recognition Module
Module de reconnaissance faciale basé sur l'IA

Ce module utilise DeepFace pour la reconnaissance faciale.
DeepFace supporte plusieurs backends: VGG-Face, Facenet, OpenFace, DeepID, ArcFace, etc.
"""
import os
import json
import numpy as np
from typing import Optional, List, Tuple, Dict
import logging

logger = logging.getLogger(__name__)


class FaceRecognitionAI:
    """
    Classe pour la reconnaissance faciale avec IA utilisant DeepFace
    """
    
    def __init__(self, model_name: str = "VGG-Face", detector_backend: str = "opencv"):
        """
        Initialise le modèle de reconnaissance faciale
        
        Args:
            model_name: Modèle à utiliser (VGG-Face, Facenet, OpenFace, DeepFace, DeepID, ArcFace, Dlib)
            detector_backend: Backend de détection (opencv, ssd, dlib, mtcnn, retinaface)
        """
        self.model_name = model_name
        self.detector_backend = detector_backend
        
        # Import DeepFace uniquement si disponible
        try:
            from deepface import DeepFace
            self.DeepFace = DeepFace
            self.available = True
            logger.info(f"DeepFace initialisé avec modèle: {model_name}, détecteur: {detector_backend}")
        except ImportError:
            logger.warning("DeepFace n'est pas installé. Fonctionnalités de reconnaissance faciale désactivées.")
            self.DeepFace = None
            self.available = False
    
    def extract_face_encoding(self, image_path: str) -> Optional[List[float]]:
        """
        Extrait l'encodage facial d'une image
        
        Args:
            image_path: Chemin vers l'image
            
        Returns:
            Encodage facial (vecteur de features) ou None si erreur
        """
        if not self.available:
            logger.warning("DeepFace non disponible")
            return None
        
        if not os.path.exists(image_path):
            logger.error(f"Fichier image non trouvé: {image_path}")
            return None
        
        try:
            # Extraire les embeddings (représentation vectorielle du visage)
            embedding_objs = self.DeepFace.represent(
                img_path=image_path,
                model_name=self.model_name,
                detector_backend=self.detector_backend,
                enforce_detection=False  # Ne pas échouer si aucun visage n'est détecté
            )
            
            if embedding_objs and len(embedding_objs) > 0:
                # Retourner le premier embedding trouvé
                embedding = embedding_objs[0]['embedding']
                logger.info(f"Encodage extrait avec succès: {len(embedding)} features")
                return embedding
            else:
                logger.warning(f"Aucun visage détecté dans: {image_path}")
                return None
                
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction d'encodage: {str(e)}")
            return None
    
    def compare_faces(self, known_encoding: List[float], unknown_encoding: List[float], 
                     tolerance: float = 0.6) -> Tuple[bool, float]:
        """
        Compare deux encodages faciaux
        
        Args:
            known_encoding: Encodage connu
            unknown_encoding: Encodage à comparer
            tolerance: Seuil de tolérance (plus bas = plus strict)
            
        Returns:
            Tuple (match: bool, distance: float)
        """
        if not known_encoding or not unknown_encoding:
            return False, float('inf')
        
        try:
            # Calculer la distance euclidienne
            known_array = np.array(known_encoding)
            unknown_array = np.array(unknown_encoding)
            distance = np.linalg.norm(known_array - unknown_array)
            
            # Normaliser la distance en score de confiance (0-1)
            # Plus la distance est faible, plus le score est élevé
            max_distance = 1.5  # Distance max typique pour VGG-Face
            normalized_distance = min(distance / max_distance, 1.0)
            
            match = normalized_distance <= tolerance
            
            logger.info(f"Comparaison: distance={distance:.4f}, normalized={normalized_distance:.4f}, match={match}")
            
            return match, normalized_distance
            
        except Exception as e:
            logger.error(f"Erreur lors de la comparaison: {str(e)}")
            return False, float('inf')
    
    def verify_faces(self, img1_path: str, img2_path: str, threshold: float = 0.6) -> Dict:
        """
        Vérifie si deux images contiennent le même visage
        
        Args:
            img1_path: Chemin vers la première image
            img2_path: Chemin vers la deuxième image
            threshold: Seuil de vérification
            
        Returns:
            Dictionnaire avec le résultat de vérification
        """
        if not self.available:
            return {"verified": False, "distance": float('inf'), "threshold": threshold}
        
        try:
            result = self.DeepFace.verify(
                img1_path=img1_path,
                img2_path=img2_path,
                model_name=self.model_name,
                detector_backend=self.detector_backend,
                enforce_detection=False
            )
            
            logger.info(f"Vérification: {result}")
            return result
            
        except Exception as e:
            logger.error(f"Erreur lors de la vérification: {str(e)}")
            return {"verified": False, "distance": float('inf'), "threshold": threshold}
    
    def detect_faces(self, image_path: str) -> List[Dict]:
        """
        Détecte les visages dans une image
        
        Args:
            image_path: Chemin vers l'image
            
        Returns:
            Liste de dictionnaires contenant les coordonnées et informations des visages
        """
        if not self.available:
            return []
        
        if not os.path.exists(image_path):
            logger.error(f"Fichier image non trouvé: {image_path}")
            return []
        
        try:
            # Utiliser extract_faces de DeepFace
            faces = self.DeepFace.extract_faces(
                img_path=image_path,
                detector_backend=self.detector_backend,
                enforce_detection=False
            )
            
            logger.info(f"{len(faces)} visage(s) détecté(s)")
            return faces
            
        except Exception as e:
            logger.error(f"Erreur lors de la détection: {str(e)}")
            return []
    
    def get_face_landmarks(self, image_path: str) -> List[Dict]:
        """
        Extrait les points de repère faciaux (landmarks)
        
        Args:
            image_path: Chemin vers l'image
            
        Returns:
            Points de repère faciaux (yeux, nez, bouche, etc.)
        """
        if not self.available:
            return []
        
        try:
            faces = self.detect_faces(image_path)
            
            # DeepFace retourne les régions faciales
            landmarks = []
            for face in faces:
                if 'facial_area' in face:
                    landmarks.append({
                        'facial_area': face['facial_area'],
                        'confidence': face.get('confidence', 0)
                    })
            
            logger.info(f"{len(landmarks)} landmark(s) extrait(s)")
            return landmarks
            
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction de landmarks: {str(e)}")
            return []
    
    def analyze_face(self, image_path: str) -> Dict:
        """
        Analyse complète d'un visage (âge, genre, émotion, race)
        
        Args:
            image_path: Chemin vers l'image
            
        Returns:
            Dictionnaire avec les analyses
        """
        if not self.available:
            return {}
        
        try:
            analysis = self.DeepFace.analyze(
                img_path=image_path,
                actions=['age', 'gender', 'emotion', 'race'],
                detector_backend=self.detector_backend,
                enforce_detection=False
            )
            
            logger.info(f"Analyse complétée: {analysis}")
            return analysis
            
        except Exception as e:
            logger.error(f"Erreur lors de l'analyse: {str(e)}")
            return {}

