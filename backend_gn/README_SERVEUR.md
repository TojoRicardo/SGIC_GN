# Démarrage du serveur Django

## ✅ Détection automatique du port

Le serveur Django détecte **automatiquement** un port disponible. Plus besoin de spécifier manuellement un port !

### Utilisation simple

```bash
python manage.py runserver
```

Le script `manage.py` va :
1. Vérifier si le port 8000 est disponible
2. Si non, essayer automatiquement 8001, 8002, etc.
3. Démarrer le serveur sur le premier port disponible
4. Afficher un message clair avec l'URL du serveur

### Exemple de sortie

```
⚠️  Le port 8000 n'est pas disponible.
🔄 Utilisation du port 8001 à la place.

✅ Serveur démarré avec succès sur http://127.0.0.1:8001
```

## Scripts disponibles

- **`runserver.bat`** : Démarre le serveur avec détection automatique du port (double-clic)
- **`runserver_8000.bat`** : Tente de libérer le port 8000 (peut ne pas fonctionner si réservé par Windows)

## Problème de port réservé (Windows)

Windows peut réserver certains ports (7901-8000, 8001-8100). Le script gère automatiquement ce cas en trouvant un port disponible.

### Vérifier les ports réservés

```powershell
netsh interface ipv4 show excludedportrange protocol=tcp
```

### Libérer les ports réservés (avancé - nécessite admin)

Si vous devez absolument utiliser le port 8000 :

```powershell
# Exécuter en tant qu'administrateur
netsh int ipv4 set dynamicport tcp start=49152 num=16384
netsh int ipv6 set dynamicport tcp start=49152 num=16384
```

**Attention** : Cette opération peut affecter d'autres applications.

## Spécifier un port manuellement

Si vous voulez forcer un port spécifique :

```bash
python manage.py runserver 127.0.0.1:8080
```

Le script vérifiera quand même si le port est disponible et vous avertira s'il est déjà utilisé.

## Configuration frontend

Le frontend est configuré pour utiliser le port **8080** par défaut. Si vous utilisez un autre port, mettez à jour :

- `frontend_gn/src/config/api.js`
- `frontend_gn/src/config/environment.js`

Ou utilisez la variable d'environnement `VITE_API_URL`.
