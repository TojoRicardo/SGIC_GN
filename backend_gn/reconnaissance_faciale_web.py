"""
Interface Web de Reconnaissance Faciale
Avec annotations visuelles et résultats détaillés
"""

import face_recognition
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os


class ReconnaissanceFacialeWeb:
    """
    Système de reconnaissance faciale avec sortie visuelle annotée
    Format professionnel pour affichage web
    """
    
    def __init__(self):
        self.tolerance = 0.6
        self.model = "hog"
    
    def analyser_avec_annotations(self, image_path, nom_sortie="resultat_annote.jpg"):
        """
        Analyse une image et génère une version annotée avec rectangles et infos
        
        Returns:
            dict: Résultats détaillés + chemin image annotée
        """
        # Charger l'image
        image = face_recognition.load_image_file(image_path)
        image_cv = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        # Détecter les visages
        face_locations = face_recognition.face_locations(image, model=self.model)
        face_encodings = face_recognition.face_encodings(image, face_locations)
        face_landmarks = face_recognition.face_landmarks(image)
        
        resultats = {
            'nombre_visages': len(face_locations),
            'visages': [],
            'image_annotee': nom_sortie,
            'timestamp': self._get_timestamp()
        }
        
        # Annoter chaque visage
        for i, (face_location, face_encoding) in enumerate(zip(face_locations, face_encodings)):
            top, right, bottom, left = face_location
            
            # Calculer la taille et la qualité
            largeur = right - left
            hauteur = bottom - top
            surface = largeur * hauteur
            
            # Score de qualité (basé sur la taille et la netteté)
            qualite = self._calculer_qualite(image_cv[top:bottom, left:right])
            
            # Dessiner le rectangle principal (vert)
            cv2.rectangle(image_cv, (left, top), (right, bottom), (0, 255, 0), 3)
            
            # Dessiner les landmarks (points faciaux)
            if i < len(face_landmarks):
                self._dessiner_landmarks(image_cv, face_landmarks[i], (0, 255, 255))
            
            # Zone pour les informations
            info_height = 120
            info_top = max(0, top - info_height)
            cv2.rectangle(image_cv, 
                         (left, info_top), 
                         (right + 200, top), 
                         (0, 100, 0), 
                         -1)
            
            # Texte des informations
            font = cv2.FONT_HERSHEY_SIMPLEX
            y_offset = info_top + 20
            
            cv2.putText(image_cv, f"VISAGE #{i+1}", 
                       (left + 5, y_offset), font, 0.6, (255, 255, 255), 2)
            
            cv2.putText(image_cv, f"Dimension: {largeur}x{hauteur}px", 
                       (left + 5, y_offset + 25), font, 0.5, (255, 255, 255), 1)
            
            cv2.putText(image_cv, f"Qualite: {qualite}%", 
                       (left + 5, y_offset + 50), font, 0.5, (255, 255, 255), 1)
            
            # Indicateur de qualité (couleur)
            color_qualite = (0, 255, 0) if qualite >= 70 else (0, 165, 255) if qualite >= 50 else (0, 0, 255)
            cv2.circle(image_cv, (left + 10, y_offset + 65), 8, color_qualite, -1)
            
            cv2.putText(image_cv, "CONFORME" if qualite >= 60 else "NON CONFORME", 
                       (left + 25, y_offset + 72), font, 0.45, (255, 255, 255), 1)
            
            # Ajouter au résultat
            resultats['visages'].append({
                'numero': i + 1,
                'position': {'top': top, 'right': right, 'bottom': bottom, 'left': left},
                'dimensions': {'largeur': largeur, 'hauteur': hauteur, 'surface': surface},
                'qualite': qualite,
                'conforme': qualite >= 60,
                'encodage': face_encoding.tolist()[:5]  # Premiers 5 éléments seulement
            })
        
        # Ajouter un bandeau d'informations en bas
        self._ajouter_bandeau_info(image_cv, resultats)
        
        # Sauvegarder l'image annotée
        cv2.imwrite(nom_sortie, image_cv)
        
        return resultats
    
    def comparer_deux_visages_visuel(self, image1_path, image2_path, nom_sortie="comparaison.jpg"):
        """
        Compare deux visages et génère une image visuelle avec résultats
        """
        # Charger les images
        img1 = face_recognition.load_image_file(image1_path)
        img2 = face_recognition.load_image_file(image2_path)
        
        img1_cv = cv2.cvtColor(img1, cv2.COLOR_RGB2BGR)
        img2_cv = cv2.cvtColor(img2, cv2.COLOR_RGB2BGR)
        
        # Redimensionner pour avoir la même hauteur
        height = max(img1_cv.shape[0], img2_cv.shape[0])
        img1_cv = self._redimensionner(img1_cv, hauteur_cible=height)
        img2_cv = self._redimensionner(img2_cv, hauteur_cible=height)
        
        # Détecter et encoder
        enc1 = face_recognition.face_encodings(img1)
        enc2 = face_recognition.face_encodings(img2)
        
        if not enc1 or not enc2:
            return {'erreur': 'Visage non détecté dans une ou les deux images'}
        
        # Comparer
        distance = face_recognition.face_distance([enc1[0]], enc2[0])[0]
        confiance = (1 - distance) * 100
        correspondance = distance < self.tolerance
        
        # Créer l'image de comparaison
        # Zone centrale pour le résultat
        centre_largeur = 300
        canvas = np.zeros((height, img1_cv.shape[1] + centre_largeur + img2_cv.shape[1], 3), dtype=np.uint8)
        canvas[:] = (40, 40, 40)  # Fond gris foncé
        
        # Coller les images
        canvas[:, :img1_cv.shape[1]] = img1_cv
        canvas[:, img1_cv.shape[1] + centre_largeur:] = img2_cv
        
        # Zone centrale avec résultats
        centre_x = img1_cv.shape[1] + 20
        centre_y = height // 2
        
        # Titre
        cv2.putText(canvas, "COMPARAISON", 
                   (centre_x, 50), cv2.FONT_HERSHEY_BOLD, 0.8, (255, 255, 255), 2)
        
        # Flèche de connexion
        cv2.arrowedLine(canvas, 
                       (img1_cv.shape[1] - 50, centre_y),
                       (centre_x - 20, centre_y),
                       (255, 255, 255), 3)
        
        cv2.arrowedLine(canvas,
                       (centre_x + 250, centre_y),
                       (img1_cv.shape[1] + centre_largeur + 50, centre_y),
                       (255, 255, 255), 3)
        
        # Résultat principal
        couleur_resultat = (0, 255, 0) if correspondance else (0, 0, 255)
        texte_resultat = "MATCH!" if correspondance else "PAS DE MATCH"
        
        cv2.rectangle(canvas,
                     (centre_x, centre_y - 80),
                     (centre_x + 260, centre_y + 80),
                     couleur_resultat, 3)
        
        cv2.putText(canvas, texte_resultat,
                   (centre_x + 30, centre_y - 30),
                   cv2.FONT_HERSHEY_BOLD, 1.2, couleur_resultat, 3)
        
        # Détails
        cv2.putText(canvas, f"Confiance: {confiance:.1f}%",
                   (centre_x + 30, centre_y + 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        cv2.putText(canvas, f"Distance: {distance:.4f}",
                   (centre_x + 30, centre_y + 45),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
        
        # Barre de confiance
        barre_y = centre_y + 80
        cv2.rectangle(canvas, (centre_x, barre_y + 20), (centre_x + 260, barre_y + 40), (100, 100, 100), -1)
        barre_largeur = int(260 * (confiance / 100))
        cv2.rectangle(canvas, (centre_x, barre_y + 20), (centre_x + barre_largeur, barre_y + 40), couleur_resultat, -1)
        
        cv2.putText(canvas, "0%", (centre_x - 30, barre_y + 37), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        cv2.putText(canvas, "100%", (centre_x + 265, barre_y + 37), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Sauvegarder
        cv2.imwrite(nom_sortie, canvas)
        
        return {
            'correspondance': correspondance,
            'confiance': round(confiance, 2),
            'distance': round(distance, 4),
            'image_resultat': nom_sortie
        }
    
    def detection_multiple_style_surveillance(self, image_path, nom_sortie="surveillance.jpg"):
        """
        Style surveillance avec tracking de plusieurs visages
        """
        image = face_recognition.load_image_file(image_path)
        image_cv = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        # Ajouter un overlay sombre
        overlay = image_cv.copy()
        cv2.rectangle(overlay, (0, 0), (image_cv.shape[1], 100), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, image_cv, 0.3, 0, image_cv)
        
        # En-tête style surveillance
        cv2.putText(image_cv, "SYSTEME DE RECONNAISSANCE FACIALE - GENDARMERIE NATIONALE",
                   (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        cv2.putText(image_cv, f"TIMESTAMP: {self._get_timestamp()}",
                   (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Détecter les visages
        face_locations = face_recognition.face_locations(image)
        
        # Annoter chaque visage style surveillance
        for i, (top, right, bottom, left) in enumerate(face_locations):
            # Rectangle style scan
            cv2.rectangle(image_cv, (left, top), (right, bottom), (0, 255, 0), 2)
            
            # Coins marqués
            corner_size = 20
            cv2.line(image_cv, (left, top), (left + corner_size, top), (0, 255, 0), 4)
            cv2.line(image_cv, (left, top), (left, top + corner_size), (0, 255, 0), 4)
            
            cv2.line(image_cv, (right, top), (right - corner_size, top), (0, 255, 0), 4)
            cv2.line(image_cv, (right, top), (right, top + corner_size), (0, 255, 0), 4)
            
            cv2.line(image_cv, (left, bottom), (left + corner_size, bottom), (0, 255, 0), 4)
            cv2.line(image_cv, (left, bottom), (left, bottom - corner_size), (0, 255, 0), 4)
            
            cv2.line(image_cv, (right, bottom), (right - corner_size, bottom), (0, 255, 0), 4)
            cv2.line(image_cv, (right, bottom), (right, bottom - corner_size), (0, 255, 0), 4)
            
            # ID du sujet
            cv2.putText(image_cv, f"SUJET #{i+1:03d}",
                       (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Croix centrale
            center_x = (left + right) // 2
            center_y = (top + bottom) // 2
            cv2.drawMarker(image_cv, (center_x, center_y), (0, 255, 0), cv2.MARKER_CROSS, 20, 2)
        
        # Panneau d'informations
        info_panel_height = 150
        info_panel = np.zeros((info_panel_height, image_cv.shape[1], 3), dtype=np.uint8)
        info_panel[:] = (30, 30, 30)
        
        cv2.putText(info_panel, f"VISAGES DETECTES: {len(face_locations)}",
                   (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        
        cv2.putText(info_panel, f"STATUT: {'ACTIF' if len(face_locations) > 0 else 'AUCUNE DETECTION'}",
                   (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        cv2.putText(info_panel, "MODE: SURVEILLANCE TEMPS REEL",
                   (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
        
        # Combiner
        result = np.vstack([image_cv, info_panel])
        
        cv2.imwrite(nom_sortie, result)
        
        return {
            'nombre_visages': len(face_locations),
            'image_resultat': nom_sortie,
            'mode': 'surveillance'
        }
    
    def _calculer_qualite(self, face_region):
        """Calcule un score de qualité pour une région de visage"""
        # Calculer la netteté (variance du Laplacien)
        gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Score basé sur la netteté
        if laplacian_var < 100:
            return 40  # Flou
        elif laplacian_var < 300:
            return 60  # Moyen
        elif laplacian_var < 500:
            return 80  # Bon
        else:
            return 95  # Excellent
    
    def _dessiner_landmarks(self, image, landmarks, color):
        """Dessine les points faciaux (yeux, nez, bouche)"""
        for feature in landmarks.values():
            for point in feature:
                cv2.circle(image, point, 2, color, -1)
    
    def _ajouter_bandeau_info(self, image, resultats):
        """Ajoute un bandeau d'informations en bas de l'image"""
        bandeau_height = 80
        y_start = image.shape[0] - bandeau_height
        
        cv2.rectangle(image, (0, y_start), (image.shape[1], image.shape[0]), (0, 50, 0), -1)
        
        cv2.putText(image, f"ANALYSE COMPLETE - {resultats['nombre_visages']} visage(s) detecte(s)",
                   (20, y_start + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.putText(image, f"Timestamp: {resultats['timestamp']}",
                   (20, y_start + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    
    def _redimensionner(self, image, hauteur_cible):
        """Redimensionne une image à une hauteur cible"""
        ratio = hauteur_cible / image.shape[0]
        nouvelle_largeur = int(image.shape[1] * ratio)
        return cv2.resize(image, (nouvelle_largeur, hauteur_cible))
    
    def _get_timestamp(self):
        """Retourne un timestamp formaté"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ============ EXEMPLES D'UTILISATION ============

if __name__ == "__main__":
    rf = ReconnaissanceFacialeWeb()
    
    print("🔍 Système de Reconnaissance Faciale - Formats Visuels")
    print("=" * 60)
    
    # Exemple 1 : Analyse avec annotations
    print("\n1️⃣  Analyse détaillée avec annotations...")
    # resultats = rf.analyser_avec_annotations("photo.jpg", "resultat_annote.jpg")
    # print(f"   ✅ {resultats['nombre_visages']} visage(s) détecté(s)")
    
    # Exemple 2 : Comparaison visuelle
    print("\n2️⃣  Comparaison de deux visages...")
    # resultats = rf.comparer_deux_visages_visuel("photo1.jpg", "photo2.jpg", "comparaison.jpg")
    # print(f"   ✅ Correspondance: {resultats['correspondance']}, Confiance: {resultats['confiance']}%")
    
    # Exemple 3 : Style surveillance
    print("\n3️⃣  Détection style surveillance...")
    # resultats = rf.detection_multiple_style_surveillance("photo.jpg", "surveillance.jpg")
    # print(f"   ✅ {resultats['nombre_visages']} sujet(s) identifié(s)")
    
    print("\n" + "=" * 60)
    print("📝 Décommentez les exemples et ajoutez vos photos pour tester !")

