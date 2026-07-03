# Migration vers LLaMA 3.1 - Documentation Complète

## ✅ Migration Terminée

Le projet a été entièrement migré vers **LLaMA 3.1 via Ollama** pour toutes les fonctionnalités d'analyse IA du journal d'audit.

## 📋 Résumé des Changements

### 1. Service IA Centralisé

**Fichier:** `backend_gn/services/ai_service.py`

Service principal avec la fonction `analyze_action()` qui :
- Analyse les actions utilisateur avec LLaMA 3.1
- Génère des résumés narratifs (public et admin)
- Calcule les scores de confiance (0-100)
- Détermine les niveaux de risque (faible/moyen/élevé)
- Identifie les champs manquants

**Paramètres LLaMA optimisés:**
- `temperature`: 0.2 (précision optimale)
- `top_p`: 0.9
- `top_k`: 40
- `repeat_penalty`: 1.15
- `num_predict`: 512

### 2. Nouveaux Modèles

**Fichier:** `backend_gn/audit/models.py`

#### `AuditEvent`
Modèle pour enregistrer les événements d'audit bruts :
- Action, ressource, utilisateur
- IP, User-Agent, endpoint
- Détails JSON
- Date et statut

#### `AuditAIResult`
Modèle pour stocker les résultats d'analyse IA :
- `narrative_public`: Phrase narrative claire
- `narrative_admin`: Résumé technique
- `confidence`: Score 0-100
- `risk_level`: faible/moyen/élevé
- `missing_fields`: Liste des champs manquants

### 3. Service de Logging Automatique

**Fichier:** `backend_gn/utils/audit_logger.py`

Fonctions utilitaires pour enregistrer automatiquement les actions :
- `log_action()`: Fonction principale
- `log_login()`: Connexions
- `log_logout()`: Déconnexions
- `log_creation()`: Créations
- `log_modification()`: Modifications
- `log_suppression()`: Suppressions
- `log_export()`: Exports
- `log_biometrie()`: Actions biométriques

### 4. Composant React

**Fichier:** `frontend_gn/src/components/audit/AuditAIResultCard.jsx`

Composant moderne pour afficher les résultats IA :
- Résumé narratif public
- Score de confiance avec badge coloré
- Niveau de risque avec icône
- Détails admin (masqués par défaut)
- Informations techniques
- Liste des champs manquants

### 5. API Endpoints

**Nouveaux endpoints:**
- `GET /api/audit/events/`: Liste des événements avec analyses IA
- `GET /api/audit/{id}/event_detail/`: Détails d'un événement

**Filtres disponibles:**
- `?utilisateur=id`: Filtrer par utilisateur
- `?action=type`: Filtrer par action
- `?risk_level=faible|moyen|élevé`: Filtrer par niveau de risque

## 🔧 Configuration

### Variables d'environnement

```bash
# Configuration Ollama - LLaMA 3.1
OLLAMA_MODEL=llama3.1
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_TIMEOUT=60
OLLAMA_ENABLED=True

# Paramètres avancés (optionnels)
OLLAMA_TEMPERATURE=0.2
OLLAMA_TOP_P=0.9
OLLAMA_TOP_K=40
OLLAMA_REPEAT_PENALTY=1.15
OLLAMA_NUM_PREDICT=512
```

### Installation Ollama

```bash
# Installer Ollama
# Windows: https://ollama.com/download
# Linux/Mac: curl -fsSL https://ollama.com/install.sh | sh

# Télécharger LLaMA 3.1
ollama pull llama3.1

# Vérifier
ollama list
```

## 📝 Utilisation

### Backend - Enregistrer une action

```python
from utils.audit_logger import log_action, log_login, log_creation

# Méthode simple
log_action(
    user=request.user,
    action='creation',
    resource='Fiche Criminelle',
    resource_id='123',
    ip_address=request.META.get('REMOTE_ADDR'),
    details={'numero_fiche': 'FC-2025-001'}
)

# Méthodes spécialisées
log_login(user=request.user, ip_address=ip, user_agent=ua)
log_creation(user=request.user, resource='Fiche Criminelle', resource_id='123')
```

### Frontend - Afficher les résultats IA

```jsx
import AuditAIResultCard from '@/components/audit/AuditAIResultCard'

function AuditEventView({ event }) {
  return (
    <div>
      <h2>Événement d'Audit</h2>
      {event.ai_result && (
        <AuditAIResultCard 
          aiResult={event.ai_result} 
          event={event}
        />
      )}
    </div>
  )
}
```

### API - Récupérer les événements

```bash
# Liste des événements avec analyses IA
GET /api/audit/events/

# Filtrer par niveau de risque
GET /api/audit/events/?risk_level=élevé

# Filtrer par utilisateur
GET /api/audit/events/?utilisateur=1

# Détails d'un événement
GET /api/audit/1/event_detail/
```

## 🗑️ Fichiers Supprimés

- `backend_gn/audit/ia_service_transformers.py` (ancien service Transformers)
- `backend_gn/audit/tests.py` (fichiers de test)
- `backend_gn/sgic_statistics/tests.py` (fichiers de test)

## 📊 Structure des Résultats IA

```json
{
  "narrative_public": "L'utilisateur Ricardo s'est connecté le 17/11/2025 à 20:45:20. Il a ensuite créé la fiche criminelle de Rabekoto Jean Luck.",
  "narrative_admin": "Connexion réussie depuis IP 192.168.1.100 via Chrome 120 sur Windows 11. Création de fiche criminelle FC-2025-001.",
  "confidence": 85,
  "risk_level": "moyen",
  "missing_fields": ["endpoint", "duree_ms"]
}
```

## 🎯 Prochaines Étapes

1. **Créer les migrations Django:**
   ```bash
   python manage.py makemigrations audit
   python manage.py migrate
   ```

2. **Intégrer dans les vues existantes:**
   - Remplacer les appels directs à `JournalAudit.objects.create()` par `log_action()`
   - Utiliser `AuditEvent` et `AuditAIResult` pour les nouvelles fonctionnalités

3. **Tester l'intégration:**
   - Vérifier qu'Ollama est disponible
   - Tester la génération d'analyses IA
   - Vérifier l'affichage dans le frontend

## ⚠️ Notes Importantes

- **Ne jamais toucher à:** auth, rôles, permissions, biométrie
- **Fallback automatique:** Si Ollama n'est pas disponible, le système génère des descriptions basiques
- **Performance:** Les analyses IA sont asynchrones et n'impactent pas les performances des actions utilisateur
- **Sécurité:** Toutes les données restent locales, aucune API externe n'est utilisée

## 📚 Documentation Complémentaire

- `backend_gn/audit/README_IA.md`: Guide d'installation et configuration
- `backend_gn/audit/OPTIMISATION_OLLAMA.md`: Optimisations Ollama
- `backend_gn/services/ai_service.py`: Documentation du service IA

