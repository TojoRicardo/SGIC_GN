# 🔧 Installation de face_recognition pour Windows

## ⚠️ Problème
`dlib` nécessite une compilation avec cmake, ce qui est complexe sur Windows.

---

## ✅ SOLUTION : Installer avec wheels pré-compilés

### **Méthode 1 : Via conda (RECOMMANDÉE)**

```bash
# 1. Installer Miniconda si pas déjà fait
# Télécharger: https://docs.conda.io/en/latest/miniconda.html

# 2. Créer environnement
conda create -n gendarmerie python=3.11
conda activate gendarmerie

# 3. Installer dlib via conda (pré-compilé)
conda install -c conda-forge dlib

# 4. Installer les autres packages
pip install face_recognition opencv-python pillow numpy django djangorestframework
```

### **Méthode 2 : Installer Visual Studio Build Tools**

```bash
# 1. Télécharger Visual Studio Build Tools
https://visualstudio.microsoft.com/fr/downloads/#build-tools-for-visual-studio-2022

# 2. Installer avec ces composants:
   - MSVC v143 - VS 2022 C++ x64/x86 build tools
   - Windows 10/11 SDK
   - C++ CMake tools for Windows

# 3. Redémarrer terminal et réessayer
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate
pip install dlib
pip install face_recognition opencv-python
```

### **Méthode 3 : Utiliser un wheel pré-compilé**

```bash
# 1. Télécharger le wheel dlib pour votre version Python
# https://github.com/z-mahmud22/Dlib_Windows_Python3.x/releases

# Exemple pour Python 3.11 (64-bit):
# dlib-19.24.1-cp311-cp311-win_amd64.whl

# 2. Installer le wheel
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate
pip install chemin/vers/dlib-19.24.1-cp311-cp311-win_amd64.whl

# 3. Installer face_recognition
pip install face_recognition opencv-python
```

---

## 🧪 VÉRIFICATION

```bash
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate
python -c "import face_recognition; import cv2; print('✅ TOUT EST INSTALLÉ !')"
```

Si vous voyez "✅ TOUT EST INSTALLÉ !", relancez le serveur Django et testez la reconnaissance faciale.

---

## 🔄 **Alternative Temporaire : Utiliser deepface au lieu de face_recognition**

Si vraiment vous n'arrivez pas à installer dlib :

```bash
pip install deepface tf-keras
```

Et modifiez le service de reconnaissance pour utiliser DeepFace (code fourni séparément).

---

## 🆘 BESOIN D'AIDE ?

**Option la plus simple** : Utiliser conda (Méthode 1)
**Option la plus rapide** : Wheel pré-compilé (Méthode 3)

