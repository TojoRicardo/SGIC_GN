# 🔍 Système de Reconnaissance Faciale ArcFace

## 📋 Description

Système complet de reconnaissance faciale utilisant **ArcFace** (InsightFace) pour identifier automatiquement les criminels à partir de photos.

## 🎯 Fonctionnalités

- ✅ Extraction d'embeddings faciaux (vecteurs de 512 dimensions)
- ✅ Comparaison de visages avec similarité cosinus
- ✅ Reconnaissance automatique dans la base de données
- ✅ Seuil de similarité configurable (défaut: 0.6)
- ✅ API REST complète avec Django REST Framework
- ✅ Support CPU uniquement (pas besoin de GPU)
- ✅ Gestion robuste des erreurs

## 🚀 Installation

### 1. Dépendances déjà installées
```bash
pip install insightface opencv-python numpy djangorestframework
```

### 2. Appliquer la migration
```bash
cd backend_gn/backend_gn
python manage.py migrate
```

Cela ajoutera le champ `embedding_facial` (JSONField) à la table `CriminalFicheCriminelle`.

## 📡 API Endpoints

### 1. **Reconnaître un visage**

**Endpoint:** `POST /api/ia/arcface/reconnaître/`

**Description:** Envoie une photo et identifie automatiquement le criminel correspondant.

**Body (form-data):**
- `image` (file, required): Image JPG/PNG contenant un visage
- `threshold` (float, optional): Seuil de similarité (0-1, défaut: 0.6)

**Headers:**
```
Authorization: Bearer <votre_token_jwt>
Content-Type: multipart/form-data
```

**Exemple avec Postman:**
1. Méthode: `POST`
2. URL: `http://127.0.0.1:8000/api/ia/arcface/reconnaître/`
3. Authorization: Bearer Token
4. Body: `form-data`
   - Key: `image` (type: File)
   - Value: Sélectionner une image
   - (Optionnel) Key: `threshold`, Value: `0.7`

**Réponse en cas de succès:**
```json
{
    "success": true,
    "message": "Criminel reconnu",
    "resultat": {
        "id": 15,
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

**Réponse si aucune correspondance:**
```json
{
    "success": false,
    "message": "Aucun correspondant trouvé",
    "meilleur_score": 0.4521,
    "seuil": 0.6,
    "info": "Le meilleur score (0.4521) est inférieur au seuil (0.6)",
    "resultat": null
}
```

---

### 2. **Générer un embedding pour un criminel**

**Endpoint:** `POST /api/ia/arcface/generer-embedding/{criminel_id}/`

**Description:** Génère et enregistre l'embedding facial à partir de la photo du criminel.

**Headers:**
```
Authorization: Bearer <votre_token_jwt>
```

**Exemple avec Postman:**
1. Méthode: `POST`
2. URL: `http://127.0.0.1:8000/api/ia/arcface/generer-embedding/15/`
3. Authorization: Bearer Token
4. Body: (vide)

**Réponse en cas de succès:**
```json
{
    "success": true,
    "message": "Embedding généré avec succès",
    "criminel": {
        "id": 15,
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

## 🔧 Workflow d'utilisation

### Étape 1: Générer les embeddings des criminels existants

Pour chaque criminel dans votre base de données qui a une photo:

```bash
# Via Postman ou autre client HTTP
POST /api/ia/arcface/generer-embedding/1/
POST /api/ia/arcface/generer-embedding/2/
POST /api/ia/arcface/generer-embedding/3/
...
```

Ou créez un script Python:

```python
import requests

BASE_URL = "http://127.0.0.1:8000"
TOKEN = "votre_token_jwt"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

# IDs des criminels
criminel_ids = [1, 2, 3, 4, 5]

for criminel_id in criminel_ids:
    response = requests.post(
        f"{BASE_URL}/api/ia/arcface/generer-embedding/{criminel_id}/",
        headers=headers
    )
    print(f"Criminel {criminel_id}: {response.json()}")
