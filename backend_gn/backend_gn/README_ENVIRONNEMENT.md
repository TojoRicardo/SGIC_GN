# 🔧 Configuration de l'environnement

## ✅ Environnement unique : `arcface_env`

Le projet utilise **UN SEUL** environnement virtuel: `arcface_env`

### Pourquoi un seul environnement ?

L'environnement `venv` a été supprimé car il contenait:
- ❌ Django 5.2.7 (au lieu de 4.2.7 requis)
- ❌ djangorestframework 3.16.1 (au lieu de 3.14.0 requis)
- ❌ Pip cassé
- ❌ Dépendances manquantes (InsightFace, etc.)

L'environnement `arcface_env` contient **toutes les dépendances correctes**.

## 🚀 Activation de l'environnement

### Windows (PowerShell)
```powershell
cd "D:\Gendarmerie National\backend_gn\backend_gn"
.\arcface_env\Scripts\Activate.ps1
```

### Windows (CMD)
```cmd
cd "D:\Gendarmerie National\backend_gn\backend_gn"
arcface_env\Scripts\activate.bat
```

### Ou utilisez le script d'activation
```cmd
ACTIVER_ENVIRONNEMENT.bat
```

## 📦 Packages installés

✅ **Django 4.2.7**  
✅ **Django REST Framework 3.14.0**  
✅ **InsightFace 0.7.3** (reconnaissance faciale ArcFace)  
✅ **ONNX Runtime 1.23.2**  
✅ **OpenCV 4.12.0.88**  
✅ **NumPy 2.2.6**  
✅ **Pillow 12.0.0**  
✅ **Pandas, Scikit-learn, Scipy, Matplotlib**  
✅ **Celery, Redis**  
✅ **PostgreSQL (psycopg2)**  
✅ **ReportLab, WeasyPrint**  
✅ **Toutes les autres dépendances du requirements.txt**

## 🧪 Vérifier l'environnement

```bash
# Vérifier que l'environnement est actif
python -c "import sys; print(sys.prefix)"
# Devrait afficher: D:\Gendarmerie National\backend_gn\backend_gn\arcface_env

# Vérifier Django
python -c "import django; print(django.VERSION)"
# Devrait afficher: (4, 2, 7, 'final', 0)

# Vérifier InsightFace
python -c "import insightface; print('InsightFace OK')"
# Devrait afficher: InsightFace OK

# Vérifier le projet Django
python manage.py check
# Devrait afficher: System check identified no issues (0 silenced).
```

## ⚠️ Important

**NE PAS créer de nouveau `venv`**

Si vous voyez `(venv)` dans votre terminal au lieu de `(arcface_env)`:

1. Désactiver venv: `deactivate`
2. Activer arcface_env: `.\arcface_env\Scripts\Activate.ps1`

## 🛠️ Maintenance

### Installer un nouveau package

```bash
# Activer l'environnement
.\arcface_env\Scripts\Activate.ps1

# Installer le package
pip install nom_du_package

# Mettre à jour requirements.txt
pip freeze > requirements.txt
```

### Réinstaller les dépendances (si nécessaire)

```bash
# Activer l'environnement
.\arcface_env\Scripts\Activate.ps1

# Réinstaller toutes les dépendances
pip install -r requirements.txt
```

## 🎯 Commandes fréquentes

```bash
# Lancer le serveur
python manage.py runserver

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Générer les embeddings faciaux
python manage.py generer_embeddings

# Tester l'API ArcFace
python intelligence_artificielle/test_arcface_api.py
```

## ✅ Tout est prêt !

L'environnement `arcface_env` est correctement configuré et contient toutes les dépendances nécessaires pour le projet SGIC de la Gendarmerie Nationale.

