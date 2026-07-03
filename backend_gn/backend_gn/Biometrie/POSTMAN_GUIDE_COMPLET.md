# 🔧 Guide Postman - Résolution des erreurs JSON

## ⚠️ ERREUR : "JSON parse error"

Cette erreur signifie que vous utilisez **JSON** au lieu de **form-data** pour envoyer des fichiers.

---

## ✅ SOLUTION : Configuration correcte Postman

### 📸 **POUR CRÉER UNE PHOTO**

#### ❌ MAUVAISE CONFIGURATION (ne faites PAS ça)

```
POST http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Content-Type: application/json
Authorization: Token xxx

Body → raw → JSON:
{
  "criminel": 1,
  "type_photo": "face"
}
```

#### ✅ BONNE CONFIGURATION (faites ça)

```
POST http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Authorization: Token xxx
(PAS de Content-Type!)

Body → form-data:
criminel        | 1            | Text
type_photo      | face         | Text
image           | [Fichier]    | File ← TYPE FILE!
qualite         | 85           | Text
est_principale  | true         | Text
est_active      | true         | Text
```

---

## 📋 ÉTAPES DÉTAILLÉES POSTMAN

### Étape 1 : Ouvrir Postman et créer une nouvelle requête

1. Cliquez sur **"New"** → **"HTTP Request"**
2. Méthode : Sélectionnez **"POST"**
3. URL : `http://127.0.0.1:8000/api/biometrie/photos/`

### Étape 2 : Configurer les Headers

1. Cliquez sur l'onglet **"Headers"**
2. Ajoutez UNE SEULE ligne :
   - Key: `Authorization`
   - Value: `Token VOTRE_TOKEN_ICI`
3. ⚠️ **N'AJOUTEZ PAS** de ligne `Content-Type`

### Étape 3 : Configurer le Body

1. Cliquez sur l'onglet **"Body"**
2. Sélectionnez le **radio button "form-data"** (pas "raw" !)
3. Ajoutez les champs :

| KEY | VALUE | TYPE | COMMENT |
|-----|-------|------|---------|
| criminel | 1 | Text | ID du criminel |
| type_photo | face | Text | face, profil_gauche, profil_droit ou face_3_4 |
| image | [Cliquer "Select Files"] | **File** | ⚠️ TYPE = FILE ! |
| qualite | 85 | Text | Entre 0 et 100 |
| est_principale | true | Text | true ou false |
| est_active | true | Text | true ou false |

**IMPORTANT :** Pour le champ `image`, cliquez sur "Select Files" et choisissez une image JPG ou PNG.

### Étape 4 : Envoyer

Cliquez sur le bouton bleu **"Send"**

---

## 🧪 TESTS DANS L'ORDRE

### Test 1 : Connexion (obtenir le token)

```
POST http://127.0.0.1:8000/api/utilisateur/login/

Headers:
Content-Type: application/json

Body → raw → JSON:
{
  "username": "admin",
  "password": "admin123"
}
```

**Réponse attendue :**
```json
{
  "token": "abc123...",
  "user": {...}
}
```

✅ Copiez le token !

---

### Test 2 : Liste des photos (GET - pas de body)

```
GET http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Authorization: Token [COLLER_VOTRE_TOKEN]

Body:
Sélectionnez "none" (pas de body)
```

