# 📘 Exemples d'utilisation - Reconnaissance Faciale ArcFace

## 🎯 Table des matières

1. [Prérequis](#prérequis)
2. [Postman](#postman)
3. [cURL](#curl)
4. [Python](#python)
5. [JavaScript/Fetch](#javascript)

---

## Prérequis

### 1. Obtenir un token JWT

**Endpoint:** `POST /api/utilisateur/login/`

```bash
curl -X POST http://127.0.0.1:8000/api/utilisateur/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "votre_mot_de_passe"
  }'
```

**Réponse:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

Copiez le token `access` pour les requêtes suivantes.

---

## Postman

### 1. Générer un embedding

**Configuration:**
- **Méthode:** `POST`
- **URL:** `http://127.0.0.1:8000/api/ia/arcface/generer-embedding/1/`
- **Headers:**
  - `Authorization`: `Bearer <votre_token>`
- **Body:** (vide)

**Réponse attendue:**
```json
{
    "success": true,
    "message": "Embedding généré avec succès",
    "criminel": {
        "id": 1,
        "numero_fiche": "001-CIE_2-RJ",
        "nom": "DUPONT",
        "prenom": "Jean",
        "nom_complet": "DUPONT Jean"
    },
    "embedding": {
        "dimensions": 512,
        "model": "arcface-buffalo_l",
        "generated_at": "2025-10-26T15:30:45.123456"
    }
}
```

### 2. Reconnaître un visage

**Configuration:**
- **Méthode:** `POST`
- **URL:** `http://127.0.0.1:8000/api/ia/arcface/reconnaître/`
- **Headers:**
  - `Authorization`: `Bearer <votre_token>`
- **Body:** (form-data)
  - Key: `image` | Type: **File** | Value: Sélectionner une image JPG/PNG
  - Key: `threshold` | Type: **Text** | Value: `0.6` (optionnel)

**Réponse attendue (succès):**
```json
{
    "success": true,
    "message": "Criminel reconnu",
    "resultat": {
        "id": 1,
        "numero_fiche": "001-CIE_2-RJ",
        "nom": "DUPONT",
        "prenom": "Jean",
        "nom_complet": "DUPONT Jean",
        "photo": "criminels/photos/001-cie_2-rj_dupont_jean.jpg",
        "similarite": 0.8734,
        "confiance": "Haute"
    },
    "seuil": 0.6,
    "nb_criminels_compares": 45
}
```

---

## cURL

### 1. Générer un embedding

```bash
curl -X POST http://127.0.0.1:8000/api/ia/arcface/generer-embedding/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

### 2. Reconnaître un visage

```bash
curl -X POST http://127.0.0.1:8000/api/ia/arcface/reconnaître/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..." \
  -F "image=@/chemin/vers/photo.jpg" \
  -F "threshold=0.6"
```

### 3. Reconnaître avec seuil personnalisé

```bash
curl -X POST http://127.0.0.1:8000/api/ia/arcface/reconnaître/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..." \
  -F "image=@suspect.jpg" \
  -F "threshold=0.7"
```

---

## Python

### 1. Script complet avec requests

```python
import requests

# Configuration
BASE_URL = "http://127.0.0.1:8000"
USERNAME = "admin"
PASSWORD = "votre_mot_de_passe"

# 1. Authentification
def login():
    response = requests.post(
        f"{BASE_URL}/api/utilisateur/login/",
        json={"username": USERNAME, "password": PASSWORD}
    )
    return response.json()['access']

# 2. Générer un embedding
def generer_embedding(token, criminel_id):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        f"{BASE_URL}/api/ia/arcface/generer-embedding/{criminel_id}/",
        headers=headers
    )
    return response.json()

# 3. Reconnaître un visage
def reconnaitre_visage(token, image_path, threshold=0.6):
    headers = {"Authorization": f"Bearer {token}"}
    files = {'image': open(image_path, 'rb')}
    data = {'threshold': threshold}
    
    response = requests.post(
        f"{BASE_URL}/api/ia/arcface/reconnaître/",
        headers=headers,
        files=files,
        data=data
    )
    return response.json()

# Utilisation
if __name__ == "__main__":
    # Se connecter
    token = login()
    print(f"✅ Token obtenu: {token[:20]}...")
    
    # Générer un embedding pour le criminel ID 1
    result = generer_embedding(token, 1)
    print(f"✅ Embedding généré: {result}")
    
    # Reconnaître un visage
    result = reconnaitre_visage(token, "suspect.jpg", threshold=0.6)
    
    if result['success']:
        print(f"✅ Criminel identifié: {result['resultat']['nom_complet']}")
        print(f"   Similarité: {result['resultat']['similarite']:.2%}")
        print(f"   Confiance: {result['resultat']['confiance']}")
    else:
        print(f"❌ {result['message']}")
```

### 2. Générer tous les embeddings en batch

```python
import requests

BASE_URL = "http://127.0.0.1:8000"
TOKEN = "votre_token_jwt"

def generer_tous_les_embeddings():
    """Génère les embeddings pour tous les criminels"""
    headers = {"Authorization": f"Bearer {TOKEN}"}
    
    # Récupérer la liste des criminels
    response = requests.get(
        f"{BASE_URL}/api/criminel/fiches-criminelles/",
        headers=headers
    )
    criminels = response.json()['results']
    
    print(f"📊 {len(criminels)} criminels trouvés")
    
    success = 0
    errors = 0
    
    for criminel in criminels:
        criminel_id = criminel['id']
        nom = criminel['nom_complet']
        
        print(f"Traitement: {nom}...", end=" ")
        
        response = requests.post(
            f"{BASE_URL}/api/ia/arcface/generer-embedding/{criminel_id}/",
            headers=headers
        )
        
        if response.status_code == 200:
            print("✅")
            success += 1
        else:
            print(f"❌ {response.json().get('message', 'Erreur')}")
            errors += 1
    
    print(f"\n📈 Résumé: {success} succès, {errors} erreurs")

if __name__ == "__main__":
    generer_tous_les_embeddings()
```

### 3. Reconnaissance en temps réel depuis webcam

```python
import cv2
import requests
import time

BASE_URL = "http://127.0.0.1:8000"
TOKEN = "votre_token_jwt"

def reconnaitre_depuis_webcam():
    """Capture depuis la webcam et reconnaît les visages"""
    cap = cv2.VideoCapture(0)
    headers = {"Authorization": f"Bearer {TOKEN}"}
    
    print("📷 Webcam activée. Appuyez sur ESPACE pour capturer, Q pour quitter")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        cv2.imshow('Reconnaissance Faciale', frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' '):  # ESPACE pour capturer
            print("📸 Capture en cours...")
            
            # Sauvegarder temporairement
            temp_path = "temp_capture.jpg"
            cv2.imwrite(temp_path, frame)
            
            # Envoyer à l'API
            files = {'image': open(temp_path, 'rb')}
            response = requests.post(
                f"{BASE_URL}/api/ia/arcface/reconnaître/",
                headers=headers,
                files=files,
                data={'threshold': 0.6}
            )
            
            result = response.json()
            
            if result['success']:
                print(f"✅ Identifié: {result['resultat']['nom_complet']}")
                print(f"   Similarité: {result['resultat']['similarite']:.2%}")
            else:
                print(f"❌ {result['message']}")
        
        elif key == ord('q'):  # Q pour quitter
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    reconnaitre_depuis_webcam()
```

---

## JavaScript

### 1. Avec Fetch API

```javascript
// Configuration
const BASE_URL = "http://127.0.0.1:8000";
const TOKEN = "votre_token_jwt";

// Fonction pour reconnaître un visage
async function reconnaitreVisage(imageFile, threshold = 0.6) {
    const formData = new FormData();
    formData.append('image', imageFile);
    formData.append('threshold', threshold);
    
    const response = await fetch(`${BASE_URL}/api/ia/arcface/reconnaître/`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${TOKEN}`
        },
        body: formData
    });
    
    const result = await response.json();
    
    if (result.success) {
        console.log(`✅ Identifié: ${result.resultat.nom_complet}`);
        console.log(`   Similarité: ${(result.resultat.similarite * 100).toFixed(2)}%`);
        console.log(`   Confiance: ${result.resultat.confiance}`);
    } else {
        console.log(`❌ ${result.message}`);
    }
    
    return result;
}

// Utilisation avec un input file
document.getElementById('imageInput').addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (file) {
        const result = await reconnaitreVisage(file, 0.6);
        // Afficher le résultat dans l'interface
        displayResult(result);
    }
});
```

### 2. Avec Axios

```javascript
import axios from 'axios';

const BASE_URL = "http://127.0.0.1:8000";
const TOKEN = "votre_token_jwt";

// Instance axios configurée
const api = axios.create({
    baseURL: BASE_URL,
    headers: {
        'Authorization': `Bearer ${TOKEN}`
    }
});

// Générer un embedding
async function genererEmbedding(criminel_id) {
    try {
        const response = await api.post(
            `/api/ia/arcface/generer-embedding/${criminel_id}/`
        );
        console.log('✅ Embedding généré:', response.data);
        return response.data;
    } catch (error) {
        console.error('❌ Erreur:', error.response.data);
        throw error;
    }
}

// Reconnaître un visage
async function reconnaitreVisage(imageFile, threshold = 0.6) {
    const formData = new FormData();
    formData.append('image', imageFile);
    formData.append('threshold', threshold);
    
    try {
        const response = await api.post(
            '/api/ia/arcface/reconnaître/',
            formData,
            {
                headers: {
                    'Content-Type': 'multipart/form-data'
                }
            }
        );
        
        if (response.data.success) {
            console.log('✅ Criminel identifié:', response.data.resultat);
        } else {
            console.log('❌ Aucune correspondance');
        }
        
        return response.data;
    } catch (error) {
        console.error('❌ Erreur:', error.response.data);
        throw error;
    }
}

// Exemple d'utilisation dans React
function FaceRecognitionComponent() {
    const [result, setResult] = React.useState(null);
    const [loading, setLoading] = React.useState(false);
    
    const handleImageUpload = async (event) => {
        const file = event.target.files[0];
        if (!file) return;
        
        setLoading(true);
        try {
            const data = await reconnaitreVisage(file, 0.6);
            setResult(data);
        } catch (error) {
            console.error(error);
        } finally {
            setLoading(false);
        }
    };
    
    return (
        <div>
            <input type="file" accept="image/*" onChange={handleImageUpload} />
            {loading && <p>Analyse en cours...</p>}
            {result && result.success && (
                <div>
                    <h3>✅ Criminel identifié</h3>
                    <p>Nom: {result.resultat.nom_complet}</p>
                    <p>Similarité: {(result.resultat.similarite * 100).toFixed(2)}%</p>
                    <p>Confiance: {result.resultat.confiance}</p>
                </div>
            )}
        </div>
    );
}
```

---

## 🎯 Cas d'usage avancés

### 1. Reconnaissance avec plusieurs seuils

```python
def test_multiple_thresholds(token, image_path):
    """Teste avec différents seuils pour optimiser la reconnaissance"""
    thresholds = [0.5, 0.6, 0.7, 0.8]
    
    for threshold in thresholds:
        result = reconnaitre_visage(token, image_path, threshold)
        print(f"\nSeuil {threshold}:")
        if result['success']:
            print(f"  ✅ Trouvé: {result['resultat']['nom_complet']}")
            print(f"     Similarité: {result['resultat']['similarite']:.2%}")
        else:
            score = result.get('meilleur_score', 0)
            print(f"  ❌ Non trouvé (meilleur: {score:.2%})")
```

### 2. Reconnaissance batch de plusieurs images

```python
import os
import glob

def reconnaitre_batch(token, images_dir, threshold=0.6):
    """Reconnaît tous les visages d'un dossier"""
    images = glob.glob(os.path.join(images_dir, "*.jpg"))
    
    results = []
    for image_path in images:
        print(f"Traitement: {os.path.basename(image_path)}...", end=" ")
        result = reconnaitre_visage(token, image_path, threshold)
        
        if result['success']:
            print(f"✅ {result['resultat']['nom_complet']}")
        else:
            print("❌ Non identifié")
        
        results.append({
            'image': image_path,
            'result': result
        })
    
    return results
```

---

## 📝 Notes importantes

1. **Taille des images**: Pour de meilleurs résultats, utilisez des images de visage de bonne qualité (min. 200x200 pixels)

2. **Format supporté**: JPG, PNG, BMP

3. **Seuil recommandé**: 
   - 0.6 pour un usage général
   - 0.7-0.8 pour haute précision
   - 0.5 si vous voulez capturer plus de correspondances

4. **Performance**: La première requête peut prendre quelques secondes (chargement du modèle), puis ~0.5-2s par requête

5. **Limits**: Pas de limite de taille de fichier par défaut, mais 10 MB recommandé maximum

