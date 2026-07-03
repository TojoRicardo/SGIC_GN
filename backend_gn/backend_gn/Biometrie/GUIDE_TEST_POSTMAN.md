# Guide de Test API Biométrique - Postman

## 🚀 Installation de la collection Postman

1. **Ouvrir Postman**
2. **Importer la collection** :
   - Cliquer sur "Import"
   - Sélectionner le fichier `Biometrie_API_Postman.json`
   - Cliquer sur "Import"

## 🔑 Étape 1 : Authentification

Avant toute requête, vous devez vous authentifier et obtenir un token.

### Obtenir un token

**Endpoint :** `POST /api/utilisateur/login/`

**Body (JSON) :**
```json
{
  "username": "admin",
  "password": "votre_mot_de_passe"
}
```

**Réponse attendue :**
```json
{
  "token": "abcd1234efgh5678ijkl9012mnop3456",
  "user": {
    "id": 1,
    "username": "admin",
    "nom": "Administrateur",
    "prenom": "Système"
  }
}
```

**⚠️ Important :** Copiez le token et utilisez-le dans toutes les requêtes suivantes :
- Header : `Authorization: Token abcd1234efgh5678ijkl9012mnop3456`

---

## 📸 Photos Biométriques

### 1. Créer une photo biométrique

**Endpoint :** `POST /api/biometrie/photos/`

**Headers :**
```
Authorization: Token VOTRE_TOKEN_ICI
Content-Type: multipart/form-data
```

**Body (form-data) :**
```
criminel: 1
type_photo: face
image: [Sélectionner un fichier JPG/PNG]
qualite: 85
notes: Photo prise lors de l'arrestation
est_principale: true
est_active: true
```

**Types de photos disponibles :**
- `face` : Photo de face
- `profil_gauche` : Profil gauche
- `profil_droit` : Profil droit
- `face_3_4` : Photo 3/4

**Exemple de réponse :**
```json
{
  "id": 1,
  "criminel": 1,
  "criminel_nom": "DUPONT",
  "criminel_prenom": "Jean",
  "criminel_numero_fiche": "001-CIE/2-RJ",
  "image": "http://127.0.0.1:8000/media/biometrie/photos/photo_1.jpg",
  "type_photo": "face",
  "qualite": 85,
  "encodage_facial": null,
  "taille_fichier": 245678,
  "taille_fichier_kb": 239.92,
  "file_extension": ".jpg",
  "notes": "Photo prise lors de l'arrestation",
  "date_capture": "2025-10-23T07:30:00Z",
  "capture_par": 1,
  "capture_par_nom": "Admin Système",
  "est_principale": true,
  "est_active": true
}
```

### 2. Lister toutes les photos

**Endpoint :** `GET /api/biometrie/photos/`

**Paramètres optionnels :**
- `criminel=1` : Filtrer par ID de criminel
- `type=face` : Filtrer par type de photo

**Exemple :** `GET /api/biometrie/photos/?criminel=1&type=face`

### 3. Photos d'un criminel spécifique

**Endpoint :** `GET /api/biometrie/photos/par_criminel/?criminel_id=1`

### 4. Définir une photo comme principale

**Endpoint :** `POST /api/biometrie/photos/1/definir_principale/`

**Réponse :**
```json
{
  "status": "Photo définie comme principale",
  "data": { ... }
}
```

---

## 👆 Empreintes Digitales

### 1. Créer une empreinte

**Endpoint :** `POST /api/biometrie/empreintes/`

**Body (form-data) :**
```
criminel: 1
doigt: index_droit
image: [Sélectionner un fichier]
type_empreinte: boucle
qualite: 90
notes: Empreinte claire et nette
est_active: true
```

**Doigts disponibles :**
- Main droite : `pouce_droit`, `index_droit`, `majeur_droit`, `annulaire_droit`, `auriculaire_droit`
- Main gauche : `pouce_gauche`, `index_gauche`, `majeur_gauche`, `annulaire_gauche`, `auriculaire_gauche`

**Types d'empreintes :**
- `arche` : Arche
- `boucle` : Boucle
- `verticille` : Verticille
- `composite` : Composite

