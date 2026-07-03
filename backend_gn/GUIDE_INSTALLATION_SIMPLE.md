# 🚀 Guide d'Installation Face Recognition - SIMPLE

## 📋 MÉTHODE 1 : Installation via wheel pré-compilé (RECOMMANDÉE)

### Étape 1 : Télécharger le wheel dlib

**Pour Python 3.11 (votre version)** :

1. Ouvrez ce lien dans votre navigateur :
```
https://drive.google.com/file/d/1l-8U0ZlZYLLVl6oeHkY8tJNe7KQHJZsF/view
```

2. Si ce lien ne fonctionne pas, cherchez sur Google :
```
"dlib 19.24 cp311 win_amd64 wheel download"
```

3. Téléchargez le fichier : `dlib-19.24.0-cp311-cp311-win_amd64.whl`

### Étape 2 : Installer

Ouvrez PowerShell dans le dossier où vous avez téléchargé le fichier :

```powershell
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate

# Installer dlib (remplacez le chemin par le vrai)
pip install C:\Users\VotreNom\Downloads\dlib-19.24.0-cp311-cp311-win_amd64.whl

# Installer face_recognition
pip install face_recognition opencv-python pillow numpy
```

### Étape 3 : Vérifier

```powershell
python -c "import face_recognition; import cv2; print('✅ SUCCÈS !')"
```

Si vous voyez "✅ SUCCÈS !", c'est bon ! Redémarrez le serveur Django.

---

## 📋 MÉTHODE 2 : Sans dlib - Utiliser deepface (Alternative)

Si dlib refuse absolument de s'installer :

```powershell
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate

# Augmenter le timeout
pip install --default-timeout=300 deepface tensorflow
```

**Attention** : tensorflow fait 300+ MB, ça prend du temps !

Une fois installé, je modifierai le code pour utiliser deepface à la place.

---

## 📋 MÉTHODE 3 : Copier le wheel depuis un autre projet

Si vous avez Python installé globalement :

```powershell
# Chercher si dlib est déjà installé ailleurs
pip list | findstr dlib

# Si trouvé, copier le package
# Puis installer dans votre venv
```

---

## 🆘 BESOIN D'AIDE ?

### Si "pip install" échoue avec timeout :

```powershell
# Essayer avec un miroir alternatif
pip install --default-timeout=300 --index-url https://pypi.tuna.tsinghua.edu.cn/simple face_recognition
```

### Si "CMake error" :

Installez Visual Studio Build Tools :
- https://visualstudio.microsoft.com/fr/downloads/
- Sélectionnez : "Build Tools for Visual Studio 2022"
- Installez avec : "C++ build tools"

### Si tout échoue :

1. Gardez le mode DÉMO actif
2. Testez l'interface complète
3. On installera face_recognition plus tard (ou on utilisera deepface)

---

## ✅ APRÈS INSTALLATION

1. Redémarrer le serveur Django :
```powershell
cd "d:\Gendarmerie National\backend_gn\backend_gn"
python manage.py runserver
```

2. Ajouter des photos biométriques :
```
http://localhost:8000/admin/Biometrie/biometriephoto/add/
```

3. Tester la reconnaissance :
- Rafraîchir la page
- Caméra démarre
- Votre visage est comparé avec les photos dans la base
- Résultats affichés en temps réel !

---

## 🎯 TÉLÉCHARGEMENTS DIRECTS

### Wheels dlib pré-compilés :

**Python 3.11** :
- https://github.com/pypa/wheel
- Chercher : dlib-19.24 cp311 win_amd64

**Python 3.10** :
- Même source, cp310

**Python 3.9** :
- Même source, cp309

---

## 💡 ASTUCE RAPIDE

Si vous voulez juste tester MAINTENANT sans installer quoi que ce soit :

Le **mode DÉMO est déjà activé** ! Il simule la reconnaissance. L'interface fonctionne à 100%, vous pouvez :
- Tester le workflow complet
- Voir comment ça s'affiche
- Former votre équipe
- Préparer vos procédures

Puis installez `face_recognition` quand vous avez le temps. 😊

