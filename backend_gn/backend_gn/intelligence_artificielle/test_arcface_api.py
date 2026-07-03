"""
Script de test pour l'API de reconnaissance faciale ArcFace
Usage: python test_arcface_api.py
"""
import requests
import json
import os

# ===================== CONFIGURATION =====================
BASE_URL = "http://127.0.0.1:8000"
USERNAME = "admin"  # Modifier avec vos identifiants
PASSWORD = "admin"  # Modifier avec votre mot de passe

# Chemins vers les images de test
TEST_IMAGE_PATH = "media/criminels/photos/test_suspect.jpg"  # À modifier
CRIMINEL_ID_TO_GENERATE = 1  # ID du criminel pour générer l'embedding

# =========================================================


def get_auth_token():
    """Obtenir le token JWT d'authentification"""
    print("\n🔐 Authentification...")
    
    response = requests.post(
        f"{BASE_URL}/api/utilisateur/login/",
        json={
            "username": USERNAME,
            "password": PASSWORD
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        token = data.get('access')
        print("✅ Authentification réussie")
        return token
    else:
        print(f"❌ Échec de l'authentification: {response.status_code}")
        print(response.text)
        return None


def generer_embedding(token, criminel_id):
    """Générer l'embedding pour un criminel"""
    print(f"\n📸 Génération de l'embedding pour le criminel ID {criminel_id}...")
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/ia/arcface/generer-embedding/{criminel_id}/",
        headers=headers
    )
    
    print(f"Status: {response.status_code}")
    data = response.json()
    print(json.dumps(data, indent=2, ensure_ascii=False))
    
    return data


def reconnaitre_visage(token, image_path, threshold=0.6):
    """Reconnaître un visage dans une image"""
    print(f"\n🔍 Reconnaissance faciale de l'image: {image_path}")
    print(f"   Seuil: {threshold}")
    
    if not os.path.exists(image_path):
        print(f"❌ Image introuvable: {image_path}")
        return None
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    files = {
        'image': open(image_path, 'rb')
    }
    
    data = {
        'threshold': threshold
    }
    
    response = requests.post(
        f"{BASE_URL}/api/ia/arcface/reconnaître/",
        headers=headers,
        files=files,
        data=data
    )
    
    print(f"Status: {response.status_code}")
    result = response.json()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # Affichage formaté du résultat
    if result.get('success'):
        print("\n" + "="*60)
        print("✅ CRIMINEL IDENTIFIÉ!")
        print("="*60)
        res = result['resultat']
        print(f"Nom: {res['nom_complet']}")
        print(f"Numéro de fiche: {res['numero_fiche']}")
        print(f"Similarité: {res['similarite']:.2%}")
        print(f"Confiance: {res['confiance']}")
        print(f"Photo: {res['photo']}")
        print("="*60)
    else:
        print("\n❌ Aucune correspondance trouvée")
        if 'meilleur_score' in result:
            print(f"Meilleur score: {result['meilleur_score']:.2%}")
            print(f"Seuil minimum: {result['seuil']:.2%}")
    
    return result


def test_workflow_complet():
    """Test du workflow complet"""
    print("="*60)
    print("🚀 TEST COMPLET DU SYSTÈME ARCFACE")
    print("="*60)
    
    # 1. Authentification
    token = get_auth_token()
    if not token:
        print("\n❌ Impossible de continuer sans authentification")
        return
    
    # 2. Générer un embedding (optionnel)
    print("\n" + "-"*60)
    choix = input("\n📝 Voulez-vous générer un embedding pour un criminel? (o/n): ")
    if choix.lower() == 'o':
        criminel_id = input(f"   ID du criminel (défaut: {CRIMINEL_ID_TO_GENERATE}): ")
        criminel_id = int(criminel_id) if criminel_id else CRIMINEL_ID_TO_GENERATE
        generer_embedding(token, criminel_id)
    
    # 3. Reconnaissance faciale
    print("\n" + "-"*60)
    choix = input("\n🔍 Voulez-vous tester la reconnaissance faciale? (o/n): ")
    if choix.lower() == 'o':
        image_path = input(f"   Chemin de l'image (défaut: {TEST_IMAGE_PATH}): ")
        image_path = image_path if image_path else TEST_IMAGE_PATH
        
        threshold = input("   Seuil de similarité (défaut: 0.6): ")
        threshold = float(threshold) if threshold else 0.6
        
        reconnaitre_visage(token, image_path, threshold)
    
    print("\n" + "="*60)
    print("✨ Test terminé!")
    print("="*60)


def test_rapide():
    """Test rapide avec les paramètres par défaut"""
    print("🚀 TEST RAPIDE")
    
    # Authentification
    token = get_auth_token()
    if not token:
        return
    
    # Test de reconnaissance
    if os.path.exists(TEST_IMAGE_PATH):
        reconnaitre_visage(token, TEST_IMAGE_PATH)
    else:
        print(f"\n⚠️  Image de test introuvable: {TEST_IMAGE_PATH}")
        print("   Modifiez TEST_IMAGE_PATH dans le script")


if __name__ == "__main__":
    import sys
    
    print("\n" + "="*60)
    print("🎯 SCRIPT DE TEST - RECONNAISSANCE FACIALE ARCFACE")
    print("="*60)
    print("\nOptions:")
    print("  1. Test complet (interactif)")
    print("  2. Test rapide (paramètres par défaut)")
    print("  3. Quitter")
    
    choix = input("\nVotre choix (1/2/3): ")
    
    if choix == "1":
        test_workflow_complet()
    elif choix == "2":
        test_rapide()
    elif choix == "3":
        print("\n👋 Au revoir!")
    else:
        print("\n❌ Choix invalide")
        sys.exit(1)

