# 🎨 GUIDE DES FORMATS DE RECONNAISSANCE FACIALE

## 📋 Vue d'ensemble

Plusieurs formats et styles sont disponibles pour la reconnaissance faciale selon vos besoins.

---

## 🎯 STYLES DISPONIBLES

### 1. 📊 Style PROFESSIONNEL (Analyse détaillée)

**Caractéristiques:**
- ✅ Rectangle vert autour de chaque visage
- ✅ Panneau d'informations détaillées
- ✅ Points faciaux (landmarks) marqués
- ✅ Score de qualité calculé (0-100%)
- ✅ Indicateur de conformité
- ✅ Dimensions du visage
- ✅ Bandeau d'informations en bas

**Utilisation:**
```python
from reconnaissance_faciale_web import ReconnaissanceFacialeWeb

rf = ReconnaissanceFacialeWeb()
resultats = rf.analyser_avec_annotations("photo.jpg", "resultat.jpg")
```

**Ou en ligne de commande:**
```bash
python demo_styles_reconnaissance.py photo.jpg
```

**Sortie:**
```
VISAGE #1
Dimension: 245x310px
Qualite: 85%
● CONFORME
```

---

### 2. 🎥 Style SURVEILLANCE (Système de sécurité)

**Caractéristiques:**
- ✅ En-tête "Gendarmerie Nationale"
- ✅ Timestamp automatique
- ✅ Coins de scan style militaire
- ✅ Croix de ciblage centrale
- ✅ Numérotation des sujets (SUJET #001, #002...)
- ✅ Panneau d'état en bas
- ✅ Thème vert sur fond sombre

**Utilisation:**
```python
rf = ReconnaissanceFacialeWeb()
resultats = rf.detection_multiple_style_surveillance("photo.jpg", "surveillance.jpg")
```

**Sortie:**
```
SYSTEME DE RECONNAISSANCE FACIALE - GENDARMERIE NATIONALE
TIMESTAMP: 2025-10-25 03:45:12

SUJET #001
SUJET #002

VISAGES DETECTES: 2
STATUT: ACTIF
MODE: SURVEILLANCE TEMPS REEL
```

---

### 3. ⚖️ Style COMPARAISON (Deux visages)

**Caractéristiques:**
- ✅ Deux images côte à côte
- ✅ Zone centrale avec résultat
- ✅ Flèches de connexion
- ✅ Indicateur MATCH / PAS DE MATCH
- ✅ Score de confiance en %
- ✅ Distance faciale
- ✅ Barre de progression visuelle
- ✅ Couleurs : Vert (match) / Rouge (pas de match)

**Utilisation:**
```python
rf = ReconnaissanceFacialeWeb()
resultats = rf.comparer_deux_visages_visuel("photo1.jpg", "photo2.jpg", "comparaison.jpg")
```

**Sortie:**
```
[Photo 1] → MATCH! ← [Photo 2]
         Confiance: 87.3%
         Distance: 0.3542
         [■■■■■■■■■□] 87%
```

---

## 🚀 DÉMARRAGE RAPIDE

### Installation

Tous les packages nécessaires sont déjà installés :
- ✅ face_recognition
- ✅ opencv-python
- ✅ numpy
- ✅ PIL

### Test rapide

```bash
# 1. Aller dans le dossier
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1

# 2. Tester avec une photo
python demo_styles_reconnaissance.py chemin\vers\photo.jpg

# 3. Comparer deux photos
python demo_styles_reconnaissance.py photo1.jpg photo2.jpg
```

---

## 📁 EXEMPLES DE RÉSULTATS

### Exemple 1 : Analyse Professionnel

```
Input:  photo.jpg (640x480px)
Output: style1_professionnel.jpg

Contenu:
┌─────────────────────────────────┐
│ VISAGE #1                       │
│ Dimension: 245x310px            │
│ Qualite: 85%                    │
│ ● CONFORME                      │
├─────────────────────────────────┤
│                                 │
│    [Rectangle vert + points]   │
│                                 │
├─────────────────────────────────┤
│ ANALYSE COMPLETE - 1 visage(s) │
│ Timestamp: 2025-10-25 15:30:45  │
└─────────────────────────────────┘
```

### Exemple 2 : Surveillance

```
Input:  scene.jpg (1920x1080px)
Output: style2_surveillance.jpg

Contenu:
┌─────────────────────────────────────────────────────┐
│ SYSTEME RECONNAISSANCE FACIALE - GENDARMERIE       │
│ TIMESTAMP: 2025-10-25 15:30:45                     │
├─────────────────────────────────────────────────────┤
│                                                     │
│   ┌─────┐  SUJET #001          ┌─────┐            │
│   │  +  │                       │  +  │            │
│   └─────┘                       └─────┘            │
│                   SUJET #002                       │
│                                                     │
├─────────────────────────────────────────────────────┤
│ VISAGES DETECTES: 2                                │
│ STATUT: ACTIF                                      │
│ MODE: SURVEILLANCE TEMPS REEL                      │
└─────────────────────────────────────────────────────┘
```

### Exemple 3 : Comparaison

```
Input:  photo1.jpg + photo2.jpg
Output: comparaison_visuelle.jpg

Contenu:
┌───────────┐  ┌─────────────┐  ┌───────────┐
│           │  │             │  │           │
│  Photo 1  │→→│   MATCH!    │←←│  Photo 2  │
│           │  │             │  │           │
│           │  │ Conf: 87.3% │  │           │
│           │  │ Dist: 0.354 │  │           │
│           │  │ [■■■■■■■■□] │  │           │
└───────────┘  └─────────────┘  └───────────┘
```

---

## 💡 CAS D'USAGE

### Cas 1 : Vérification d'identité

**Besoin:** Vérifier si une photo correspond à une personne du fichier

**Solution:** Style Comparaison
```bash
python demo_styles_reconnaissance.py suspect.jpg photo_identite.jpg
```

### Cas 2 : Analyse de scène

**Besoin:** Identifier tous les visages dans une photo de groupe

**Solution:** Style Professionnel
```bash
python demo_styles_reconnaissance.py photo_groupe.jpg
```

### Cas 3 : Surveillance vidéo

**Besoin:** Capturer et analyser des frames de vidéo

**Solution:** Style Surveillance
```bash
python demo_styles_reconnaissance.py frame_camera.jpg
```

---

## 🎨 PERSONNALISATION

### Modifier les couleurs

Dans `reconnaissance_faciale_web.py`, ligne ~70 :
```python
# Couleur du rectangle (BGR)
couleur = (0, 255, 0)  # Vert
couleur = (255, 0, 0)  # Bleu
couleur = (0, 0, 255)  # Rouge
```

### Modifier le seuil de qualité

Ligne ~30 :
```python
self.tolerance = 0.6  # Plus bas = plus strict
```

### Changer le modèle

Ligne ~31 :
```python
self.model = "hog"  # Rapide, moins précis
self.model = "cnn"  # Lent, plus précis
```

---

## 📊 TABLEAU COMPARATIF

| Caractéristique | Professionnel | Surveillance | Comparaison |
|----------------|---------------|--------------|-------------|
| Nombre de visages | Multiple | Multiple | 2 |
| Infos détaillées | ✅ | ⚠️ Basiques | ✅ |
| Score de qualité | ✅ | ❌ | ❌ |
| Landmarks | ✅ | ❌ | ❌ |
| Style visuel | Formel | Militaire | Analytique |
| Usage | Analyse | Monitoring | Vérification |
| Timestamp | ✅ | ✅ | ❌ |
| Bandeau d'infos | ✅ | ✅ | ❌ |

---

## 🔧 INTÉGRATION DJANGO

### Dans vos vues Django

```python
from reconnaissance_faciale_web import ReconnaissanceFacialeWeb

def analyser_photo(request):
    if request.method == 'POST':
        image_file = request.FILES['photo']
        
        # Sauvegarder temporairement
        temp_path = f'/tmp/{image_file.name}'
        with open(temp_path, 'wb+') as destination:
            for chunk in image_file.chunks():
                destination.write(chunk)
        
        # Analyser
        rf = ReconnaissanceFacialeWeb()
        resultats = rf.analyser_avec_annotations(temp_path, 'output.jpg')
        
        return JsonResponse(resultats)
```

### Dans l'API REST

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def reconnaissance_faciale_api(request):
    image = request.FILES.get('image')
    style = request.data.get('style', 'professionnel')
    
    rf = ReconnaissanceFacialeWeb()
    
    if style == 'surveillance':
        resultats = rf.detection_multiple_style_surveillance(image.path)
    else:
        resultats = rf.analyser_avec_annotations(image.path)
    
    return Response(resultats)
```

---

## ✅ CHECKLIST D'UTILISATION

Avant d'utiliser :

- [ ] Environnement virtuel activé
- [ ] Packages installés (face_recognition, opencv)
- [ ] Photo de bonne qualité (résolution > 200x200)
- [ ] Visage bien visible et éclairé
- [ ] Visage de face (pas de profil)

---

## 📞 EXEMPLES COMPLETS

### Script Python complet

```python
from reconnaissance_faciale_web import ReconnaissanceFacialeWeb

# Initialiser
rf = ReconnaissanceFacialeWeb()

# Style 1 : Analyse professionnelle
print("Analyse professionnelle...")
resultats = rf.analyser_avec_annotations(
    "ma_photo.jpg",
    "resultat_professionnel.jpg"
)
print(f"✅ {resultats['nombre_visages']} visage(s) détecté(s)")

# Style 2 : Surveillance
print("\nStyle surveillance...")
resultats = rf.detection_multiple_style_surveillance(
    "scene.jpg",
    "resultat_surveillance.jpg"
)
print(f"✅ Mode surveillance activé")

# Style 3 : Comparaison
print("\nComparaison...")
resultats = rf.comparer_deux_visages_visuel(
    "photo1.jpg",
    "photo2.jpg",
    "comparaison.jpg"
)
print(f"✅ Match: {resultats['correspondance']}")
print(f"   Confiance: {resultats['confiance']}%")
```

---

## 🎯 RÉSUMÉ

**3 styles professionnels disponibles:**

1. **PROFESSIONNEL** → Analyse détaillée avec scores
2. **SURVEILLANCE** → Style système de sécurité
3. **COMPARAISON** → Vérification d'identité

**Utilisation simple:**
```bash
python demo_styles_reconnaissance.py photo.jpg
```

**Tous les styles sont prêts à l'emploi !** ✨