**Exemple de réponse :**
```json
{
  "id": 1,
  "criminel": 1,
  "criminel_nom": "DUPONT",
  "criminel_prenom": "Jean",
  "criminel_numero_fiche": "001-CIE/2-RJ",
  "image": "http://127.0.0.1:8000/media/biometrie/empreintes/empreinte_1.jpg",
  "doigt": "index_droit",
  "main": "droite",
  "type_empreinte": "boucle",
  "qualite": 90,
  "minuties": null,
  "nombre_minuties": 0,
  "encodage_empreinte": null,
  "taille_fichier": 125678,
  "taille_fichier_kb": 122.73,
  "notes": "Empreinte claire et nette",
  "date_enregistrement": "2025-10-23T07:35:00Z",
  "enregistre_par": 1,
  "enregistre_par_nom": "Admin Système",
  "est_active": true
}
```

### 2. Empreintes d'un criminel

**Endpoint :** `GET /api/biometrie/empreintes/par_criminel/?criminel_id=1`

### 3. Statistiques par main

**Endpoint :** `GET /api/biometrie/empreintes/statistiques_main/`

**Réponse :**
```json
{
  "empreintes_main_droite": 25,
  "empreintes_main_gauche": 23,
  "total": 48
}
```

---

## 🔍 Scans Biométriques

### 1. Créer un résultat de scan

**Endpoint :** `POST /api/biometrie/scans/`

**Body (form-data) :**
```
type_scan: facial
image_source: [Fichier image à analyser]
criminel_correspondant: 1
score_correspondance: 0.92
seuil_confiance: 0.75
nombre_comparaisons: 150
temps_execution: 2.5
statut: termine
resultats_json: {"matches": [{"id": 1, "score": 0.92, "nom": "DUPONT Jean"}]}
notes: Scan effectué avec succès
```

**Types de scan :**
- `facial` : Reconnaissance faciale
- `empreinte` : Reconnaissance d'empreinte

**Statuts :**
- `en_cours` : En cours
- `termine` : Terminé
- `echec` : Échec

**Exemple de réponse :**
```json
{
  "id": 1,
  "type_scan": "facial",
  "image_source": "http://127.0.0.1:8000/media/biometrie/scans/scan_1.jpg",
  "criminel_correspondant": 1,
  "criminel_correspondant_nom": "DUPONT",
  "criminel_correspondant_prenom": "Jean",
  "criminel_correspondant_numero_fiche": "001-CIE/2-RJ",
  "score_correspondance": 0.92,
  "score_pourcentage": 92.0,
  "seuil_confiance": 0.75,
  "est_valide": true,
  "resultats_json": "{\"matches\": [{\"id\": 1, \"score\": 0.92}]}",
  "nombre_comparaisons": 150,
  "temps_execution": 2.5,
  "moyenne_par_comparaison": 0.0167,
  "statut": "termine",
  "date_scan": "2025-10-23T07:40:00Z",
  "execute_par": 1,
  "execute_par_nom": "Admin Système",
  "notes": "Scan effectué avec succès"
}
```

### 2. Statistiques des scans

**Endpoint :** `GET /api/biometrie/scans/statistiques/`

**Réponse :**
```json
{
  "total_scans": 250,
  "scans_reussis": 220,
  "scans_echoues": 30,
  "taux_reussite": 88.0,
  "temps_moyen_execution": 2.34,
  "statistiques_par_type": [
    {
      "type_scan": "facial",
      "count": 150,
      "temps_moyen": 2.1
    },
    {
      "type_scan": "empreinte",
      "count": 100,
      "temps_moyen": 2.7
    }
  ]
}
```

### 3. Scans récents

**Endpoint :** `GET /api/biometrie/scans/recents/?limit=10`

### 4. Filtrer les scans

**Exemples :**
- Par type : `GET /api/biometrie/scans/?type=facial`
- Par statut : `GET /api/biometrie/scans/?statut=termine`
- Par criminel : `GET /api/biometrie/scans/?criminel=1`
- Correspondances valides : `GET /api/biometrie/scans/?valide=true`

