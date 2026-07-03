# Module Biométrique - Gendarmerie Nationale

## 📋 Vue d'ensemble

Le module Biométrique gère les données biométriques des criminels, incluant :
- Photos biométriques (visage, profils)
- Empreintes digitales
- Résultats de scans et reconnaissance biométrique
- Statistiques du système biométrique

## 🗂️ Modèles de données

### 1. BiometriePhoto

Stocke les photos biométriques des criminels pour la reconnaissance faciale.

**Champs principaux :**
- `criminel` : Lien vers la fiche criminelle
- `image` : Fichier image de la photo
- `type_photo` : Type (face, profil_gauche, profil_droit, face_3_4)
- `qualite` : Score de qualité (0-100)
- `encodage_facial` : Encodage biométrique pour la reconnaissance (JSON)
- `est_principale` : Indique si c'est la photo principale
- `est_active` : Indique si la photo est utilisable pour la reconnaissance

### 2. BiometrieEmpreinte

Stocke les empreintes digitales pour la reconnaissance dactyloscopique.

**Champs principaux :**
- `criminel` : Lien vers la fiche criminelle
- `image` : Image de l'empreinte
- `doigt` : Doigt concerné (10 choix possibles)
- `type_empreinte` : Classification (arche, boucle, verticille, composite)
- `qualite` : Score de qualité (0-100)
- `minuties` : Points caractéristiques de l'empreinte (JSON)
- `nombre_minuties` : Nombre de minuties détectées
- `encodage_empreinte` : Encodage pour la reconnaissance (JSON)
- `est_active` : Indique si l'empreinte est utilisable

**Contrainte :** Une seule empreinte par doigt et par criminel (`unique_together`)

### 3. BiometrieScanResultat

Stocke les résultats des scans et comparaisons biométriques.

**Champs principaux :**
- `type_scan` : Type (facial, empreinte)
- `image_source` : Image utilisée pour la recherche
- `criminel_correspondant` : Criminel identifié (nullable)
- `score_correspondance` : Score de similarité (0.0 à 1.0)
- `seuil_confiance` : Seuil minimal pour une correspondance valide
- `resultats_json` : Détails complets des résultats (JSON)
- `nombre_comparaisons` : Nombre de comparaisons effectuées
- `temps_execution` : Durée du scan en secondes
- `statut` : Statut (en_cours, termine, echec)

**Méthode :** `est_correspondance_valide()` vérifie si le score dépasse le seuil

## 🚀 API Endpoints

### Photos Biométriques

```
GET    /api/biometrie/photos/                      # Liste toutes les photos
POST   /api/biometrie/photos/                      # Créer une nouvelle photo
GET    /api/biometrie/photos/{id}/                 # Détails d'une photo
PUT    /api/biometrie/photos/{id}/                 # Modifier une photo
DELETE /api/biometrie/photos/{id}/                 # Supprimer une photo
GET    /api/biometrie/photos/par_criminel/         # Photos d'un criminel (param: criminel_id)
POST   /api/biometrie/photos/{id}/definir_principale/  # Définir comme photo principale
POST   /api/biometrie/photos/{id}/activer/         # Activer une photo
POST   /api/biometrie/photos/{id}/desactiver/      # Désactiver une photo
```

**Paramètres de filtrage :**
- `criminel` : ID du criminel
- `type` : Type de photo (face, profil_gauche, profil_droit, face_3_4)

### Empreintes Digitales

```
GET    /api/biometrie/empreintes/                  # Liste toutes les empreintes
POST   /api/biometrie/empreintes/                  # Créer une nouvelle empreinte
GET    /api/biometrie/empreintes/{id}/             # Détails d'une empreinte
PUT    /api/biometrie/empreintes/{id}/             # Modifier une empreinte
DELETE /api/biometrie/empreintes/{id}/             # Supprimer une empreinte
GET    /api/biometrie/empreintes/par_criminel/     # Empreintes d'un criminel (param: criminel_id)
POST   /api/biometrie/empreintes/{id}/activer/     # Activer une empreinte
POST   /api/biometrie/empreintes/{id}/desactiver/  # Désactiver une empreinte
GET    /api/biometrie/empreintes/statistiques_main/  # Stats par main (droite/gauche)
```

**Paramètres de filtrage :**
- `criminel` : ID du criminel
- `doigt` : Type de doigt

### Résultats de Scans

```
GET    /api/biometrie/scans/                       # Liste tous les scans
POST   /api/biometrie/scans/                       # Créer un nouveau scan
GET    /api/biometrie/scans/{id}/                  # Détails d'un scan
PUT    /api/biometrie/scans/{id}/                  # Modifier un scan
DELETE /api/biometrie/scans/{id}/                  # Supprimer un scan
GET    /api/biometrie/scans/statistiques/          # Statistiques globales des scans
GET    /api/biometrie/scans/recents/               # Scans récents (param: limit)
POST   /api/biometrie/scans/{id}/marquer_termine/  # Marquer comme terminé
POST   /api/biometrie/scans/{id}/marquer_echec/    # Marquer comme échoué
```

