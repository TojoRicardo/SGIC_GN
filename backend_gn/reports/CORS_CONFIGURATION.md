# Configuration CORS pour le téléchargement PDF

## Problème résolu

L'erreur CORS lors du téléchargement du PDF a été corrigée en ajoutant explicitement les headers CORS dans la vue `FicheCriminellePDFViewV2`.

## Modifications apportées

1. **Headers CORS ajoutés explicitement** dans la méthode `get()` :
   - `Access-Control-Allow-Origin` : Autorise `https://localhost:3002` et autres origines locales
   - `Access-Control-Allow-Methods` : GET, OPTIONS, POST, HEAD
   - `Access-Control-Allow-Headers` : Content-Type, Authorization, etc.
   - `Access-Control-Allow-Credentials` : true (quand l'origine est spécifique)
   - `Access-Control-Expose-Headers` : Content-Disposition, Content-Type, Content-Length

2. **Méthode OPTIONS améliorée** pour gérer les requêtes preflight CORS.

3. **Gestion de l'origine** :
   - Récupération depuis `HTTP_ORIGIN` ou `HTTP_REFERER`
   - Autorisation automatique des origines locales (localhost, 127.0.0.1)
   - Support HTTP et HTTPS

## Note importante

Avec `Access-Control-Allow-Credentials: true`, on ne peut pas utiliser `Access-Control-Allow-Origin: '*'`. L'origine doit être spécifiée explicitement.

## Test

Pour tester :
1. Redémarrer le serveur Django
2. Accéder à la fiche criminelle depuis `https://localhost:3002`
3. Télécharger le PDF - cela devrait fonctionner sans erreur CORS

