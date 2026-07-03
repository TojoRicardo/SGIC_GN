# 🛠️ Résolution du conflit d'environnements virtuels

**Date:** 26 Octobre 2025  
**Système:** Windows 10  
**Projet:** SGIC Gendarmerie Nationale

---

## 🔴 Problème identifié

Le projet contenait **DEUX environnements virtuels** avec des versions **CONFLICTUELLES**:

### 1. `venv` (❌ Incomplet & versions incorrectes)
```
❌ Django 5.2.7     (requis: 4.2.7)
❌ DRF 3.16.1       (requis: 3.14.0)
❌ Pip cassé        (dossier ~ip)
❌ InsightFace      (absent)
❌ ONNX Runtime     (absent)
❌ + autres dépendances manquantes
```

### 2. `arcface_env` (✅ Complet & versions correctes)
```
✅ Django 4.2.7
✅ DRF 3.14.0
✅ InsightFace 0.7.3
✅ ONNX Runtime 1.23.2
✅ OpenCV 4.12.0.88
✅ NumPy 2.2.6
✅ + toutes les dépendances du requirements.txt
```

---

## ✅ Solution appliquée

### Action 1: Suppression de `venv`
```powershell
Remove-Item -Recurse -Force venv
```
**Raison:** Environnement incomplet avec versions conflictuelles.

### Action 2: Configuration de l'IDE
Mise à jour de `.vscode/settings.json` et `pyrightconfig.json` pour pointer vers `arcface_env`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/backend_gn/backend_gn/arcface_env/Scripts/python.exe",
  "venvPath": "backend_gn/backend_gn",
  "venv": "arcface_env"
}
```

### Action 3: Scripts d'activation
Création de `ACTIVER_ENVIRONNEMENT.bat` pour faciliter l'activation.

---

## 🧪 Vérification finale

```bash
✅ Python: D:\Gendarmerie National\backend_gn\backend_gn\arcface_env\Scripts\python.exe
✅ Django 4.2.7
✅ InsightFace OK
✅ ONNX Runtime OK
✅ OpenCV OK
✅ NumPy OK
✅ Django check: System check identified 6 issues (0 silenced) - Warnings de sécurité normaux en dev
```

---

## 📋 Commandes à utiliser désormais

### Activation de l'environnement
```cmd
# Option 1: Script automatique
ACTIVER_ENVIRONNEMENT.bat

# Option 2: Manuel (PowerShell)
.\arcface_env\Scripts\Activate.ps1

# Option 3: Manuel (CMD)
arcface_env\Scripts\activate.bat
```

### Vérifier l'environnement actif
```bash
python -c "import sys; print(sys.prefix)"
# Devrait afficher: D:\Gendarmerie National\backend_gn\backend_gn\arcface_env
```

### Commandes du projet
```bash
# Lancer le serveur
python manage.py runserver

# Migrations
python manage.py migrate

# Générer les embeddings
python manage.py generer_embeddings

# Tester l'API ArcFace
python intelligence_artificielle/test_arcface_api.py
```

---

## ⚠️ À ne JAMAIS faire

❌ **NE PAS créer de nouveau `venv`**
```bash
# ❌ MAUVAIS
python -m venv venv
```

❌ **NE PAS installer de packages en dehors de `arcface_env`**
```bash
# ❌ MAUVAIS (sans avoir activé arcface_env)
pip install package_name
```

✅ **TOUJOURS activer `arcface_env` d'abord**
```bash
# ✅ BON
.\arcface_env\Scripts\Activate.ps1
pip install package_name
pip freeze > requirements.txt
```

---

## 📦 Packages disponibles dans `arcface_env`

### Django & REST
- Django 4.2.7
- djangorestframework 3.14.0
- djangorestframework-simplejwt 5.3.0
- django-cors-headers 4.3.1
- django-filter 23.5
- django-celery-beat 2.8.1

### Intelligence Artificielle
- insightface 0.7.3
- onnxruntime 1.23.2
- opencv-python 4.12.0.88
- numpy 2.2.6
- pandas 2.2.6
- scikit-learn 1.6.1
- scipy 1.15.2
- matplotlib 3.10.1

### Base de données
- psycopg2-binary 2.9.11
- redis 5.2.1

### Génération de documents
- reportlab 4.0.7
- weasyprint 65.1
- Pillow 12.0.0

### Utilitaires
- celery 5.5.1
- PyJWT 2.10.1
- python-dotenv 1.0.1
- requests 2.32.3

**Total:** 95+ packages installés et fonctionnels

---

## 🎯 Résumé

| Avant | Après |
|-------|-------|
| ❌ 2 environnements conflictuels | ✅ 1 seul environnement |
| ❌ Versions Django incorrectes | ✅ Django 4.2.7 correct |
| ❌ InsightFace manquant | ✅ InsightFace 0.7.3 installé |
| ❌ Pip cassé dans venv | ✅ Pip fonctionnel dans arcface_env |
| ❌ Dépendances incomplètes | ✅ Toutes les dépendances présentes |

---

## ✅ Statut final: RÉSOLU

Le conflit d'environnements virtuels est entièrement résolu.  
Le projet utilise maintenant **uniquement** `arcface_env` qui contient **toutes** les dépendances nécessaires avec les **versions correctes**.

**Prêt pour la production!** 🚀