**Paramètres de filtrage :**
- `type` : Type de scan (facial, empreinte)
- `statut` : Statut (en_cours, termine, echec)
- `criminel` : ID du criminel correspondant
- `valide` : true pour filtrer les correspondances valides

### Statistiques

```
GET    /api/biometrie/statistiques/globales/       # Statistiques globales du système
```

**Retourne :**
- Total de photos, empreintes, scans
- Taux de réussite des scans
- Temps moyen d'exécution

## 📊 Exemples d'utilisation

### Créer une photo biométrique

```javascript
POST /api/biometrie/photos/
Content-Type: multipart/form-data

{
  "criminel": 1,
  "type_photo": "face",
  "image": <fichier>,
  "qualite": 85,
  "est_principale": true,
  "est_active": true,
  "notes": "Photo prise lors de l'arrestation"
}
```

### Créer une empreinte digitale

```javascript
POST /api/biometrie/empreintes/
Content-Type: multipart/form-data

{
  "criminel": 1,
  "doigt": "index_droit",
  "image": <fichier>,
  "type_empreinte": "boucle",
  "qualite": 90,
  "nombre_minuties": 45,
  "est_active": true
}
```

### Enregistrer un résultat de scan

```javascript
POST /api/biometrie/scans/
Content-Type: multipart/form-data

{
  "type_scan": "facial",
  "image_source": <fichier>,
  "criminel_correspondant": 1,
  "score_correspondance": 0.92,
  "seuil_confiance": 0.75,
  "nombre_comparaisons": 150,
  "temps_execution": 2.5,
  "statut": "termine",
  "resultats_json": "{\"details\": \"...\"}"
}
```

### Récupérer toutes les photos d'un criminel

```javascript
GET /api/biometrie/photos/par_criminel/?criminel_id=1
```

### Obtenir les statistiques globales

```javascript
GET /api/biometrie/statistiques/globales/

Response:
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

## 🔒 Permissions

Toutes les endpoints nécessitent une authentification (`IsAuthenticated`).

## 🎨 Interface d'administration Django

Le module inclut une interface d'administration complète avec :

### BiometriePhotoAdmin
- Aperçu des images (miniature et grande taille)
- Filtres par type, statut principal, statut actif
- Actions groupées : activer, désactiver, définir comme principale
- Affichage de la qualité et des informations du fichier

### BiometrieEmpreinteAdmin
- Aperçu des empreintes
- Filtres par doigt, type d'empreinte, statut actif
- Classification dactyloscopique
- Affichage des minuties et qualité
- Actions groupées : activer, désactiver

### BiometrieScanResultatAdmin
- Visualisation des scores avec barres de progression
- Filtres par type, statut, correspondance valide
- Affichage des performances (temps, comparaisons)
- Actions groupées : marquer comme terminé, marquer comme échoué
- Indicateurs visuels pour les correspondances valides

## 📝 Migrations

Après avoir modifié les modèles, exécutez :

```bash
cd backend_gn/backend_gn
python manage.py makemigrations Biometrie
python manage.py migrate Biometrie
```

## 🔧 Configuration requise

### Dépendances Python
```
Django>=4.0
djangorestframework
Pillow  # Pour le traitement des images
```

### Paramètres Django

Assurez-vous que dans `settings.py` :

```python
INSTALLED_APPS = [
    ...
    'Biometrie',
    ...
]

# Configuration des médias
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### Structure des répertoires média

Le système crée automatiquement ces répertoires :
```
media/
  └── biometrie/
      ├── photos/          # Photos biométriques
      ├── empreintes/      # Empreintes digitales
      └── scans/           # Images sources des scans
```

## 🧪 Tests recommandés

1. **Test de création de photo** : Vérifier l'upload et le calcul de la taille
2. **Test de photo principale** : S'assurer qu'une seule photo est principale par criminel
3. **Test d'unicité d'empreinte** : Vérifier la contrainte unique_together
4. **Test de validation de score** : Vérifier que le score reste entre 0.0 et 1.0
5. **Test de correspondance valide** : Vérifier la méthode `est_correspondance_valide()`

## 📚 Notes techniques

### Encodages biométriques

Les champs `encodage_facial` et `encodage_empreinte` stockent les données biométriques au format JSON. Ces encodages sont générés par des algorithmes d'IA et utilisés pour les comparaisons rapides.

### Calcul de la qualité

La qualité (0-100) est calculée selon :
- **Photos** : Résolution, luminosité, netteté, position du visage
- **Empreintes** : Clarté des crêtes, nombre de minuties, couverture

### Performance des scans

Le système enregistre :
- Nombre de comparaisons effectuées
- Temps d'exécution total
- Moyenne par comparaison

Ces métriques permettent d'optimiser les algorithmes de recherche.

## 🆘 Dépannage

### Erreur : "unique constraint failed"
- Vérifiez qu'il n'existe pas déjà une empreinte pour ce doigt et ce criminel

### Photo principale non mise à jour
- Le système désactive automatiquement les autres photos principales lors de la sauvegarde

### Scores incohérents
- Vérifiez que `score_correspondance` est entre 0.0 et 1.0
- Vérifiez que `seuil_confiance` est correctement configuré

## 📧 Support

Pour toute question ou problème, contactez l'équipe de développement.

