# 📦 Installation d'InsightFace (ArcFace)

## ⚠️ Problème de longueur de chemin sur Windows

L'installation d'InsightFace peut échouer sur Windows en raison de chemins de fichiers trop longs.

**Erreur typique:**
```
ERROR: Could not install packages due to an OSError: [WinError 206] Nom de fichier ou extension trop long
```

## 🔧 Solutions

### Option 1: Activer les chemins longs sur Windows (Recommandé)

1. **Via l'Éditeur de Registre:**
   - Appuyez sur `Win + R`, tapez `regedit`
   - Naviguez vers: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem`
   - Créez/modifiez la valeur DWORD `LongPathsEnabled` et mettez-la à `1`
   - Redémarrez l'ordinateur

2. **Via PowerShell (Admin):**
   ```powershell
   New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" `
   -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
   ```

3. **Installer ensuite:**
   ```bash
   pip install insightface onnxruntime
   ```

### Option 2: Utiliser l'environnement virtuel arcface_env (Solution temporaire)

Un environnement virtuel `arcface_env` existe déjà avec InsightFace installé.

**Pour l'utiliser:**

```bash
# Activer l'environnement
cd backend_gn/backend_gn
.\arcface_env\Scripts\activate

# Lancer Django avec cet environnement
python manage.py runserver
```

### Option 3: Installation manuelle dans un autre emplacement

1. **Créer un environnement virtuel à la racine:**
   ```bash
   cd D:\
   python -m venv gn_env
   .\gn_env\Scripts\activate
   ```

2. **Installer les dépendances:**
   ```bash
   pip install insightface onnxruntime opencv-python numpy django djangorestframework
   ```

3. **Lancer Django:**
   ```bash
   cd "D:\Gendarmerie National\backend_gn\backend_gn"
   D:\gn_env\Scripts\python manage.py runserver
   ```

### Option 4: Installation avec pip cache alternatif

```bash
pip install --no-cache-dir --target D:\libs insightface onnxruntime
```

Puis ajouter dans `settings.py`:
```python
import sys
sys.path.insert(0, 'D:\\libs')
```

## ✅ Vérifier l'installation

```python
python -c "from insightface.app import FaceAnalysis; print('✅ InsightFace installé correctement')"
```

## 📋 Dépendances complètes

```bash
pip install insightface onnxruntime opencv-python numpy
```

**Versions recommandées:**
- insightface >= 0.7.3
- onnxruntime >= 1.23.0
- opencv-python >= 4.8.0
- numpy >= 1.24.0

## 🚀 Après l'installation

1. **Appliquer la migration:**
   ```bash
   python manage.py migrate
   ```

2. **Générer les embeddings:**
   ```bash
   python manage.py generer_embeddings
   ```

3. **Tester l'API:**
   ```bash
   # Utiliser le script de test
   python intelligence_artificielle/test_arcface_api.py
   ```

## 📞 Support

Si le problème persiste, vous pouvez:

1. Installer sur un autre disque avec un chemin court (ex: `C:\gn_env`)
2. Utiliser WSL2 (Windows Subsystem for Linux)
3. Utiliser Docker (voir docker-compose.yml si disponible)

## 🔗 Ressources

- [InsightFace GitHub](https://github.com/deepinsight/insightface)
- [Windows Long Paths](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation)

