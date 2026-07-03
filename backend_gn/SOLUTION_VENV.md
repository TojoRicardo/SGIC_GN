# ✅ SOLUTION AU PROBLÈME VENV

## 🔍 Problème identifié

Le prompt `(venv)` s'affiche mais le Python utilisé est celui de Windows et non celui du venv.

**Python utilisé par défaut :**
```
C:\Users\Ricardo\AppData\Local\Microsoft\WindowsApps\...\python.exe
```

**Python du venv (correct) :**
```
D:\Gendarmerie National\backend_gn\venv\Scripts\python.exe
```

---

## ✅ SOLUTIONS

### Solution 1 : Utiliser le script de démarrage direct (RECOMMANDÉ)

```powershell
cd "D:\Gendarmerie National\backend_gn"
.\runserver.ps1
```

Ce script utilise directement le Python du venv, évitant les problèmes d'activation.

---

### Solution 2 : Corriger l'activation du venv

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Corriger l'activation
.\fix_venv.ps1

# Puis démarrer le serveur
.\venv\Scripts\python.exe manage.py runserver
```

---

### Solution 3 : Utiliser directement le Python du venv

**Sans activation du venv :**

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Utiliser directement le Python du venv
.\venv\Scripts\python.exe manage.py runserver
```

**Avec activation correcte :**

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Désactiver le venv actuel (si actif)
deactivate

# Réactiver proprement
.\venv\Scripts\Activate.ps1

# Vérifier que c'est le bon Python
python -c "import sys; print(sys.executable)"
# Doit afficher : D:\Gendarmerie National\backend_gn\venv\Scripts\python.exe

# Si c'est bon, démarrer le serveur
python manage.py runserver
```

---

## 🔧 Vérification rapide

### Vérifier quel Python est utilisé

```powershell
python -c "import sys; print(sys.executable)"
```

**Résultat attendu :**
```
D:\Gendarmerie National\backend_gn\venv\Scripts\python.exe
```

**Si ce n'est PAS ça :** Le venv n'est pas correctement activé.

---

## 📋 Scripts disponibles

1. **`runserver.ps1`** ⭐ RECOMMANDÉ
   - Utilise directement le Python du venv
   - Évite tous les problèmes d'activation

2. **`fix_venv.ps1`**
   - Corrige l'activation du venv
   - Crée un alias temporaire

3. **`start_server.ps1`**
   - Script complet avec vérifications
   - Peut échouer si l'activation ne fonctionne pas

---

## 💡 Pourquoi ce problème ?

PowerShell peut utiliser le Python du système même après l'activation du venv si :
- L'activation a échoué silencieusement
- Le PATH n'est pas correctement modifié
- Un alias ou une configuration interfère

**Solution :** Utiliser directement le chemin complet du Python du venv.

---

## ✅ Commande finale recommandée

```powershell
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\python.exe manage.py runserver
```

Cette commande fonctionne **TOUJOURS**, même si le venv n'est pas activé.