```

### Étape 2: Reconnaître un nouveau visage

```python
import requests

BASE_URL = "http://127.0.0.1:8000"
TOKEN = "votre_token_jwt"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

# Image du suspect
files = {
    'image': open('suspect.jpg', 'rb')
}

data = {
    'threshold': 0.6  # Optionnel
}

response = requests.post(
    f"{BASE_URL}/api/ia/arcface/reconnaître/",
    headers=headers,
    files=files,
    data=data
)

result = response.json()
if result['success']:
    print(f"✅ Criminel identifié: {result['resultat']['nom_complet']}")
    print(f"   Similarité: {result['resultat']['similarite']:.2%}")
    print(f"   Confiance: {result['resultat']['confiance']}")
else:
    print(f"❌ {result['message']}")
```

## ⚙️ Configuration

### Seuil de similarité

Le seuil détermine à partir de quel score une correspondance est considérée comme valide:

- **0.5 - 0.6**: Seuil bas, plus de faux positifs mais capture plus de correspondances
- **0.6 - 0.7**: Seuil équilibré (recommandé)
- **0.7 - 0.8**: Seuil élevé, haute précision mais peut manquer certaines correspondances
- **0.8+**: Très haute précision, seulement les correspondances évidentes

### Niveau de confiance

Le système retourne automatiquement un niveau de confiance:

- **Haute**: score > 0.8 → Très haute probabilité de correspondance
- **Moyenne**: 0.7 < score ≤ 0.8 → Bonne probabilité, vérification recommandée
- **Faible**: 0.6 < score ≤ 0.7 → Correspondance possible, vérification nécessaire

## 🐛 Gestion des erreurs

### Erreur: "Aucun visage détecté"

**Cause:** L'image ne contient pas de visage détectable ou de mauvaise qualité.

**Solutions:**
- Vérifier que l'image contient un visage visible
- Améliorer la qualité de l'image
- S'assurer que le visage occupe au moins 20% de l'image
- Éviter les images floues ou mal éclairées

### Erreur: "Aucune photo disponible"

**Cause:** Le criminel n'a pas de photo enregistrée dans la base de données.

**Solution:** Ajouter une photo au criminel avant de générer l'embedding.

### Erreur: "Aucun correspondant trouvé"

**Cause:** Aucun criminel de la base de données ne correspond au seuil défini.

**Solutions:**
- Baisser le seuil (ex: de 0.6 à 0.5)
- Vérifier que les embeddings ont été générés pour les criminels
- S'assurer que le criminel recherché est bien dans la base

## 📊 Performance

- **CPU uniquement**: Pas besoin de GPU NVIDIA
- **Temps d'extraction**: ~0.5-2 secondes par image (selon CPU)
- **Temps de comparaison**: ~0.001 seconde par embedding
- **Scalabilité**: Jusqu'à 100,000+ criminels sans problème de performance

## 🔐 Sécurité

- ✅ Authentification JWT requise pour tous les endpoints
- ✅ Permissions `IsAuthenticated` obligatoires
- ✅ Validation des fichiers uploadés
- ✅ Gestion sécurisée des erreurs (pas de leak d'informations sensibles)

## 📝 Structure des données

### Champ `embedding_facial` dans la table `CriminalFicheCriminelle`

```json
{
    "embedding": [0.123, -0.456, 0.789, ...],  // Array de 512 float
    "model": "arcface-buffalo_l",
    "dimensions": 512,
    "generated_by": "admin",
    "generated_at": "2025-10-26T15:30:45.123456"
}
```

## 🆘 Support

En cas de problème:

1. Vérifier les logs Django: `python manage.py runserver`
2. Vérifier que le modèle ArcFace est téléchargé (première utilisation)
3. S'assurer que les dépendances sont installées: `pip list | grep insightface`

## 📚 Ressources

- [InsightFace Documentation](https://github.com/deepinsight/insightface)
- [ArcFace Paper](https://arxiv.org/abs/1801.07698)
- [Django REST Framework](https://www.django-rest-framework.org/)