**Réponse attendue :**
```json
[]
```
(Liste vide car vous n'avez pas encore de photos)

✅ Si ça fonctionne, votre token est bon !

---

### Test 3 : Statistiques (GET - pas de body)

```
GET http://127.0.0.1:8000/api/biometrie/statistiques/globales/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body:
none
```

**Réponse attendue :**
```json
{
  "total_photos": 0,
  "total_empreintes": 0,
  "total_scans": 0,
  "scans_reussis": 0,
  "scans_echoues": 0,
  "taux_reussite": 0.0,
  "temps_moyen_scan": 0.0
}
```

✅ Si ça fonctionne, l'API est opérationnelle !

---

### Test 4 : Créer une photo (POST avec form-data)

```
POST http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body → form-data:
criminel: 1
type_photo: face
image: [Select Files → choisir une image]
qualite: 85
est_principale: true
est_active: true
```

**Réponse attendue :**
```json
{
  "id": 1,
  "criminel": 1,
  "criminel_nom": "...",
  "type_photo": "face",
  "image": "http://127.0.0.1:8000/media/...",
  ...
}
```

---

## 🔍 DÉBOGAGE : Vérifier le criminel

Si vous obtenez une erreur disant que le criminel n'existe pas :

```bash
cd "D:\Gendarmerie National\backend_gn\backend_gn"
python manage.py shell
```

Puis dans le shell Python :

```python
from Criminel.models import CriminalFicheCriminelle

# Lister tous les criminels
criminels = CriminalFicheCriminelle.objects.all()
print(f"Nombre de fiches : {criminels.count()}")
for c in criminels:
    print(f"ID: {c.id} - {c.nom} {c.prenom}")

# Si aucun criminel, créer un test
if criminels.count() == 0:
    test = CriminalFicheCriminelle.objects.create(
        nom="TEST",
        prenom="Demo",
        sexe="H"
    )
    print(f"Fiche test créée avec ID: {test.id}")
    print("Utilisez cet ID dans Postman !")
```

---

## 📊 TABLEAU RÉCAPITULATIF

| Endpoint | Méthode | Body Type | Content-Type Header | Authorization |
|----------|---------|-----------|---------------------|---------------|
| Login | POST | JSON (raw) | application/json | ❌ Non |
| Liste photos | GET | Aucun | ❌ Aucun | ✅ Token |
| Créer photo | POST | **form-data** | ❌ Auto | ✅ Token |
| Créer empreinte | POST | **form-data** | ❌ Auto | ✅ Token |
| Créer scan | POST | **form-data** | ❌ Auto | ✅ Token |
| Statistiques | GET | Aucun | ❌ Aucun | ✅ Token |
| Activer photo | POST | Aucun | ❌ Aucun | ✅ Token |

---

## 🎯 ERREURS COURANTES ET SOLUTIONS

### Erreur 1 : "JSON parse error"
**Cause :** Vous utilisez "raw → JSON" au lieu de "form-data"
**Solution :** Sélectionnez "form-data" dans l'onglet Body

### Erreur 2 : "Authentication credentials were not provided"
**Cause :** Pas de header Authorization
**Solution :** Ajoutez `Authorization: Token VOTRE_TOKEN`

### Erreur 3 : "Invalid pk '1' - object does not exist"
**Cause :** Le criminel avec l'ID 1 n'existe pas
**Solution :** Créez d'abord une fiche criminelle ou utilisez un ID existant

### Erreur 4 : "This field is required" (pour image)
**Cause :** Le fichier n'est pas sélectionné ou le type n'est pas "File"
**Solution :** Dans form-data, changez le type de "Text" à "File" pour le champ image

### Erreur 5 : "Method not allowed"
**Cause :** Mauvaise méthode HTTP (GET au lieu de POST)
**Solution :** Vérifiez la méthode dans le dropdown

---

## 💡 ASTUCE : Utiliser les variables Postman

1. Créez une variable d'environnement pour le token :
   - Cliquez sur l'icône engrenage (Settings)
   - Environments → Add
   - Nom : "Gendarmerie"
   - Variable : `auth_token`, Value : `votre_token`

2. Utilisez-la dans vos requêtes :
   ```
   Authorization: Token {{auth_token}}
   ```

---

## 📞 SUPPORT

Si l'erreur persiste :

1. Vérifiez que le serveur Django est démarré
2. Vérifiez les logs Django dans le terminal
3. Testez d'abord avec les requêtes GET (plus simples)
4. Vérifiez que vous avez bien sélectionné "form-data" et pas "raw"

---

## ✅ CHECKLIST FINALE

Avant d'envoyer une requête POST avec fichier :

- [ ] Méthode : POST
- [ ] URL correcte
- [ ] Header : Authorization: Token XXX
- [ ] Body : form-data (pas raw/JSON)
- [ ] Champ image : Type = File (pas Text)
- [ ] Fichier sélectionné
- [ ] ID criminel existe dans la base
- [ ] Serveur Django en cours d'exécution

