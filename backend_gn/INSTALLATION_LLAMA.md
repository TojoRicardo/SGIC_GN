# Guide d'Installation LLaMA 3.1 pour le Journal d'Audit

## ✅ Prérequis

1. **Python 3.8+** installé
2. **Django** configuré et fonctionnel
3. **Ollama** installé sur le système

## 📦 Étape 1 : Installation d'Ollama

### Windows
1. Télécharger depuis : https://ollama.com/download
2. Installer l'exécutable
3. Ollama démarrera automatiquement en service

### Linux/Mac
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Vérification
```bash
ollama --version
# Devrait afficher : ollama version x.x.x
```

## 🤖 Étape 2 : Télécharger LLaMA 3.1

```bash
ollama pull llama3.1
```

**Note:** Le téléchargement peut prendre plusieurs minutes selon votre connexion (modèle ~4.7GB).

### Vérifier l'installation
```bash
ollama list
# Devrait afficher : llama3.1
```

## 🔧 Étape 3 : Configuration Django

### Variables d'environnement

Créez ou modifiez votre fichier `.env` dans `backend_gn/` :

```bash
# Configuration Ollama - LLaMA 3.1
OLLAMA_MODEL=llama3.1
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_TIMEOUT=60
OLLAMA_ENABLED=True

# Paramètres avancés (optionnels - valeurs par défaut recommandées)
OLLAMA_TEMPERATURE=0.2
OLLAMA_TOP_P=0.9
OLLAMA_TOP_K=40
OLLAMA_REPEAT_PENALTY=1.15
OLLAMA_NUM_PREDICT=512
```

### Configuration dans settings.py (alternative)

Si vous préférez configurer directement dans `settings.py` :

```python
import os

# Configuration Ollama
os.environ.setdefault('OLLAMA_MODEL', 'llama3.1')
os.environ.setdefault('OLLAMA_BASE_URL', 'http://localhost:11434')
os.environ.setdefault('OLLAMA_ENABLED', 'True')
```

## 🗄️ Étape 4 : Migrations de Base de Données

Les migrations ont déjà été créées. Appliquez-les :

```bash
cd backend_gn
python manage.py migrate audit
```

**Résultat attendu :**
```
Operations to perform:
  Apply all migrations: audit
Running migrations:
  Applying audit.0004_auditevent_auditairesult_and_more... OK
```

## ✅ Étape 5 : Vérification

### Test 1 : Vérifier qu'Ollama fonctionne

```bash
ollama run llama3.1 "Bonjour, peux-tu me répondre en français?"
```

### Test 2 : Tester via l'API Django

```bash
# Démarrer le serveur Django
python manage.py runserver

# Dans un autre terminal, tester l'endpoint
curl -X POST http://localhost:8000/api/audit/tester_ollama/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Génère une phrase simple en français."}'
```

### Test 3 : Vérifier le statut Ollama

```bash
curl http://localhost:8000/api/audit/statut_ia/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Résultat attendu :**
```json
{
  "ollama_disponible": true,
  "modele_disponible": true,
  "modele": "llama3.1",
  "base_url": "http://localhost:11434"
}
```

## 🚀 Étape 6 : Utilisation

### Enregistrer une action avec analyse IA

```python
from utils.audit_logger import log_action

# Exemple : Enregistrer une création de fiche criminelle
log_action(
    user=request.user,
    action='creation',
    resource='Fiche Criminelle',
    resource_id='123',
    ip_address=request.META.get('REMOTE_ADDR'),
    user_agent=request.META.get('HTTP_USER_AGENT'),
    details={'numero_fiche': 'FC-2025-001'}
)
```

### Récupérer les événements avec analyses IA

```python
from audit.models import AuditEvent

# Récupérer tous les événements avec leurs analyses IA
events = AuditEvent.objects.select_related('ai_result').all()

for event in events:
    if event.ai_result:
        print(f"Résumé: {event.ai_result.narrative_public}")
        print(f"Confiance: {event.ai_result.confidence}%")
        print(f"Risque: {event.ai_result.risk_level}")
```

## 🛠️ Dépannage

### Problème : Ollama non disponible

**Symptôme:** `ollama_disponible: false`

**Solutions:**
1. Vérifier qu'Ollama est en cours d'exécution :
   ```bash
   # Windows: Vérifier dans le gestionnaire de services
   # Linux/Mac:
   ps aux | grep ollama
   ```

2. Redémarrer Ollama :
   ```bash
   # Windows: Redémarrer le service Ollama
   # Linux/Mac:
   ollama serve
   ```

3. Vérifier l'URL :
   ```bash
   curl http://localhost:11434/api/tags
   ```

### Problème : Modèle LLaMA 3.1 non trouvé

**Symptôme:** `modele_disponible: false`

**Solution:**
```bash
# Vérifier les modèles installés
ollama list

# Si llama3.1 n'est pas dans la liste, le télécharger
ollama pull llama3.1
```

### Problème : Timeout lors des appels IA

**Symptôme:** Erreurs de timeout

**Solutions:**
1. Augmenter le timeout dans `.env` :
   ```bash
   OLLAMA_TIMEOUT=120  # 2 minutes
   ```

2. Vérifier les performances système (RAM, CPU)

3. Utiliser un modèle plus léger si nécessaire :
   ```bash
   ollama pull llama3.1:8b  # Version 8B plus légère
   ```

### Problème : Erreurs de migration

**Symptôme:** Erreurs lors de `python manage.py migrate`

**Solutions:**
1. Vérifier que la base de données est accessible
2. Vérifier les permissions de la base de données
3. Faire un backup avant migration :
   ```bash
   python manage.py dumpdata audit > backup_audit.json
   ```

## 📊 Performance

### Temps de réponse typiques

- **Analyse IA simple:** 1-3 secondes
- **Analyse IA complexe:** 3-5 secondes
- **Fallback (sans IA):** < 100ms

### Optimisations recommandées

1. **Cache:** Les analyses sont mises en cache automatiquement
2. **Asynchrone:** Les analyses IA n'impactent pas les performances des actions utilisateur
3. **Fallback:** Si Ollama n'est pas disponible, le système génère des descriptions basiques

## 🔒 Sécurité

- ✅ **100% local:** Aucune donnée ne quitte votre machine
- ✅ **Pas d'API externe:** Tout fonctionne en local avec Ollama
- ✅ **Données sécurisées:** Les analyses IA sont stockées dans votre base de données

## 📚 Documentation Complémentaire

- `MIGRATION_LLAMA.md`: Documentation de la migration
- `audit/README_IA.md`: Guide d'utilisation du module audit
- `services/ai_service.py`: Documentation du service IA

## ✅ Checklist d'Installation

- [ ] Ollama installé et fonctionnel
- [ ] LLaMA 3.1 téléchargé (`ollama list` affiche `llama3.1`)
- [ ] Variables d'environnement configurées
- [ ] Migrations appliquées (`python manage.py migrate audit`)
- [ ] Test de connexion Ollama réussi
- [ ] Test d'analyse IA réussi
- [ ] Endpoints API fonctionnels

## 🎉 Installation Terminée !

Votre système est maintenant prêt à utiliser LLaMA 3.1 pour toutes les analyses IA du journal d'audit.

Pour toute question ou problème, consultez la section Dépannage ci-dessus.

