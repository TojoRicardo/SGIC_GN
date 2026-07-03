"""
Script pour ajouter des photos biométriques de test
Usage: python manage.py shell < ajouter_photos_test.py
"""

from Criminel.models import CriminalFicheCriminelle
from Biometrie.models import BiometriePhoto
from django.core.files import File
import os

# Chemin où vous avez vos photos de test
# Modifiez ce chemin selon votre configuration
PHOTOS_DIR = r"D:\Gendarmerie National\photos_test"

print("🔍 Recherche de photos dans:", PHOTOS_DIR)

if not os.path.exists(PHOTOS_DIR):
    print(f"❌ Le dossier {PHOTOS_DIR} n'existe pas!")
    print(f"📝 Créez ce dossier et ajoutez-y des photos nommées:")
    print(f"   - criminal_1.jpg")
    print(f"   - criminal_2.jpg")
    print(f"   - etc.")
    exit()

# Récupérer les criminels
criminels = CriminalFicheCriminelle.objects.all()[:6]  # Les 6 premiers

if not criminels:
    print("❌ Aucun criminel dans la base!")
    exit()

print(f"✅ {len(criminels)} criminels trouvés")

# Pour chaque criminel, essayer de trouver et ajouter une photo
for idx, criminel in enumerate(criminels, 1):
    # Chercher des photos possibles
    possible_names = [
        f"criminal_{idx}.jpg",
        f"criminal_{idx}.jpeg",
        f"criminal_{idx}.png",
        f"photo_{idx}.jpg",
        f"{idx}.jpg",
    ]
    
    photo_trouvee = None
    for name in possible_names:
        photo_path = os.path.join(PHOTOS_DIR, name)
        if os.path.exists(photo_path):
            photo_trouvee = photo_path
            break
    
    if photo_trouvee:
        # Vérifier si ce criminel a déjà une photo
        if BiometriePhoto.objects.filter(criminel=criminel).exists():
            print(f"⏭️  {criminel.numero_fiche} a déjà une photo, skip...")
            continue
        
        # Ajouter la photo
        with open(photo_trouvee, 'rb') as f:
            photo = BiometriePhoto.objects.create(
                criminel=criminel,
                type_photo='face',
                description=f"Photo de test pour {criminel.numero_fiche}"
            )
            photo.photo.save(os.path.basename(photo_trouvee), File(f), save=True)
        
        print(f"✅ Photo ajoutée pour {criminel.numero_fiche} ({os.path.basename(photo_trouvee)})")
    else:
        print(f"⚠️  Aucune photo trouvée pour {criminel.numero_fiche}")

# Statistiques finales
total_photos = BiometriePhoto.objects.count()
criminels_avec_photos = CriminalFicheCriminelle.objects.filter(
    photos_biometriques__isnull=False
).distinct().count()

print("\n" + "="*50)
print(f"✅ RÉSULTAT:")
print(f"   📸 Photos totales: {total_photos}")
print(f"   👤 Criminels avec photos: {criminels_avec_photos}")
print("="*50)

if total_photos > 0:
    print("\n🎉 Vous pouvez maintenant tester la reconnaissance faciale!")
else:
    print("\n⚠️  Ajoutez des photos dans le dossier et relancez le script.")

