# Instructions pour redémarrer le serveur Django

## Problème de synchronisation CORS

Si les modifications CORS ne sont pas appliquées, suivez ces étapes :

### 1. Arrêter le serveur Django actuel
- Appuyez sur `Ctrl+C` dans le terminal où le serveur Django tourne
- Ou fermez le terminal

### 2. Vider le cache Python (optionnel mais recommandé)
```bash
# Windows PowerShell
cd backend_gn
Remove-Item -Recurse -Force __pycache__ -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Recurse -Filter "__pycache__" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Recurse -Filter "*.pyc" | Remove-Item -Force -ErrorAction SilentlyContinue

# Linux/Mac
cd backend_gn
find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null
find . -type f -name "*.pyc" -delete
```

### 3. Redémarrer le serveur Django
```bash
# Windows PowerShell
cd backend_gn
python manage.py runserver

# Ou avec un port spécifique
python manage.py runserver 127.0.0.1:8000
```

### 4. Vérifier que les modifications sont appliquées
- Ouvrez les logs du serveur Django
- Essayez de télécharger un PDF
- Vérifiez dans les logs que vous voyez des messages comme :
  - `CORS: Origine récupérée depuis Referer: https://localhost:3002`
  - `CORS: Autorisation de l'origine: https://localhost:3002`

## Si le problème persiste

### Vérifier que le fichier est bien modifié
```bash
# Vérifier la ligne 87 dans views_v2.py
grep -n "CORS: Mode DEBUG" backend_gn/reports/views_v2.py
```

### Forcer le rechargement du module Python
Ajoutez ceci au début de `views_v2.py` (temporairement) :
```python
import importlib
import sys
if 'reports.views_v2' in sys.modules:
    importlib.reload(sys.modules['reports.views_v2'])
```

### Vérifier les logs Django
Les logs devraient montrer :
- L'origine détectée
- Les headers CORS ajoutés
- Toute erreur éventuelle

## Test rapide

1. Redémarrer le serveur Django
2. Ouvrir le navigateur sur `https://localhost:3002`
3. Ouvrir la console développeur (F12)
4. Essayer de télécharger un PDF
5. Vérifier dans l'onglet Network que les headers CORS sont présents dans la réponse

