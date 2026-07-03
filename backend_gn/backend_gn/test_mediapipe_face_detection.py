"""
Test de détection de visages avec MediaPipe
Alternative moderne à dlib pour la reconnaissance faciale
"""

import cv2
import mediapipe as mp
import numpy as np
from pathlib import Path

def test_face_detection_image(image_path):
    """
    Teste la détection de visages sur une image
    """
    print(f"\n{'='*60}")
    print("TEST : Détection de visages avec MediaPipe")
    print(f"{'='*60}\n")
    
    # Initialiser MediaPipe Face Detection
    mp_face_detection = mp.solutions.face_detection
    mp_drawing = mp.solutions.drawing_utils
    
    # Charger l'image
    if not Path(image_path).exists():
        print(f"❌ Erreur : Image '{image_path}' introuvable")
        print("Création d'une image de test...")
        # Créer une image de test
        image = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.putText(image, "Image de test", (200, 240), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    else:
        image = cv2.imread(image_path)
        print(f"✅ Image chargée : {image_path}")
    
    # Détecter les visages
    with mp_face_detection.FaceDetection(
        model_selection=1,  # 0 = courte distance, 1 = longue distance
        min_detection_confidence=0.5
    ) as face_detection:
        
        # Convertir en RGB (MediaPipe utilise RGB)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Détecter
        results = face_detection.process(image_rgb)
        
        # Afficher les résultats
        if results.detections:
            print(f"\n✅ {len(results.detections)} visage(s) détecté(s)")
            
            for i, detection in enumerate(results.detections):
                print(f"\n  Visage {i+1}:")
                print(f"    - Score de confiance: {detection.score[0]:.2%}")
                
                # Dessiner les détections
                mp_drawing.draw_detection(image, detection)
        else:
            print("\n⚠️  Aucun visage détecté")
    
    # Sauvegarder le résultat
    output_path = "face_detection_result.jpg"
    cv2.imwrite(output_path, image)
    print(f"\n✅ Résultat sauvegardé : {output_path}")
    
    return len(results.detections) if results.detections else 0


def test_face_mesh_image(image_path):
    """
    Teste la détection des points de repère faciaux (468 points)
    """
    print(f"\n{'='*60}")
    print("TEST : Points de repère faciaux avec MediaPipe")
    print(f"{'='*60}\n")
    
    mp_face_mesh = mp.solutions.face_mesh
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles
    
    # Charger l'image
    if not Path(image_path).exists():
        print(f"❌ Erreur : Image '{image_path}' introuvable")
        return 0
    
    image = cv2.imread(image_path)
    print(f"✅ Image chargée : {image_path}")
    
    with mp_face_mesh.FaceMesh(
        static_image_mode=True,
        max_num_faces=5,
        refine_landmarks=True,
        min_detection_confidence=0.5
    ) as face_mesh:
        
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(image_rgb)
        
        if results.multi_face_landmarks:
            print(f"\n✅ {len(results.multi_face_landmarks)} visage(s) avec landmarks détectés")
            print(f"   Chaque visage a 468 points de repère")
            
            for face_landmarks in results.multi_face_landmarks:
                # Dessiner les points de repère
                mp_drawing.draw_landmarks(
                    image=image,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
                )
                
                # Dessiner les contours
                mp_drawing.draw_landmarks(
                    image=image,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_CONTOURS,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
                )
        else:
            print("\n⚠️  Aucun visage détecté")
    
    # Sauvegarder le résultat
    output_path = "face_mesh_result.jpg"
    cv2.imwrite(output_path, image)
    print(f"\n✅ Résultat sauvegardé : {output_path}")
    
    return len(results.multi_face_landmarks) if results.multi_face_landmarks else 0


def test_webcam_realtime():
    """
    Test de détection en temps réel via webcam (optionnel)
    Appuyez sur 'q' pour quitter
    """
    print(f"\n{'='*60}")
    print("TEST : Détection en temps réel (Webcam)")
    print(f"{'='*60}\n")
    print("Appuyez sur 'q' pour quitter\n")
    
    mp_face_detection = mp.solutions.face_detection
    mp_drawing = mp.solutions.drawing_utils
    
    # Ouvrir la webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Impossible d'ouvrir la webcam")
        return
    
    print("✅ Webcam ouverte - Détection en cours...")
    
    with mp_face_detection.FaceDetection(
        model_selection=0,
        min_detection_confidence=0.5
    ) as face_detection:
        
        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                break
            
            # Convertir en RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Détecter les visages
            results = face_detection.process(frame_rgb)
            
            # Dessiner les détections
            if results.detections:
                for detection in results.detections:
                    mp_drawing.draw_detection(frame, detection)
                
                # Afficher le nombre de visages
                cv2.putText(frame, f"{len(results.detections)} visage(s)", 
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, 
                           (0, 255, 0), 2)
            
            # Afficher le frame
            cv2.imshow('MediaPipe Face Detection', frame)
            
            # Quitter avec 'q'
            if cv2.waitKey(5) & 0xFF == ord('q'):
                break
    
    cap.release()
    cv2.destroyAllWindows()
    print("\n✅ Test webcam terminé")


def main():
    """
    Programme principal
    """
    print("\n" + "="*60)
    print("  TEST MEDIAPIPE - Reconnaissance Faciale")
    print("  Alternative moderne à dlib")
    print("="*60)
    
    # Test 1 : Détection de visages
    # Remplacez par le chemin vers votre image
    test_image = "test_face.jpg"
    
    print("\n📸 Vous pouvez tester avec votre propre image :")
    print(f"   Placez une image nommée '{test_image}' dans ce dossier")
    print("   ou modifiez la variable 'test_image' dans le code\n")
    
    faces_detected = test_face_detection_image(test_image)
    
    # Test 2 : Points de repère faciaux
    if faces_detected > 0:
        landmarks_detected = test_face_mesh_image(test_image)
    
    # Test 3 : Webcam (optionnel - commentez si pas de webcam)
    print("\n" + "="*60)
    choice = input("\nVoulez-vous tester avec la webcam ? (o/n) : ").lower()
    if choice == 'o':
        test_webcam_realtime()
    
    print("\n" + "="*60)
    print("✅ Tests terminés !")
    print("="*60 + "\n")
    
    print("📚 Documentation MediaPipe :")
    print("   https://google.github.io/mediapipe/solutions/face_detection")
    print("   https://google.github.io/mediapipe/solutions/face_mesh\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interruption par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur : {e}")
        import traceback
        traceback.print_exc()

