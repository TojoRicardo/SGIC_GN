# 🔄 Vider le cache Vite pour corriger l'erreur EmailsInbox

## Problème
L'erreur `Failed to fetch dynamically imported module: EmailsInbox.jsx` se produit car Vite a mis en cache les imports des fichiers supprimés.

## Solution : Vider le cache Vite

### Étape 1 : Arrêter le serveur Vite
Appuyez sur `Ctrl+C` dans le terminal où le serveur Vite tourne.

### Étape 2 : Supprimer le cache Vite
Exécutez cette commande dans le dossier `frontend_gn` :

```bash
# Windows PowerShell
Remove-Item -Path "node_modules\.vite" -Recurse -Force -ErrorAction SilentlyContinue

# Ou manuellement :
# Supprimez le dossier node_modules\.vite s'il existe
```

### Étape 3 : Redémarrer le serveur Vite
```bash
npm run dev
```

## Alternative : Redémarrer avec nettoyage automatique

Si le problème persiste, vous pouvez aussi :

1. **Supprimer le cache du navigateur** :
   - Ouvrez les outils de développement (F12)
   - Clic droit sur le bouton de rafraîchissement
   - Sélectionnez "Vider le cache et effectuer un rechargement forcé"

2. **Redémarrer complètement** :
   ```bash
   # Arrêter le serveur
   # Supprimer node_modules/.vite
   # Redémarrer
   npm run dev
   ```

## Vérification

Après avoir vidé le cache et redémarré, l'erreur `EmailsInbox.jsx` ne devrait plus apparaître car :
- ✅ Les fichiers ont été supprimés
- ✅ Les routes ont été supprimées
- ✅ Le menu a été supprimé
- ✅ Le cache Vite a été vidé

