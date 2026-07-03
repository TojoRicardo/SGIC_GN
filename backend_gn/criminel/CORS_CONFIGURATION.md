# Configuration CORS pour le module Criminel

## Modifications apportées

Une fonction helper `add_cors_headers_to_response()` a été ajoutée dans `criminel/views.py` pour garantir que toutes les réponses incluent les headers CORS nécessaires.

## Utilisation

Cette fonction est appliquée aux méthodes suivantes du `CriminalFicheCriminelleViewSet` :
- `retrieve()` - Consultation d'une fiche
- `create()` - Création d'une fiche
- Méthode `options()` - Gestion des requêtes preflight CORS

## Headers CORS ajoutés

- `Access-Control-Allow-Origin` : Autorise les origines locales (localhost, 127.0.0.1)
- `Access-Control-Allow-Methods` : GET, OPTIONS, POST, HEAD, PUT, DELETE, PATCH
- `Access-Control-Allow-Headers` : Content-Type, Authorization, etc.
- `Access-Control-Allow-Credentials` : true (quand l'origine est spécifique)
- `Access-Control-Expose-Headers` : Content-Disposition, Content-Type, Content-Length
- `Access-Control-Max-Age` : 86400

## Note

Pour les ViewSets DRF, le middleware CORS devrait normalement gérer cela automatiquement. Cette fonction helper garantit que les headers sont présents même si le middleware ne les ajoute pas pour une raison quelconque.

