#!/usr/bin/env python
"""
Script de vérification des photos biométriques
Utilisez : python verifier_photos.py
"""

import os
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from Biometrie.models import BiometriePhoto
from Criminel.models import CriminalFicheCriminelle

def verifier_photos_biometriques():
    print("\n" + "="*70)
    print("🔍 VÉRIFICATION DES PHOTOS BIOMÉTRIQUES")
    print("="*70 + "\n")
    
    # Vérifier le nombre total de criminels
    total_criminels = CriminalFicheCriminelle.objects.count()
    print(f"Total de criminels dans la base : {total_criminels}")
    
    # Vérifier le nombre total de photos
    total_photos = BiometriePhoto.objects.count()
    print(f"📸 Total de photos biométriques : {total_photos}")
    
    if total_photos == 0:
        print("\n ATTENTION : Aucune photo biométrique trouvée !")
        print("   → Vous devez uploader des photos pour voir la section dans le PDF\n")
        return
    
    print("\n" + "-"*70)
    print("DÉTAIL PAR CRIMINEL")
    print("-"*70 + "\n")
    
    # Liste des 5 derniers criminels avec leurs photos
    criminels = CriminalFicheCriminelle.objects.all().order_by('-date_enregistrement')[:5]
    
    for criminel in criminels:
        print(f"\n👤 {criminel.nom} {criminel.prenom} (ID: {criminel.id})")
        
        photos = BiometriePhoto.objects.filter(criminel=criminel)
        
        if photos.exists():
            print(f" {photos.count()} photo(s) trouvée(s) :")
            
            # Vérifier les 3 photos principales
            photo_face = photos.filter(type_photo='face').first()
            photo_gauche = photos.filter(type_photo='profil_gauche').first()
            photo_droite = photos.filter(type_photo='profil_droit').first()
            
            if photo_face:
                print(f"      • Face : ✓ (Qualité: {photo_face.qualite}%)")
            else:
                print(f"      • Face : ✗ MANQUANTE")
            
            if photo_gauche:
                print(f"      • Profil gauche : ✓ (Qualité: {photo_gauche.qualite}%)")
            else:
                print(f"      • Profil gauche : ✗ MANQUANTE")
            
            if photo_droite:
                print(f"      • Profil droit : ✓ (Qualité: {photo_droite.qualite}%)")
            else:
                print(f"      • Profil droit : ✗ MANQUANTE")
            
            # Compter les photos complètes
            nb_photos_principales = sum([
                1 for p in [photo_face, photo_gauche, photo_droite] if p is not None
            ])
            
            if nb_photos_principales == 3:
                print(f"Profil COMPLET (3/3 photos)")
            elif nb_photos_principales >= 2:
                print(f"Profil PARTIEL ({nb_photos_principales}/3 photos)")
            else:
                print(f"Profil INCOMPLET ({nb_photos_principales}/3 photos)")
        else:
            print("Aucune photo biométrique")
    
    print("\n" + "="*70)
    print("💡 RECOMMANDATIONS")
    print("="*70)
    
    if total_photos > 0:
        print("\n Vous avez des photos biométriques !")
        print("   → Si le PDF ne les affiche pas, vérifiez :")
        print("      1. Avez-vous redémarré le serveur Django ?")
        print("      2. Téléchargez-vous le bon PDF (Fiche Complète) ?")
        print("      3. Supprimez les anciens PDF de vos Téléchargements")
        print("      4. Testez en navigation privée (Ctrl+Shift+N)")
    else:
        print("\n Aucune photo trouvée !")
        print("   → Uploadez des photos depuis l'interface web")
        print("   → Section : Biométrie > Upload Photos")
    
    print("\n")

if __name__ == "__main__":
    try:
        verifier_photos_biometriques()
    except Exception as e:
        print(f"\n Erreur : {str(e)}")
        import traceback
        traceback.print_exc()

