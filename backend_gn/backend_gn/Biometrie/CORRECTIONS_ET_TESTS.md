# ✅ Corrections et Tests - API Biométrique

## 🔧 Corrections effectuées

### 1. ✅ Migrations appliquées
- Tous les nouveaux champs créés dans la base de données
- Tables `biometrie_photo`, `biometrie_empreinte`, `biometrie_scan_resultat` mises à jour

### 2. ✅ ViewSet Statistiques corrigé
- Ajout de la méthode `list()` pour l'endpoint principal
- L'endpoint `/api/biometrie/statistiques/` fonctionne maintenant

### 3. ✅ Pas d'erreurs de linting
- Code conforme aux standards Python/Django
- Aucune erreur système détectée

---

## 🎯 URLS CORRECTES DE L'API

### 📊 Statistiques (les 2 fonctionnent)
```
GET http://127.0.0.1:8000/api/biometrie/statistiques/
GET http://127.0.0.1:8000/api/biometrie/statistiques/globales/
```

### 📸 Photos
```
GET    http://127.0.0.1:8000/api/biometrie/photos/
POST   http://127.0.0.1:8000/api/biometrie/photos/
GET    http://127.0.0.1:8000/api/biometrie/photos/1/
PUT    http://127.0.0.1:8000/api/biometrie/photos/1/
DELETE http://127.0.0.1:8000/api/biometrie/photos/1/
GET    http://127.0.0.1:8000/api/biometrie/photos/par_criminel/?criminel_id=1
POST   http://127.0.0.1:8000/api/biometrie/photos/1/definir_principale/
POST   http://127.0.0.1:8000/api/biometrie/photos/1/activer/
POST   http://127.0.0.1:8000/api/biometrie/photos/1/desactiver/
```

### 👆 Empreintes
```
GET    http://127.0.0.1:8000/api/biometrie/empreintes/
POST   http://127.0.0.1:8000/api/biometrie/empreintes/
GET    http://127.0.0.1:8000/api/biometrie/empreintes/1/
PUT    http://127.0.0.1:8000/api/biometrie/empreintes/1/
DELETE http://127.0.0.1:8000/api/biometrie/empreintes/1/
GET    http://127.0.0.1:8000/api/biometrie/empreintes/par_criminel/?criminel_id=1
GET    http://127.0.0.1:8000/api/biometrie/empreintes/statistiques_main/
POST   http://127.0.0.1:8000/api/biometrie/empreintes/1/activer/
POST   http://127.0.0.1:8000/api/biometrie/empreintes/1/desactiver/
```

### 🔍 Scans
```
GET    http://127.0.0.1:8000/api/biometrie/scans/
POST   http://127.0.0.1:8000/api/biometrie/scans/
GET    http://127.0.0.1:8000/api/biometrie/scans/1/
PUT    http://127.0.0.1:8000/api/biometrie/scans/1/
DELETE http://127.0.0.1:8000/api/biometrie/scans/1/
GET    http://127.0.0.1:8000/api/biometrie/scans/statistiques/
GET    http://127.0.0.1:8000/api/biometrie/scans/recents/?limit=10
POST   http://127.0.0.1:8000/api/biometrie/scans/1/marquer_termine/
POST   http://127.0.0.1:8000/api/biometrie/scans/1/marquer_echec/
```

---

## 🧪 TESTS POSTMAN - DANS L'ORDRE

### Test 1 : Login (obtenir le token)

```
POST http://127.0.0.1:8000/api/utilisateur/login/

Headers:
Content-Type: application/json

Body → raw → JSON:
{
  "username": "admin",
  "password": "votre_mot_de_passe"
}
```

⚠️ **IMPORTANT :** 
- Utilisez **"raw"** et **"JSON"** pour le login uniquement
- Copiez le token de la réponse

**Réponse attendue :**
```json
{
  "token": "abc123xyz456...",
  "user": {
    "id": 1,
    "username": "admin",
    ...
  }
}
```

---

### Test 2 : Statistiques (GET sans body)

```
GET http://127.0.0.1:8000/api/biometrie/statistiques/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body:
none (sélectionnez "none")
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

✅ Si ça fonctionne, votre token est valide !

---

### Test 3 : Liste des photos (GET)

```
GET http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body:
none
```

**Réponse attendue :**
```json
[]
```

✅ Liste vide car vous n'avez pas encore de photos

---

### Test 4 : Créer une photo (POST avec form-data)

⚠️ **ATTENTION :** N'utilisez PAS JSON ici, utilisez form-data !

```
POST http://127.0.0.1:8000/api/biometrie/photos/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body → form-data (PAS raw/JSON !):
┌─────────────────┬──────────────┬──────┐
│ Key             │ Value        │ Type │
├─────────────────┼──────────────┼──────┤
│ criminel        │ 1            │ Text │
│ type_photo      │ face         │ Text │
│ image           │ [Fichier]    │ File │
│ qualite         │ 85           │ Text │
│ est_principale  │ true         │ Text │
│ est_active      │ true         │ Text │
└─────────────────┴──────────────┴──────┘
```

**Types de photos disponibles :**
- `face`
- `profil_gauche`
- `profil_droit`
- `face_3_4`

---

### Test 5 : Créer une empreinte (POST avec form-data)

```
POST http://127.0.0.1:8000/api/biometrie/empreintes/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body → form-data:
┌──────────────────┬──────────────┬──────┐
│ Key              │ Value        │ Type │
├──────────────────┼──────────────┼──────┤
│ criminel         │ 1            │ Text │
│ doigt            │ index_droit  │ Text │
│ image            │ [Fichier]    │ File │
│ type_empreinte   │ boucle       │ Text │
│ qualite          │ 90           │ Text │
│ est_active       │ true         │ Text │
└──────────────────┴──────────────┴──────┘
```

**Doigts disponibles :**
- Main droite: `pouce_droit`, `index_droit`, `majeur_droit`, `annulaire_droit`, `auriculaire_droit`
- Main gauche: `pouce_gauche`, `index_gauche`, `majeur_gauche`, `annulaire_gauche`, `auriculaire_gauche`

**Types d'empreintes :**
- `arche`, `boucle`, `verticille`, `composite`

---

### Test 6 : Créer un scan (POST avec form-data)

```
POST http://127.0.0.1:8000/api/biometrie/scans/

