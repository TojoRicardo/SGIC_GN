"""
Script de vérification : Horodatage prêt à l'emploi
Vérifie que tous les packages et fichiers nécessaires sont présents
"""

import sys
import os
from datetime import datetime


def verifier_packages():
    """Vérifie que tous les packages sont installés"""
    print("\n" + "="*70)
    print("🔍 VÉRIFICATION DES PACKAGES REQUIS")
    print("="*70)
    
    packages = {
        'face_recognition': 'Reconnaissance faciale',
        'cv2': 'OpenCV (cv2)',
        'numpy': 'NumPy',
        'PIL': 'Pillow'
    }
    
    packages_ok = True
    
    for package, nom in packages.items():
        try:
            if package == 'cv2':
                import cv2
                version = cv2.__version__
            elif package == 'PIL':
                from PIL import Image
                version = "OK"
            else:
                module = __import__(package)
                version = getattr(module, '__version__', 'OK')
            
            print(f"✅ {nom:30} → Version {version}")
        
        except ImportError:
            print(f"❌ {nom:30} → NON INSTALLÉ")
            packages_ok = False
    
    return packages_ok


def verifier_fichiers():
    """Vérifie que tous les fichiers nécessaires existent"""
    print("\n" + "="*70)
    print("📁 VÉRIFICATION DES FICHIERS CRÉÉS")
    print("="*70)
    
    fichiers = {
        'reconnaissance_faciale_avec_timestamp.py': 'Code source horodatage',
        'demo_timestamp.py': 'Script de démonstration',
        'GUIDE_HORODATAGE_RECONNAISSANCE.md': 'Guide complet',
        'TESTER_AVEC_TIMESTAMP.txt': 'Instructions rapides',
        'TIMESTAMP_AJOUTE_RESUME.txt': 'Résumé des ajouts',
        'COMMENCER_ICI_TIMESTAMP.txt': 'Guide démarrage rapide'
    }
    
    fichiers_ok = True
    
    for fichier, description in fichiers.items():
        if os.path.exists(fichier):
            taille = os.path.getsize(fichier)
            taille_kb = taille / 1024
            print(f"✅ {description:35} → {taille_kb:.1f} KB")
        else:
            print(f"❌ {description:35} → MANQUANT")
            fichiers_ok = False
    
    return fichiers_ok


def verifier_dossiers_photos():
    """Vérifie les dossiers de photos"""
    print("\n" + "="*70)
    print("📸 VÉRIFICATION DES DOSSIERS PHOTOS")
    print("="*70)
    
    dossiers = [
        'media/criminels',
        'media/biometrie'
    ]
    
    for dossier in dossiers:
        if os.path.exists(dossier):
            try:
                fichiers = [f for f in os.listdir(dossier) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
                print(f"✅ {dossier:30} → {len(fichiers)} image(s)")
            except:
                print(f"⚠️  {dossier:30} → Erreur lecture")
        else:
            print(f"⚠️  {dossier:30} → Dossier absent")


def test_horodatage():
    """Teste la génération de timestamp"""
    print("\n" + "="*70)
    print("⏰ TEST DE L'HORODATAGE")
    print("="*70)
    
    now = datetime.now()
    
    # Test différents formats
    formats = {
        'Timestamp complet': now.strftime("%d/%m/%Y %H:%M:%S"),
        'Date française': now.strftime("%A %d %B %Y"),
        'Heure précise': now.strftime("%H:%M:%S"),
        'Avec millisecondes': now.strftime("%H:%M:%S.%f")[:-3],
        'ISO 8601': now.isoformat()
    }
    
    for nom, valeur in formats.items():
        print(f"✅ {nom:25} → {valeur}")
    
    return True


def test_import_classe():
    """Teste l'import de la classe principale"""
    print("\n" + "="*70)
    print("🔧 TEST D'IMPORT DE LA CLASSE")
    print("="*70)
    
    try:
        from reconnaissance_faciale_avec_timestamp import ReconnaissanceFacialeTimestamp
        print("✅ Import de ReconnaissanceFacialeTimestamp → OK")
        
        # Créer une instance
        rf = ReconnaissanceFacialeTimestamp()
        print("✅ Instanciation de la classe → OK")
        
        # Vérifier les méthodes
        methodes = [
            'analyser_avec_timestamp_complet',
            'surveillance_avec_timestamp',
            'comparaison_avec_timestamp'
        ]
        
        for methode in methodes:
            if hasattr(rf, methode):
                print(f"✅ Méthode {methode} → Disponible")
            else:
                print(f"❌ Méthode {methode} → Manquante")
                return False
        
        return True
    
    except Exception as e:
        print(f"❌ Erreur d'import : {str(e)}")
        return False


def afficher_resume(packages_ok, fichiers_ok, import_ok):
    """Affiche le résumé final"""
    print("\n" + "="*70)
    print("📊 RÉSUMÉ DE LA VÉRIFICATION")
    print("="*70)
    
    statut_global = packages_ok and fichiers_ok and import_ok
    
    print(f"\n{'✅' if packages_ok else '❌'} Packages Python : {'OK' if packages_ok else 'ERREUR'}")
    print(f"{'✅' if fichiers_ok else '❌'} Fichiers créés : {'OK' if fichiers_ok else 'ERREUR'}")
    print(f"{'✅' if import_ok else '❌'} Import de classe : {'OK' if import_ok else 'ERREUR'}")
    
    print("\n" + "="*70)
    
    if statut_global:
        print("✅ SYSTÈME PRÊT À L'EMPLOI !")
        print("="*70)
        print("\n🎉 Tous les composants sont installés et fonctionnels !")
        print("\n🚀 Testez maintenant :")
        print("   python demo_timestamp.py photo.jpg")
        print("\n📖 Consultez la documentation :")
        print("   COMMENCER_ICI_TIMESTAMP.txt")
    else:
        print("⚠️  CERTAINS COMPOSANTS MANQUENT")
        print("="*70)
        print("\n🔧 Actions recommandées :")
        
        if not packages_ok:
            print("   1. Installer les packages : pip install -r requirements.txt")
        
        if not fichiers_ok:
            print("   2. Vérifier que tous les fichiers ont été créés")
        
        if not import_ok:
            print("   3. Vérifier reconnaissance_faciale_avec_timestamp.py")
    
    print("\n" + "="*70)
    
    return statut_global


def main():
    """Fonction principale"""
    print("\n")
    print("╔══════════════════════════════════════════════════════════════════════════════╗")
    print("║                                                                              ║")
    print("║           ⏰ VÉRIFICATION HORODATAGE RECONNAISSANCE FACIALE                  ║")
    print("║                                                                              ║")
    print("╚══════════════════════════════════════════════════════════════════════════════╝")
    
    # Vérifications
    packages_ok = verifier_packages()
    fichiers_ok = verifier_fichiers()
    verifier_dossiers_photos()
    test_horodatage()
    import_ok = test_import_classe()
    
    # Résumé
    statut = afficher_resume(packages_ok, fichiers_ok, import_ok)
    
    # Code de sortie
    sys.exit(0 if statut else 1)


if __name__ == "__main__":
    main()

