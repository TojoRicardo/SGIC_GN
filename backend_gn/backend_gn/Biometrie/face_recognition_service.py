"""
Module de reconnaissance faciale utilisant ArcFace
================================================

Ce module implémente la reconnaissance faciale avec le modèle ArcFace
pour l'identification des criminels dans la base de données biométrique.

Architecture:
- Détection de visages: MTCNN (Multi-task Cascaded Convolutional Networks)
- Extraction d'embeddings: ArcFace (Additive Angular Margin Loss)
- Comparaison: Distance euclidienne entre embeddings

Références:
- ArcFace: https://arxiv.org/abs/1801.07698
- MTCNN: https://arxiv.org/abs/1604.02878
"""

import os
import numpy as np
import cv2
import json
import time
from PIL import Image
from typing import List, Dict, Optional, Tuple, Any
from django.core.files.uploadedfile import UploadedFile
from django.conf import settings

try:
    import torch
    import torch.nn.functional as F
    from torchvision import transforms
    from facenet_pytorch import MTCNN, InceptionResnetV1
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False
    torch = None  # Pour éviter les erreurs de type hints
    print("⚠️ PyTorch ou facenet-pytorch non disponible. La reconnaissance faciale sera limitée.")


class ArcFaceRecognitionService:
    """
    Service de reconnaissance faciale basé sur ArcFace
    
    Utilise:
    - MTCNN pour la détection de visages
    - InceptionResnetV1 (pré-entraîné avec ArcFace) pour l'extraction d'embeddings
    - Distance euclidienne pour la comparaison
    """
    
    def __init__(self, 
                 seuil_confiance: float = 0.6,
                 taille_image: int = 160,
                 device: Optional[str] = None):
        """
        Initialise le service de reconnaissance faciale
        
        Args:
            seuil_confiance: Seuil de similarité pour considérer une correspondance (0.0 à 1.0)
            taille_image: Taille des images pour le modèle (par défaut 160x160)
            device: Device PyTorch ('cuda' ou 'cpu', auto-détection si None)
        """
        self.seuil_confiance = seuil_confiance
        self.taille_image = taille_image
        
        if not TORCH_AVAILABLE:
            raise ImportError(
                "PyTorch et facenet-pytorch sont requis pour la reconnaissance faciale. "
                "Installez-les avec: pip install torch torchvision facenet-pytorch"
            )
        
        # Configuration du device
        if device is None:
            self.device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
        else:
            self.device = torch.device(device)
        
        print(f"🔧 Initialisation du service ArcFace sur {self.device}")
        
        # Initialisation de MTCNN pour la détection de visages
        self.mtcnn = MTCNN(
            image_size=self.taille_image,
            margin=20,
            min_face_size=20,
            thresholds=[0.6, 0.7, 0.7],  # Seuils pour les 3 stages
            factor=0.709,
            post_process=True,
            device=self.device,
            keep_all=False  # Ne garder que le visage le plus grand
        )
        
        # Initialisation du modèle ArcFace (InceptionResnetV1)
        # Utilisation du modèle pré-entraîné sur VGGFace2
        self.model = InceptionResnetV1(
            pretrained='vggface2',
            classify=False,  # Mode embedding (pas de classification)
            device=self.device
        ).eval()
        
        print("✅ Service ArcFace initialisé avec succès")
    
    def charger_image(self, source: Any) -> Optional[Image.Image]:
        """
        Charge une image depuis différentes sources
        
        Args:
            source: Peut être un chemin de fichier, UploadedFile Django, ou bytes
            
        Returns:
            Image PIL ou None si échec
        """
        try:
            # Cas 1: Chemin de fichier (string)
            if isinstance(source, str):
                if os.path.exists(source):
                    return Image.open(source).convert('RGB')
                else:
                    print(f"❌ Fichier introuvable: {source}")
                    return None
            
            # Cas 2: UploadedFile Django
            elif isinstance(source, UploadedFile):
                source.seek(0)
                return Image.open(source).convert('RGB')
            
            # Cas 3: Bytes
            elif isinstance(source, bytes):
                from io import BytesIO
                return Image.open(BytesIO(source)).convert('RGB')
            
            # Cas 4: Déjà une image PIL
            elif isinstance(source, Image.Image):
                return source.convert('RGB')
            
            else:
                print(f"❌ Type de source non supporté: {type(source)}")
                return None
                
        except Exception as e:
            print(f"❌ Erreur lors du chargement de l'image: {e}")
            return None
    
    def detecter_visage(self, image: Image.Image) -> Optional[Any]:
        """
        Détecte et extrait un visage d'une image
        
        Args:
            image: Image PIL
            
        Returns:
            Tensor du visage aligné et recadré, ou None si aucun visage détecté
        """
        try:
            # MTCNN détecte et aligne le visage automatiquement
            face_tensor = self.mtcnn(image)
            
            if face_tensor is None:
                print("⚠️ Aucun visage détecté dans l'image")
                return None
            
            return face_tensor
            
        except Exception as e:
            print(f"❌ Erreur lors de la détection de visage: {e}")
            return None
    
    def generer_embedding(self, face_tensor: Any) -> Optional[np.ndarray]:
        """
        Génère un embedding (vecteur de caractéristiques) pour un visage
        
        Args:
            face_tensor: Tensor du visage prétraité
            
        Returns:
            Embedding numpy array (512 dimensions) ou None
        """
        try:
            # Ajouter dimension batch si nécessaire
            if face_tensor.dim() == 3:
                face_tensor = face_tensor.unsqueeze(0)
            
            # Déplacer sur le bon device
            face_tensor = face_tensor.to(self.device)
            
            # Générer l'embedding
            with torch.no_grad():
                embedding = self.model(face_tensor)
            
            # Normaliser l'embedding (important pour ArcFace)
            embedding = F.normalize(embedding, p=2, dim=1)
            
            # Convertir en numpy
            return embedding.cpu().numpy().flatten()
            
        except Exception as e:
            print(f"❌ Erreur lors de la génération d'embedding: {e}")
            return None
    
    def generer_encodage_facial(self, source: Any) -> Optional[List[float]]:
        """
        Génère l'encodage facial complet à partir d'une image
        
        Args:
            source: Source de l'image (chemin, UploadedFile, bytes)
            
        Returns:
            Liste de float (embedding) ou None
        """
        # Charger l'image
        image = self.charger_image(source)
        if image is None:
            return None
        
        # Détecter le visage
        face_tensor = self.detecter_visage(image)
        if face_tensor is None:
            return None
        
        # Générer l'embedding
        embedding = self.generer_embedding(face_tensor)
        if embedding is None:
            return None
        
        # Convertir en liste pour JSON
        return embedding.tolist()
    
    def calculer_distance(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Calcule la distance euclidienne entre deux embeddings
        
        Args:
            embedding1: Premier embedding
            embedding2: Deuxième embedding
            
        Returns:
            Distance euclidienne (plus petit = plus similaire)
        """
        return np.linalg.norm(embedding1 - embedding2)
    
    def calculer_similarite(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Calcule un score de similarité entre deux embeddings
        
        Args:
            embedding1: Premier embedding
            embedding2: Deuxième embedding
            
        Returns:
            Score de similarité entre 0 et 1 (1 = identique)
        """
        distance = self.calculer_distance(embedding1, embedding2)
        
        # Conversion distance -> similarité
        # Distance typique pour des visages différents: ~1.0
        # Distance typique pour le même visage: ~0.4
        # On normalise pour avoir un score entre 0 et 1
        similarite = max(0.0, 1.0 - distance / 1.5)
        
        return similarite
    
    def comparer_visages(self, image1: Any, image2: Any) -> Dict[str, Any]:
        """
        Compare deux visages
        
        Args:
            image1: Première image source
            image2: Deuxième image source
            
        Returns:
            Dictionnaire avec les résultats de la comparaison
        """
        debut = time.time()
        
        # Générer les embeddings
        embedding1 = self.generer_encodage_facial(image1)
        if embedding1 is None:
            return {
                'succes': False,
                'erreur': 'Aucun visage détecté dans la première image',
                'temps_execution': time.time() - debut
            }
        
        embedding2 = self.generer_encodage_facial(image2)
        if embedding2 is None:
            return {
                'succes': False,
                'erreur': 'Aucun visage détecté dans la deuxième image',
                'temps_execution': time.time() - debut
            }
        
        # Convertir en numpy
        emb1 = np.array(embedding1)
        emb2 = np.array(embedding2)
        
        # Calculer la similarité
        similarite = self.calculer_similarite(emb1, emb2)
        distance = self.calculer_distance(emb1, emb2)
        
        # Déterminer si c'est une correspondance
        est_correspondance = similarite >= self.seuil_confiance
        
        return {
            'succes': True,
            'est_correspondance': est_correspondance,
            'score_similarite': float(similarite),
            'distance_euclidienne': float(distance),
            'seuil_confiance': self.seuil_confiance,
            'temps_execution': time.time() - debut
        }
    
    def rechercher_dans_embeddings(self,
                                   embedding_recherche: np.ndarray,
                                   embeddings_bd: List[Tuple[int, np.ndarray]],
                                   limite_resultats: int = 10) -> List[Dict[str, Any]]:
        """
        Recherche les correspondances les plus proches dans une liste d'embeddings
        
        Args:
            embedding_recherche: Embedding à rechercher
            embeddings_bd: Liste de tuples (id, embedding)
            limite_resultats: Nombre max de résultats
            
        Returns:
            Liste de correspondances triées par score
        """
        resultats = []
        
        for criminel_id, embedding_bd in embeddings_bd:
            # Calculer la similarité
            similarite = self.calculer_similarite(embedding_recherche, embedding_bd)
            distance = self.calculer_distance(embedding_recherche, embedding_bd)
            
            # Ajouter aux résultats si au-dessus du seuil
            if similarite >= self.seuil_confiance:
                resultats.append({
                    'criminel_id': criminel_id,
                    'score_correspondance': float(similarite),
                    'distance': float(distance),
                    'est_correspondance': True
                })
        
        # Trier par score décroissant
        resultats.sort(key=lambda x: x['score_correspondance'], reverse=True)
        
        # Limiter le nombre de résultats
        return resultats[:limite_resultats]
    
    def obtenir_info_modele(self) -> Dict[str, Any]:
        """
        Retourne les informations sur le modèle
        
        Returns:
            Dictionnaire avec les infos du modèle
        """
        return {
            'modele': 'ArcFace (InceptionResnetV1)',
            'pretrained': 'VGGFace2',
            'taille_embedding': 512,
            'taille_image': self.taille_image,
            'device': str(self.device),
            'seuil_confiance': self.seuil_confiance,
            'pytorch_version': torch.__version__ if TORCH_AVAILABLE else 'N/A',
            'cuda_disponible': torch.cuda.is_available() if TORCH_AVAILABLE else False
        }


# Alias pour compatibilité avec l'ancien code
class ReconnaissanceFacialeService(ArcFaceRecognitionService):
    """
    Service de reconnaissance faciale (alias pour rétrocompatibilité)
    """
    
    def __init__(self, seuil_confiance: float = 0.6):
        super().__init__(seuil_confiance=seuil_confiance)
    
    def rechercher_dans_bd(self, 
                          image_source: Any, 
                          limite_resultats: int = 10,
                          utilisateur: Any = None) -> Dict[str, Any]:
        """
        Recherche un visage dans la base de données
        
        Args:
            image_source: Image à rechercher
            limite_resultats: Nombre max de résultats
            utilisateur: Utilisateur effectuant la recherche
            
        Returns:
            Dictionnaire avec les résultats de la recherche
        """
        from .models import BiometriePhoto
        
        debut = time.time()
        
        # Générer l'embedding de l'image source
        embedding_source = self.generer_encodage_facial(image_source)
        if embedding_source is None:
            return {
                'succes': False,
                'erreur': 'Aucun visage détecté dans l\'image source',
                'temps_execution': time.time() - debut
            }
        
        # Récupérer toutes les photos avec encodage
        photos_bd = BiometriePhoto.objects.filter(
            encodage_facial__isnull=False,
            est_active=True
        ).select_related('criminel')
        
        # Préparer les embeddings pour la comparaison
        embeddings_bd = []
        for photo in photos_bd:
            try:
                encodage = json.loads(photo.encodage_facial)
                embedding = np.array(encodage)
                embeddings_bd.append((photo.criminel.id, embedding))
            except (json.JSONDecodeError, ValueError) as e:
                print(f"⚠️ Encodage invalide pour photo {photo.id}: {e}")
                continue
        
        # Rechercher les correspondances
        embedding_np = np.array(embedding_source)
        correspondances = self.rechercher_dans_embeddings(
            embedding_np,
            embeddings_bd,
            limite_resultats
        )
        
        # Enrichir avec les infos criminels
        resultats_enrichis = []
        for corr in correspondances:
            try:
                from Criminel.models import CriminalFicheCriminelle
                criminel = CriminalFicheCriminelle.objects.get(id=corr['criminel_id'])
                
                resultats_enrichis.append({
                    'criminel_id': criminel.id,
                    'nom': criminel.nom,
                    'prenom': criminel.prenom,
                    'score_correspondance': corr['score_correspondance'],
                    'distance': corr['distance'],
                    'est_correspondance': corr['est_correspondance']
                })
            except Exception as e:
                print(f"⚠️ Erreur lors de la récupération du criminel {corr['criminel_id']}: {e}")
                continue
        
        temps_total = time.time() - debut
        
        # Préparer la réponse
        if resultats_enrichis:
            return {
                'succes': True,
                'meilleure_correspondance': resultats_enrichis[0],
                'tous_resultats': resultats_enrichis,
                'nombre_comparaisons': len(embeddings_bd),
                'temps_execution': temps_total
            }
        else:
            return {
                'succes': True,
                'meilleure_correspondance': None,
                'tous_resultats': [],
                'nombre_comparaisons': len(embeddings_bd),
                'temps_execution': temps_total,
                'message': 'Aucune correspondance trouvée'
            }
    
    def comparer_avec_criminel(self,
                               image_source: Any,
                               criminel_id: int) -> Dict[str, Any]:
        """
        Compare une image avec toutes les photos d'un criminel spécifique
        
        Args:
            image_source: Image à comparer
            criminel_id: ID du criminel
            
        Returns:
            Dictionnaire avec les résultats
        """
        from .models import BiometriePhoto
        
        debut = time.time()
        
        # Générer l'embedding de l'image source
        embedding_source = self.generer_encodage_facial(image_source)
        if embedding_source is None:
            return {
                'succes': False,
                'erreur': 'Aucun visage détecté dans l\'image source',
                'temps_execution': time.time() - debut
            }
        
        # Récupérer les photos du criminel
        photos = BiometriePhoto.objects.filter(
            criminel_id=criminel_id,
            encodage_facial__isnull=False,
            est_active=True
        )
        
        if not photos.exists():
            return {
                'succes': False,
                'erreur': 'Aucune photo biométrique trouvée pour ce criminel',
                'temps_execution': time.time() - debut
            }
        
        # Comparer avec chaque photo
        comparaisons = []
        embedding_np = np.array(embedding_source)
        
        for photo in photos:
            try:
                encodage = json.loads(photo.encodage_facial)
                embedding_bd = np.array(encodage)
                
                similarite = self.calculer_similarite(embedding_np, embedding_bd)
                distance = self.calculer_distance(embedding_np, embedding_bd)
                
                comparaisons.append({
                    'photo_id': photo.id,
                    'type_photo': photo.type_photo,
                    'score_similarite': float(similarite),
                    'distance': float(distance),
                    'est_correspondance': similarite >= self.seuil_confiance
                })
            except Exception as e:
                print(f"⚠️ Erreur pour photo {photo.id}: {e}")
                continue
        
        # Trouver la meilleure correspondance
        if comparaisons:
            meilleure = max(comparaisons, key=lambda x: x['score_similarite'])
            
            return {
                'succes': True,
                'criminel_id': criminel_id,
                'meilleure_correspondance': meilleure,
                'toutes_comparaisons': comparaisons,
                'nombre_photos_comparees': len(comparaisons),
                'temps_execution': time.time() - debut
            }
        else:
            return {
                'succes': False,
                'erreur': 'Impossible de comparer les photos',
                'temps_execution': time.time() - debut
            }
    
    def mettre_a_jour_encodages(self, criminel_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Recalcule les encodages faciaux pour les photos
        
        Args:
            criminel_id: ID du criminel (None = tous)
            
        Returns:
            Statistiques de mise à jour
        """
        from .models import BiometriePhoto
        
        debut = time.time()
        
        # Récupérer les photos à traiter
        photos = BiometriePhoto.objects.filter(est_active=True)
        if criminel_id:
            photos = photos.filter(criminel_id=criminel_id)
        
        succes = 0
        echecs = 0
        
        for photo in photos:
            try:
                # Générer le nouvel encodage
                encodage = self.generer_encodage_facial(photo.image.path)
                
                if encodage:
                    photo.encodage_facial = json.dumps(encodage)
                    photo.save()
                    succes += 1
                else:
                    echecs += 1
                    
            except Exception as e:
                print(f"❌ Erreur pour photo {photo.id}: {e}")
                echecs += 1
        
        return {
            'succes': True,
            'photos_traitees': succes + echecs,
            'encodages_generes': succes,
            'echecs': echecs,
            'temps_execution': time.time() - debut
        }


class BiometrieAuditService:
    """
    Service pour l'audit et l'historique des opérations biométriques
    """
    
    @staticmethod
    def enregistrer_action(type_objet: str,
                          objet_id: int,
                          action: str,
                          criminel: Any,
                          utilisateur: Any = None,
                          description: str = '',
                          donnees_avant: Optional[Dict] = None,
                          donnees_apres: Optional[Dict] = None,
                          request: Any = None) -> None:
        """
        Enregistre une action dans l'historique
        
        Args:
            type_objet: Type d'objet ('photo', 'empreinte', etc.)
            objet_id: ID de l'objet
            action: Action effectuée
            criminel: Instance du criminel
            utilisateur: Utilisateur effectuant l'action
            description: Description de l'action
            donnees_avant: État avant modification
            donnees_apres: État après modification
            request: Request Django pour IP/User-Agent
        """
        from .models import BiometrieHistorique
        
        # Extraire IP et User-Agent si request fourni
        adresse_ip = None
        user_agent = None
        
        if request:
            # Obtenir l'IP (en gérant les proxies)
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                adresse_ip = x_forwarded_for.split(',')[0]
            else:
                adresse_ip = request.META.get('REMOTE_ADDR')
            
            # User Agent
            user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        # Créer l'entrée d'historique
        BiometrieHistorique.objects.create(
            type_objet=type_objet,
            objet_id=objet_id,
            criminel=criminel,
            action=action,
            description=description,
            donnees_avant=donnees_avant,
            donnees_apres=donnees_apres,
            effectue_par=utilisateur,
            adresse_ip=adresse_ip,
            user_agent=user_agent
        )
    
    @staticmethod
    def obtenir_historique(type_objet: Optional[str] = None,
                          objet_id: Optional[int] = None,
                          criminel_id: Optional[int] = None,
                          limite: int = 50):
        """
        Récupère l'historique avec filtres
        
        Args:
            type_objet: Filtrer par type d'objet
            objet_id: Filtrer par ID d'objet
            criminel_id: Filtrer par criminel
            limite: Nombre max de résultats
            
        Returns:
            QuerySet d'historique
        """
        from .models import BiometrieHistorique
        
        queryset = BiometrieHistorique.objects.all()
        
        if type_objet:
            queryset = queryset.filter(type_objet=type_objet)
        
        if objet_id:
            queryset = queryset.filter(objet_id=objet_id)
        
        if criminel_id:
            queryset = queryset.filter(criminel_id=criminel_id)
        
        return queryset[:limite]