Headers:
Authorization: Token [VOTRE_TOKEN]

Body → form-data:
┌────────────────────────┬──────────────────────┬──────┐
│ Key                    │ Value                │ Type │
├────────────────────────┼──────────────────────┼──────┤
│ type_scan              │ facial               │ Text │
│ image_source           │ [Fichier]            │ File │
│ criminel_correspondant │ 1                    │ Text │
│ score_correspondance   │ 0.92                 │ Text │
│ seuil_confiance        │ 0.75                 │ Text │
│ nombre_comparaisons    │ 150                  │ Text │
│ temps_execution        │ 2.5                  │ Text │
│ statut                 │ termine              │ Text │
│ resultats_json         │ {"matches":[{"id":1}]}│ Text │
└────────────────────────┴──────────────────────┴──────┘
```

---

## 🐛 RÉSOLUTION DES ERREURS FRÉQUENTES

### Erreur : 404 Not Found

**Causes possibles :**
1. URL incorrecte
2. Serveur Django non démarré
3. Application non dans INSTALLED_APPS

**Solution :**
```bash
# Vérifier que le serveur tourne
python manage.py runserver

# Vérifier les URLs disponibles
python manage.py show_urls

# Tester l'endpoint racine
GET http://127.0.0.1:8000/
```

---

### Erreur : 400 Bad Request (login)

**Cause :** Données JSON mal formatées

**Solution :**
1. Vérifiez que vous utilisez **"raw" → "JSON"** pour le login
2. Vérifiez le format JSON :
```json
{
  "username": "admin",
  "password": "admin123"
}
```
3. Pas d'espaces ou caractères supplémentaires
4. Pas de virgule après le dernier élément

---

### Erreur : "JSON parse error"

**Cause :** Vous utilisez JSON au lieu de form-data pour upload de fichier

**Solution :**
- Pour **CRÉER** photo/empreinte/scan : utilisez **form-data**
- Pour **LOGIN** : utilisez **raw → JSON**
- Pour **GET** : pas de body

---

### Erreur : 401 Unauthorized

**Cause :** Token manquant ou invalide

**Solution :**
1. Vérifiez que le header est présent :
   ```
   Authorization: Token abc123xyz...
   ```
2. Pas d'espace supplémentaire
3. Le mot "Token" (avec majuscule) suivi d'un espace
4. Refaites le login si le token a expiré

---

### Erreur : Invalid pk - object does not exist

**Cause :** Le criminel avec cet ID n'existe pas

**Solution :**
```bash
# Vérifier les criminels existants
cd "D:\Gendarmerie National\backend_gn\backend_gn"
python manage.py shell
```

```python
from Criminel.models import CriminalFicheCriminelle

# Lister tous
criminels = CriminalFicheCriminelle.objects.all()
for c in criminels:
    print(f"ID: {c.id} - {c.nom} {c.prenom}")

# Créer un test si besoin
if criminels.count() == 0:
    test = CriminalFicheCriminelle.objects.create(
        nom="TEST",
        prenom="Demo",
        sexe="H"
    )
    print(f"Créé avec ID: {test.id}")
```

---

## 📋 CHECKLIST AVANT CHAQUE TEST

- [ ] Serveur Django démarré (`python manage.py runserver`)
- [ ] Token d'authentification obtenu (via login)
- [ ] Header Authorization présent
- [ ] Pour POST avec fichier : **form-data** (pas JSON)
- [ ] Pour GET : **aucun body** (sélectionner "none")
- [ ] ID criminel existe dans la base
- [ ] URL correctement écrite (sans fautes de frappe)

---

## ✅ TOUT FONCTIONNE !

Si vous suivez ce guide étape par étape :
1. ✅ Login réussi → vous avez le token
2. ✅ Statistiques affichées → l'API fonctionne
3. ✅ Liste photos vide → les endpoints sont OK
4. ✅ Création photo → form-data configuré correctement

🎉 **L'API Biométrique est opérationnelle !**

---

## 📞 SUPPORT

Si vous rencontrez toujours des problèmes :

1. Vérifiez les logs Django dans le terminal
2. Testez d'abord les endpoints GET (plus simples)
3. Utilisez l'interface Admin Django pour vérifier les données
4. Consultez `POSTMAN_GUIDE_COMPLET.md` pour plus de détails

---

## 🚀 PROCHAINES ÉTAPES

1. Créer plusieurs fiches criminelles de test
2. Ajouter des photos biométriques
3. Enregistrer les empreintes (10 doigts)
4. Tester la reconnaissance avec des scans
5. Consulter les statistiques

Bon développement ! 🎯

