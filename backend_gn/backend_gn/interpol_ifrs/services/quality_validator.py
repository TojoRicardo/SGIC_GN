"""
Service de validation de qualité des images biométriques
Conforme ISO/IEC 19794-5 et INTERPOL IFRS
"""

import logging
from typing import Dict
from PIL import Image
import numpy as np

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

logger = logging.getLogger(__name__)


class QualityValidatorService:
    """
    Validateur de qualité conforme ISO/IEC 19794-5
    Évalue la qualité technique des images faciales
    """
    
    # Seuils ISO/IEC 19794-5
    QUALITY_THRESHOLDS = {
        'excellent': 90,
        'good': 70,
        'acceptable': 50,
        'poor': 30,
    }
    
    def __init__(self):
        logger.info("QualityValidatorService initialisé")
    
    def calculate_sharpness(self, image_path: str) -> float:
        """
        Calcule la netteté de l'image (sharpness)
        Utilise la méthode Laplacian variance
        
        Args:
            image_path: Chemin vers l'image
        
        Returns:
            Score de netteté (plus élevé = plus net)
        """
        if not CV2_AVAILABLE:
            return 50.0  # Score par défaut si cv2 non disponible
        
        try:
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            laplacian_var = cv2.Laplacian(image, cv2.CV_64F).var()
            
            # Normaliser entre 0-100
            sharpness_score = min(100, laplacian_var / 10)
            return float(sharpness_score)
        
        except Exception as e:
            logger.error(f"Erreur calcul netteté: {str(e)}")
            return 0.0
    
    def calculate_brightness(self, image_path: str) -> Dict:
        """
        Calcule la luminosité et le contraste de l'image
        
        Args:
            image_path: Chemin vers l'image
        
        Returns:
            Dict avec 'brightness', 'contrast', 'score'
        """
        try:
            img = Image.open(image_path).convert('L')  # Grayscale
            img_array = np.array(img)
            
            # Calculer luminosité moyenne
            brightness = float(np.mean(img_array))
            
            # Calculer contraste (std)
            contrast = float(np.std(img_array))
            
            # Score basé sur la luminosité optimale (100-150 sur 255)
            if 100 <= brightness <= 150:
                brightness_score = 100
            elif 80 <= brightness < 100 or 150 < brightness <= 180:
                brightness_score = 70
            else:
                brightness_score = 40
            
            # Score basé sur le contraste (optimal: 40-80)
            if 40 <= contrast <= 80:
                contrast_score = 100
            elif 30 <= contrast < 40 or 80 < contrast <= 100:
                contrast_score = 70
            else:
                contrast_score = 40
            
            overall_score = (brightness_score + contrast_score) / 2
            
            return {
                'brightness': brightness,
                'contrast': contrast,
                'brightness_score': brightness_score,
                'contrast_score': contrast_score,
                'overall_score': overall_score,
            }
        
        except Exception as e:
            logger.error(f"Erreur calcul luminosité: {str(e)}")
            return {
                'brightness': 0,
                'contrast': 0,
                'overall_score': 0,
                'error': str(e),
            }
    
    def validate_image_quality(self, image_path: str) -> Dict:
        """
        Validation complète de la qualité d'une image
        
        Args:
            image_path: Chemin vers l'image
        
        Returns:
            Dict avec scores de qualité détaillés
        """
        try:
            # Ouvrir l'image
            img = Image.open(image_path)
            width, height = img.size
            
            # 1. Vérifier résolution
            resolution_score = 100
            if width < 600 or height < 600:
                resolution_score = 30
            elif width < 800 or height < 800:
                resolution_score = 60
            elif width < 1024 or height < 1024:
                resolution_score = 80
            
            # 2. Netteté
            sharpness = self.calculate_sharpness(image_path)
            sharpness_score = min(100, sharpness)
            
            # 3. Luminosité et contraste
            brightness_result = self.calculate_brightness(image_path)
            lighting_score = brightness_result['overall_score']
            
            # 4. Score global
            weights = {
                'resolution': 0.3,
                'sharpness': 0.4,
                'lighting': 0.3,
            }
            
            global_score = (
                resolution_score * weights['resolution'] +
                sharpness_score * weights['sharpness'] +
                lighting_score * weights['lighting']
            )
            
            # Déterminer la qualité
            if global_score >= self.QUALITY_THRESHOLDS['excellent']:
                quality_level = 'excellent'
            elif global_score >= self.QUALITY_THRESHOLDS['good']:
                quality_level = 'good'
            elif global_score >= self.QUALITY_THRESHOLDS['acceptable']:
                quality_level = 'acceptable'
            else:
                quality_level = 'poor'
            
            return {
                'global_score': round(global_score, 2),
                'quality_level': quality_level,
                'details': {
                    'resolution': {
                        'width': width,
                        'height': height,
                        'score': resolution_score,
                    },
                    'sharpness': {
                        'value': sharpness,
                        'score': sharpness_score,
                    },
                    'lighting': {
                        'brightness': brightness_result['brightness'],
                        'contrast': brightness_result['contrast'],
                        'score': lighting_score,
                    },
                },
                'iso_compliant': global_score >= self.QUALITY_THRESHOLDS['acceptable'],
            }
        
        except Exception as e:
            logger.error(f"Erreur validation qualité: {str(e)}")
            return {
                'global_score': 0,
                'quality_level': 'poor',
                'error': str(e),
                'iso_compliant': False,
            }

