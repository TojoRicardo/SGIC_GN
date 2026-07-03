"""
Reconnaissance Faciale avec Horodatage (Timestamp) Complet
Interface professionnelle avec timestamp visible
"""

import face_recognition
import cv2
import numpy as np
from datetime import datetime
import os


class ReconnaissanceFacialeTimestamp:
    """
    Système de reconnaissance faciale avec horodatage détaillé
    """
    
    def __init__(self):
        self.tolerance = 0.6
        self.model = "hog"
    
    def analyser_avec_timestamp_complet(self, image_path, nom_sortie="resultat_timestamp.jpg"):
        """
        Analyse avec timestamp complet en haut et en bas de l'image
        """
        # Charger l'image
        image = face_recognition.load_image_file(image_path)
        image_cv = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        # Obtenir toutes les informations temporelles
        now = datetime.now()
        timestamp_complet = now.strftime("%d/%m/%Y %H:%M:%S")
        date_complete = now.strftime("%A %d %B %Y")
        heure_complete = now.strftime("%H:%M:%S")
        jour_semaine = self._get_jour_francais(now.strftime("%A"))
        mois_francais = self._get_mois_francais(now.strftime("%B"))
        
        # Détecter les visages
        face_locations = face_recognition.face_locations(image, model=self.model)
        face_encodings = face_recognition.face_encodings(image, face_locations)
        face_landmarks = face_recognition.face_landmarks(image)
        
        # Créer une nouvelle image avec espace pour header et footer
        header_height = 120
        footer_height = 100
        new_height = image_cv.shape[0] + header_height + footer_height
        new_width = image_cv.shape[1]
        
        # Canvas avec header et footer
        canvas = np.zeros((new_height, new_width, 3), dtype=np.uint8)
        canvas[:] = (30, 30, 30)  # Fond gris foncé
        
        # ========== HEADER (EN-TÊTE) ==========
        # Fond du header (bleu foncé)
        cv2.rectangle(canvas, (0, 0), (new_width, header_height), (80, 50, 20), -1)
        
        # Titre principal
        cv2.putText(canvas, "SYSTEME DE RECONNAISSANCE FACIALE",
                   (20, 35), cv2.FONT_HERSHEY_BOLD, 1.0, (255, 255, 255), 2)
        
        cv2.putText(canvas, "GENDARMERIE NATIONALE",
                   (20, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
        
        # TIMESTAMP PRINCIPAL (en haut à droite)
        timestamp_x = new_width - 400
        cv2.putText(canvas, f"DATE: {jour_semaine} {now.day} {mois_francais} {now.year}",
                   (timestamp_x, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        cv2.putText(canvas, f"HEURE: {heure_complete}",
                   (timestamp_x, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Ligne séparatrice
        cv2.line(canvas, (0, header_height - 5), (new_width, header_height - 5), (0, 255, 255), 3)
        
        # Coller l'image originale
        canvas[header_height:header_height + image_cv.shape[0], :] = image_cv
        
        # Annoter les visages
        resultats_visages = []
        for i, (face_location, face_encoding) in enumerate(zip(face_locations, face_encodings)):
            top, right, bottom, left = face_location
            
            # Ajuster les positions pour le header
            top += header_height
            bottom += header_height
            
            # Rectangle principal (vert épais)
            cv2.rectangle(canvas, (left, top), (right, bottom), (0, 255, 0), 3)
            
            # Numéro du visage avec fond
            label = f"VISAGE #{i+1}"
            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_BOLD, 0.8, 2)[0]
            cv2.rectangle(canvas,
                         (left, top - 40),
                         (left + label_size[0] + 20, top),
                         (0, 200, 0), -1)
            
            cv2.putText(canvas, label,
                       (left + 10, top - 12),
                       cv2.FONT_HERSHEY_BOLD, 0.8, (255, 255, 255), 2)
            
            # Dessiner landmarks
            if i < len(face_landmarks):
                self._dessiner_landmarks_ameliore(canvas, face_landmarks[i], header_height)
            
            # Calculer qualité
            face_region = image_cv[face_location[0]:face_location[2], face_location[3]:face_location[1]]
            qualite = self._calculer_qualite(face_region)
            
            # Panneau d'informations à droite du visage
            info_x = right + 15
            info_y = top + 30
            
            # Dimensions
            largeur = right - left
            hauteur = bottom - top
            
            cv2.putText(canvas, f"Dim: {largeur}x{hauteur}px",
                       (info_x, info_y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            cv2.putText(canvas, f"Qualite: {qualite}%",
                       (info_x, info_y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Indicateur de conformité
            conf_color = (0, 255, 0) if qualite >= 60 else (0, 0, 255)
            conf_text = "CONFORME" if qualite >= 60 else "NON CONFORME"
            cv2.putText(canvas, conf_text,
                       (info_x, info_y + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, conf_color, 2)
            
            # Timestamp de détection pour ce visage
            cv2.putText(canvas, f"Detect: {heure_complete}",
                       (info_x, info_y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            
            resultats_visages.append({
                'numero': i + 1,
                'qualite': qualite,
                'dimensions': f"{largeur}x{hauteur}",
                'timestamp_detection': timestamp_complet
            })
        
        # ========== FOOTER (PIED DE PAGE) ==========
        footer_y = header_height + image_cv.shape[0]
        
        # Fond du footer (bleu foncé)
        cv2.rectangle(canvas, (0, footer_y), (new_width, new_height), (80, 50, 20), -1)
        
        # Ligne séparatrice
        cv2.line(canvas, (0, footer_y + 5), (new_width, footer_y + 5), (0, 255, 255), 3)
        
        # Informations résumées
        cv2.putText(canvas, f"ANALYSE COMPLETE",
                   (20, footer_y + 35), cv2.FONT_HERSHEY_BOLD, 0.9, (255, 255, 255), 2)
        
        cv2.putText(canvas, f"Visages detectes: {len(face_locations)}",
                   (20, footer_y + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Timestamp complet en bas à droite
        footer_timestamp_x = new_width - 500
        cv2.putText(canvas, f"Timestamp: {timestamp_complet}",
                   (footer_timestamp_x, footer_y + 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        cv2.putText(canvas, f"Operateur: SYSTEME_AUTO",
                   (footer_timestamp_x, footer_y + 65), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        # Sauvegarder
        cv2.imwrite(nom_sortie, canvas)
        
        return {
            'nombre_visages': len(face_locations),
            'timestamp': timestamp_complet,
            'date': date_complete,
            'heure': heure_complete,
            'visages': resultats_visages,
            'image_resultat': nom_sortie
        }
    
    def surveillance_avec_timestamp(self, image_path, nom_sortie="surveillance_timestamp.jpg"):
        """
        Style surveillance avec timestamp en temps réel
        """
        image = face_recognition.load_image_file(image_path)
        image_cv = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        # Timestamp
        now = datetime.now()
        timestamp = now.strftime("%d/%m/%Y %H:%M:%S.%f")[:-3]  # Avec millisecondes
        date_fr = now.strftime("%A %d %B %Y")
        jour_fr = self._get_jour_francais(now.strftime("%A"))
        mois_fr = self._get_mois_francais(now.strftime("%B"))
        
        # Header surveillance
        header_height = 150
        canvas = np.zeros((image_cv.shape[0] + header_height, image_cv.shape[1], 3), dtype=np.uint8)
        
        # Fond header (noir avec transparence)
        canvas[:header_height, :] = (20, 20, 20)
        
        # Ligne rouge de séparation style surveillance
        cv2.line(canvas, (0, header_height - 2), (canvas.shape[1], header_height - 2), (0, 0, 255), 4)
        
        # Titre principal
        cv2.putText(canvas, "[ SURVEILLANCE ACTIVE ]",
                   (20, 40), cv2.FONT_HERSHEY_BOLD, 1.2, (0, 0, 255), 3)
        
        # Date et heure en gros (style digital)
        cv2.putText(canvas, f"{jour_fr} {now.day} {mois_fr} {now.year}",
                   (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2)
        
        cv2.putText(canvas, f"{now.strftime('%H:%M:%S')}",
                   (20, 125), cv2.FONT_HERSHEY_BOLD, 1.5, (0, 255, 0), 3)
        
        # Statut en haut à droite
        status_x = canvas.shape[1] - 300
        cv2.putText(canvas, "STATUT: ACTIF",
                   (status_x, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        cv2.putText(canvas, "MODE: TEMPS REEL",
                   (status_x, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Indicateur REC (enregistrement)
        cv2.circle(canvas, (status_x + 20, 110), 10, (0, 0, 255), -1)
        cv2.putText(canvas, "REC",
                   (status_x + 40, 118), cv2.FONT_HERSHEY_BOLD, 0.8, (0, 0, 255), 2)
        
        # Coller l'image
        canvas[header_height:, :] = image_cv
        
        # Détecter visages
        face_locations = face_recognition.face_locations(image)
        
        for i, (top, right, bottom, left) in enumerate(face_locations):
            # Ajuster pour header
            top += header_height
            bottom += header_height
            
            # Rectangle style scan
            cv2.rectangle(canvas, (left, top), (right, bottom), (0, 255, 0), 2)
            
            # Coins style radar
            corner_size = 25
            thickness = 4
            
            # Coin haut-gauche
            cv2.line(canvas, (left, top), (left + corner_size, top), (0, 255, 0), thickness)
            cv2.line(canvas, (left, top), (left, top + corner_size), (0, 255, 0), thickness)
            
            # Coin haut-droit
            cv2.line(canvas, (right, top), (right - corner_size, top), (0, 255, 0), thickness)
            cv2.line(canvas, (right, top), (right, top + corner_size), (0, 255, 0), thickness)
            
            # Coin bas-gauche
            cv2.line(canvas, (left, bottom), (left + corner_size, bottom), (0, 255, 0), thickness)
            cv2.line(canvas, (left, bottom), (left, bottom - corner_size), (0, 255, 0), thickness)
            
            # Coin bas-droit
            cv2.line(canvas, (right, bottom), (right - corner_size, bottom), (0, 255, 0), thickness)
            cv2.line(canvas, (right, bottom), (right, bottom - corner_size), (0, 255, 0), thickness)
            
            # ID sujet avec timestamp
            cv2.putText(canvas, f"SUJET #{i+1:03d}",
                       (left, top - 35), cv2.FONT_HERSHEY_BOLD, 0.8, (0, 255, 0), 2)
            
            cv2.putText(canvas, f"T: {now.strftime('%H:%M:%S')}",
                       (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
            
            # Croix centrale
            center_x = (left + right) // 2
            center_y = (top + bottom) // 2
            cv2.drawMarker(canvas, (center_x, center_y), (0, 255, 0), cv2.MARKER_CROSS, 30, 2)
        
        # Footer avec timestamp
        footer_height = 80
        final_canvas = np.zeros((canvas.shape[0] + footer_height, canvas.shape[1], 3), dtype=np.uint8)
        final_canvas[:canvas.shape[0], :] = canvas
        final_canvas[canvas.shape[0]:, :] = (20, 20, 20)
        
        # Ligne rouge
        cv2.line(final_canvas, (0, canvas.shape[0]), (canvas.shape[1], canvas.shape[0]), (0, 0, 255), 4)
        
        footer_y = canvas.shape[0] + 40
        cv2.putText(final_canvas, f"DETECTES: {len(face_locations)} | TIMESTAMP: {timestamp}",
                   (20, footer_y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        
        cv2.imwrite(nom_sortie, final_canvas)
        
        return {
            'nombre_visages': len(face_locations),
            'timestamp': timestamp,
            'mode': 'surveillance',
            'image_resultat': nom_sortie
        }
    
    def comparaison_avec_timestamp(self, image1_path, image2_path, nom_sortie="comparaison_timestamp.jpg"):
        """
        Comparaison avec timestamp et informations détaillées
        """
        # Charger images
        img1 = face_recognition.load_image_file(image1_path)
        img2 = face_recognition.load_image_file(image2_path)
        
        img1_cv = cv2.cvtColor(img1, cv2.COLOR_RGB2BGR)
        img2_cv = cv2.cvtColor(img2, cv2.COLOR_RGB2BGR)
        
        # Timestamp
        now = datetime.now()
        timestamp = now.strftime("%d/%m/%Y %H:%M:%S")
        
        # Redimensionner
        height = max(img1_cv.shape[0], img2_cv.shape[0])
        img1_cv = self._redimensionner(img1_cv, hauteur_cible=height)
        img2_cv = self._redimensionner(img2_cv, hauteur_cible=height)
        
        # Encoder
        enc1 = face_recognition.face_encodings(img1)
        enc2 = face_recognition.face_encodings(img2)
        
        if not enc1 or not enc2:
            return {'erreur': 'Visage non détecté'}
        
        # Comparer
        distance = face_recognition.face_distance([enc1[0]], enc2[0])[0]
        confiance = (1 - distance) * 100
        correspondance = distance < self.tolerance
        
        # Créer canvas avec header et footer
        header_height = 100
        footer_height = 120
        centre_largeur = 350
        
        total_height = height + header_height + footer_height
        total_width = img1_cv.shape[1] + centre_largeur + img2_cv.shape[1]
        
        canvas = np.zeros((total_height, total_width, 3), dtype=np.uint8)
        canvas[:] = (30, 30, 30)
        
        # HEADER
        cv2.rectangle(canvas, (0, 0), (total_width, header_height), (80, 50, 20), -1)
        
        cv2.putText(canvas, "COMPARAISON FACIALE - ANALYSE BIOMETRIQUE",
                   (50, 45), cv2.FONT_HERSHEY_BOLD, 1.0, (255, 255, 255), 2)
        
        cv2.putText(canvas, f"Timestamp: {timestamp}",
                   (50, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        
        # Images
        canvas[header_height:header_height + height, :img1_cv.shape[1]] = img1_cv
        canvas[header_height:header_height + height, img1_cv.shape[1] + centre_largeur:] = img2_cv
        
        # Zone centrale
        centre_x = img1_cv.shape[1] + 30
        centre_y = header_height + (height // 2)
        
        # Flèches
        cv2.arrowedLine(canvas,
                       (img1_cv.shape[1] - 30, centre_y),
                       (centre_x - 10, centre_y),
                       (255, 255, 255), 3)
        
        cv2.arrowedLine(canvas,
                       (centre_x + 290, centre_y),
                       (img1_cv.shape[1] + centre_largeur + 30, centre_y),
                       (255, 255, 255), 3)
        
        # Résultat
        couleur = (0, 255, 0) if correspondance else (0, 0, 255)
        texte = "MATCH POSITIF" if correspondance else "PAS DE MATCH"
        
        cv2.rectangle(canvas,
                     (centre_x, centre_y - 100),
                     (centre_x + 290, centre_y + 100),
                     couleur, 4)
        
        cv2.putText(canvas, texte,
                   (centre_x + 30, centre_y - 40),
                   cv2.FONT_HERSHEY_BOLD, 1.0, couleur, 3)
        
        cv2.putText(canvas, f"{confiance:.1f}%",
                   (centre_x + 80, centre_y + 10),
                   cv2.FONT_HERSHEY_BOLD, 1.5, (255, 255, 255), 3)
        
        cv2.putText(canvas, f"Distance: {distance:.4f}",
                   (centre_x + 50, centre_y + 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
        
        # FOOTER
        footer_y = header_height + height
        cv2.rectangle(canvas, (0, footer_y), (total_width, total_height), (80, 50, 20), -1)
        
        cv2.line(canvas, (0, footer_y), (total_width, footer_y), (0, 255, 255), 3)
        
        cv2.putText(canvas, "RAPPORT D'ANALYSE",
                   (50, footer_y + 40), cv2.FONT_HERSHEY_BOLD, 0.9, (255, 255, 255), 2)
        
        interpretation = ""
        if confiance >= 70:
            interpretation = "Forte probabilite - Meme personne"
        elif confiance >= 50:
            interpretation = "Ressemblance possible - Verification requise"
        else:
            interpretation = "Faible similarite - Personnes differentes"
        
        cv2.putText(canvas, interpretation,
                   (50, footer_y + 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        cv2.putText(canvas, f"Analyse effectuee le: {timestamp}",
                   (total_width - 500, footer_y + 105), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        cv2.imwrite(nom_sortie, canvas)
        
        return {
            'correspondance': correspondance,
            'confiance': round(confiance, 2),
            'distance': round(distance, 4),
            'timestamp': timestamp,
            'image_resultat': nom_sortie
        }
    
    def _calculer_qualite(self, face_region):
        """Calcule un score de qualité"""
        try:
            gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
            laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            if laplacian_var < 100:
                return 40
            elif laplacian_var < 300:
                return 65
            elif laplacian_var < 500:
                return 85
            else:
                return 95
        except:
            return 50
    
    def _dessiner_landmarks_ameliore(self, image, landmarks, offset_y):
        """Dessine les points faciaux"""
        for feature, points in landmarks.items():
            for point in points:
                cv2.circle(image, (point[0], point[1] + offset_y), 2, (0, 255, 255), -1)
    
    def _redimensionner(self, image, hauteur_cible):
        """Redimensionne une image"""
        ratio = hauteur_cible / image.shape[0]
        nouvelle_largeur = int(image.shape[1] * ratio)
        return cv2.resize(image, (nouvelle_largeur, hauteur_cible))
    
    def _get_jour_francais(self, jour_anglais):
        """Convertit jour anglais en français"""
        jours = {
            'Monday': 'Lundi', 'Tuesday': 'Mardi', 'Wednesday': 'Mercredi',
            'Thursday': 'Jeudi', 'Friday': 'Vendredi', 'Saturday': 'Samedi', 'Sunday': 'Dimanche'
        }
        return jours.get(jour_anglais, jour_anglais)
    
    def _get_mois_francais(self, mois_anglais):
        """Convertit mois anglais en français"""
        mois = {
            'January': 'Janvier', 'February': 'Février', 'March': 'Mars', 'April': 'Avril',
            'May': 'Mai', 'June': 'Juin', 'July': 'Juillet', 'August': 'Août',
            'September': 'Septembre', 'October': 'Octobre', 'November': 'Novembre', 'December': 'Décembre'
        }
        return mois.get(mois_anglais, mois_anglais)


# ============ DÉMONSTRATION ============

if __name__ == "__main__":
    rf = ReconnaissanceFacialeTimestamp()
    
    print("\n" + "⏰" * 30)
    print("RECONNAISSANCE FACIALE AVEC HORODATAGE (TIMESTAMP)")
    print("⏰" * 30 + "\n")
    
    print("📝 3 formats avec timestamp disponibles :")
    print("   1. Analyse complète avec timestamp")
    print("   2. Surveillance temps réel")
    print("   3. Comparaison avec rapport horodaté")
    
    print("\n💡 Utilisation :")
    print("   python demo_timestamp.py photo.jpg")
    print("\n✅ Les images incluront timestamp en haut et en bas")

