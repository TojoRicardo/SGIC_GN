# 🔍 Comment Tester avec Deux Visages

## ✅ Script Prêt à l'Emploi

J'ai créé un script simple : **`comparer_deux_visages.py`**

---

## 🚀 Utilisation Rapide

### Étape 1 : Préparez Deux Photos

Vous avez besoin de **2 photos contenant des visages**. Par exemple :
- 📸 Une photo d'identité
- 📸 Un selfie
- 📸 Deux photos de personnes différentes

**Important :** Les photos du dossier `backend_gn/media/biometrie/photos/` que nous avons testées ne contiennent **pas de visages** (ce sont des images de paysages ou autres).

### Étape 2 : Placez Vos Photos

Copiez vos deux photos dans le dossier :
```
D:\Gendarmerie National\backend_gn\
```

Exemple :
- `D:\Gendarmerie National\backend_gn\personne1.jpg`
- `D:\Gendarmerie National\backend_gn\personne2.jpg`

### Étape 3 : Lancez le Test

```bash
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1
python comparer_deux_visages.py personne1.jpg personne2.jpg
```

---

## 📋 Exemple de Résultat

Quand vous testez avec de vraies photos de visages, vous verrez :

```
🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍
COMPARAISON DE DEUX VISAGES
🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍🔍

📸 Photo 1: personne1.jpg
📸 Photo 2: personne2.jpg

1️⃣  Chargement des images...
   ✅ Images chargées

2️⃣  Détection des visages...
   ✅ Photo 1: 1 visage(s) détecté(s)
   ✅ Photo 2: 1 visage(s) détecté(s)

3️⃣  Encodage des caractéristiques faciales...
   ✅ Encodages générés (128 dimensions chacun)

4️⃣  Comparaison des visages...

============================================================
📊 RÉSULTATS DE LA COMPARAISON
============================================================

🎯 Distance faciale    : 0.3542
🎯 Score de confiance  : 64.58%
🎯 Seuil de référence  : 0.6000 (60%)
🎯 Correspondance      : ✅ OUI

------------------------------------------------------------
💡 INTERPRÉTATION:
------------------------------------------------------------
⚠️  CORRESPONDANCE POSSIBLE
   → Ressemblance détectée, mais incertaine
   → Vérification manuelle recommandée

📊 Visualisation du score:
   0% [████████████████████████████████░░░░░░░░░░░░░░░░░░] 100%
                             ↑ 64.6%

============================================================
✅ ANALYSE TERMINÉE
============================================================
```

---

## 🎯 Où Trouver des Photos de Test ?

### Option 1 : Vos Propres Photos
- Selfies
- Photos d'identité
- Photos de famille

### Option 2 : Photos en Ligne
Cherchez "portrait photo" sur Google Images et téléchargez-en quelques-unes pour tester.

### Option 3 : Prendre une Photo avec Webcam
```python
import cv2

# Ouvrir la webcam
cam = cv2.VideoCapture(0)

# Prendre une photo
ret, frame = cam.read()
cv2.imwrite("ma_photo.jpg", frame)
cam.release()

print("Photo sauvegardée : ma_photo.jpg")
```

---

## 💡 Conseils pour de Bons Résultats

### ✅ Photos Idéales
- 👤 Visage de **face** (pas de profil)
- 💡 **Bonne luminosité**
- 📐 Résolution minimum **200x200 pixels**
- 🎯 Visage **bien centré**
- 👁️ Yeux **visibles et ouverts**

### ❌ À Éviter
- 📸 Photos **floues**
- 🌑 Photos trop **sombres**
- 👤 **Profil** ou angle extrême
- 🎭 Visage **partiellement caché**
- 👓 **Lunettes de soleil**, masques

---

## 🔧 Commandes Disponibles

### Comparer Deux Visages
```bash
python comparer_deux_visages.py photo1.jpg photo2.jpg
```

### Analyser Une Seule Photo
```bash
python exemple_simple_reconnaissance.py photo.jpg
```

### Test Complet
```bash
python backend_gn\test_reconnaissance_faciale.py photo1.jpg photo2.jpg
```

---

## ❓ Dépannage

### Problème : "Aucun visage détecté"

**Causes :**
- La photo ne contient pas de visage
- Le visage est trop petit
- Mauvaise qualité de photo
- Photo de profil

**Solutions :**
1. Vérifiez visuellement que la photo contient un visage
2. Utilisez une photo de meilleure qualité
3. Assurez-vous que le visage est de face

### Problème : Les photos 4k.jpg ne fonctionnent pas

**Raison :** Ces photos ne contiennent pas de visages humains. Ce sont probablement des images de paysages ou d'objets.

**Solution :** Utilisez de vraies photos de visages humains.

---

## 📊 Interprétation des Scores

| Score | Signification | Confiance |
|-------|---------------|-----------|
| **90-100%** | Quasi-certitude | ✅✅✅ Même personne |
| **70-90%** | Forte probabilité | ✅✅ Très probablement même personne |
| **50-70%** | Ressemblance | ⚠️ Vérification recommandée |
| **30-50%** | Faible ressemblance | ❌ Probablement différentes |
| **0-30%** | Aucune ressemblance | ❌❌ Personnes différentes |

---

## ✅ Résumé

1. ✅ **Script prêt** : `comparer_deux_visages.py`
2. ✅ **Packages installés** : dlib, face_recognition, opencv
3. ⚠️ **Besoin de vraies photos** avec des visages humains
4. 📸 **Testez avec vos propres photos** pour de vrais résultats

---

## 🎯 Prochaine Étape

**Testez avec VOS PROPRES PHOTOS !**

```bash
# 1. Copiez deux photos avec des visages dans le dossier
# 2. Activez l'environnement
.\venv\Scripts\Activate.ps1

# 3. Testez !
python comparer_deux_visages.py ma_photo1.jpg ma_photo2.jpg
```

**C'est aussi simple que ça !** 🚀