---

## 📊 Statistiques Globales

### Obtenir les statistiques du système

**Endpoint :** `GET /api/biometrie/statistiques/globales/`

**Réponse :**
```json
{
  "total_photos": 245,
  "total_empreintes": 890,
  "total_scans": 1250,
  "scans_reussis": 1100,
  "scans_echoues": 150,
  "taux_reussite": 88.0,
  "temps_moyen_scan": 2.34
}
```

---

## 🧪 Scénarios de Test Complets

### Scénario 1 : Ajouter un nouveau criminel avec données biométriques

1. **Créer une fiche criminelle** (via l'API Criminel)
2. **Ajouter une photo de face**
   ```
   POST /api/biometrie/photos/
   criminel: [ID du criminel créé]
   type_photo: face
   qualite: 90
   est_principale: true
   ```

3. **Ajouter des photos de profil**
   ```
   POST /api/biometrie/photos/
   type_photo: profil_gauche
   qualite: 85
   ```

4. **Ajouter les 10 empreintes digitales**
   ```
   POST /api/biometrie/empreintes/
   doigt: pouce_droit, index_droit, etc.
   ```

5. **Vérifier toutes les données**
   ```
   GET /api/biometrie/photos/par_criminel/?criminel_id=[ID]
   GET /api/biometrie/empreintes/par_criminel/?criminel_id=[ID]
   ```

### Scénario 2 : Effectuer une reconnaissance faciale

1. **Créer un scan**
   ```
   POST /api/biometrie/scans/
   type_scan: facial
   image_source: [Photo à identifier]
   ```

2. **Marquer comme terminé avec résultat**
   ```
   POST /api/biometrie/scans/[ID]/marquer_termine/
   ```

3. **Consulter les statistiques**
   ```
   GET /api/biometrie/scans/statistiques/
   ```

### Scénario 3 : Gestion des photos principales

1. **Lister les photos d'un criminel**
   ```
   GET /api/biometrie/photos/par_criminel/?criminel_id=1
   ```

2. **Définir une nouvelle photo comme principale**
   ```
   POST /api/biometrie/photos/[ID]/definir_principale/
   ```

3. **Vérifier que l'ancienne n'est plus principale**
   ```
   GET /api/biometrie/photos/par_criminel/?criminel_id=1
   ```

---

## 🐛 Résolution de problèmes

### Erreur 401 : Unauthorized
- ✅ Vérifiez que vous avez ajouté le header `Authorization: Token [VOTRE_TOKEN]`
- ✅ Vérifiez que le token est valide

### Erreur 400 : Bad Request
- ✅ Vérifiez le format des données
- ✅ Assurez-vous que tous les champs requis sont présents
- ✅ Vérifiez les types de valeurs (int, float, string)

### Erreur 404 : Not Found
- ✅ Vérifiez l'URL de l'endpoint
- ✅ Vérifiez que l'ID existe dans la base de données

### Erreur 500 : Internal Server Error
- ✅ Consultez les logs Django
- ✅ Vérifiez que les migrations sont à jour

---

## 📝 Notes importantes

1. **Fichiers images** : Utilisez des fichiers JPG ou PNG de taille raisonnable (<5 MB)

2. **Scores** : 
   - `score_correspondance` doit être entre 0.0 et 1.0
   - `qualite` doit être entre 0 et 100

3. **Unicité des empreintes** : Un seul doigt par criminel (contrainte unique)

4. **Photo principale** : Une seule photo peut être principale par criminel

5. **Temps d'exécution** : En secondes avec décimales (ex: 2.5)

---

## 🎯 Données de test recommandées

### Pour les photos :
- **Qualité basse** : 30-50
- **Qualité moyenne** : 51-75
- **Qualité bonne** : 76-90
- **Qualité excellente** : 91-100

### Pour les scans :
- **Correspondance faible** : score < 0.60
- **Correspondance moyenne** : score 0.60-0.75
- **Correspondance bonne** : score 0.76-0.90
- **Correspondance excellente** : score > 0.90

---

## 📧 Support

Pour toute question, consultez la documentation complète dans `README.md`

