# Descriptions Narratives LLaMA 3.1 - Guide Complet

## 🎯 Objectif

Générer automatiquement pour **chaque action** (navigation, clic, création, modification, suppression, etc.) une **phrase narrative claire, naturelle et lisible pour non-informaticiens**, comme un vrai compte-rendu humain.

## 📍 Où se trouvent les descriptions ?

### Backend - Génération automatique

Les descriptions narratives sont générées automatiquement lors de la sauvegarde d'une entrée d'audit dans le modèle `JournalAudit` :

**Fichier:** `backend_gn/audit/models.py`

```python
def save(self, *args, **kwargs):
    if not self.description:
        # Utilise le nouveau service LLaMA 3.1
        ai_result = analyze_action(
            user=self.utilisateur.username,
            action=self.action,
            metadata={...}
        )
        # Stocke narrative_public dans description
        self.description = ai_result.get('narrative_public', '')
```

**Service IA:** `backend_gn/services/ai_service.py`
- Fonction principale: `analyze_action()`
- Génère `narrative_public` : phrase narrative claire
- Génère `narrative_admin` : résumé technique

### Frontend - Affichage

Les descriptions narratives sont affichées dans le composant `AuditEntryCard` :

**Fichier:** `frontend_gn/components/audit/AuditEntryCard.jsx`

**Emplacement dans l'interface:**
- Dans la section "Détails Expandables" (quand on clique sur la flèche)
- Boîte bleue avec icône Brain et label "Description narrative (LLaMA 3.1)"
- Texte en gras, lisible, formaté pour non-informaticiens

## 🔄 Flux de génération

```
1. Action utilisateur (création, modification, suppression, etc.)
   ↓
2. JournalAudit.save() appelé automatiquement
   ↓
3. analyze_action() appelé (services/ai_service.py)
   ↓
4. LLaMA 3.1 génère narrative_public via Ollama
   ↓
5. Description stockée dans JournalAudit.description
   ↓
6. API retourne description via JournalAuditSerializer
   ↓
7. Frontend affiche dans AuditEntryCard
```

## 📝 Exemples de descriptions générées

### Exemple 1 : Connexion
```
"L'utilisateur Ricardo s'est connecté le 17/11/2025 à 20:45:20."
```

### Exemple 2 : Création de fiche
```
"L'utilisateur Ricardo s'est connecté le 17/11/2025 à 20:45:20. Il a ensuite créé la fiche criminelle de Rabekoto Jean Luck."
```

### Exemple 3 : Suite d'actions
```
"L'utilisateur Ricardo s'est connecté le 17/11/2025 à 20:45:20. Il a ensuite créé la fiche criminelle de Rabekoto Jean Luck, puis modifié le dossier de Ramanantsoa."
```

## 🎨 Style des descriptions

### ✅ Bon style (généré par LLaMA)
- Phrases fluides et naturelles
- Pas de jargon technique
- Dates et heures intégrées naturellement
- Connecteurs narratifs ("ensuite", "puis", "après", "enfin")
- Style comme un récit humain

### ❌ Mauvais style (évité)
- "Action POST sur endpoint /api/fiche-criminelle"
- "Modification de ressource ID 1234"
- "Le système a modifié l'entité FicheCriminelle"

## 🔧 Configuration

### Variables d'environnement

```bash
# Ollama - LLaMA 3.1
OLLAMA_MODEL=llama3.1
OLLAMA_ENABLED=True
OLLAMA_TEMPERATURE=0.2  # Précision optimale
```

### Paramètres du prompt

Le prompt est optimisé dans `services/ai_service.py` pour générer des descriptions narratives :
- Style narratif naturel
- Évite le jargon technique
- Phrases fluides et connectées
- Dates intégrées naturellement

## 📊 Où voir les descriptions ?

### 1. Interface Web
- Page Journal d'Audit : `/audit`
- Cliquer sur la flèche pour développer une entrée
- La description narrative apparaît dans une boîte bleue

### 2. API
```bash
GET /api/audit/
# Retourne: { "description": "L'utilisateur Ricardo s'est connecté..." }
```

### 3. Base de données
```sql
SELECT description FROM audit_journalaudit WHERE id = 123;
```

## 🚀 Actions couvertes

Toutes ces actions génèrent automatiquement une description narrative :

- ✅ **Connexion/Déconnexion** : "L'utilisateur X s'est connecté..."
- ✅ **Création** : "Il a créé la fiche criminelle de..."
- ✅ **Modification** : "Il a modifié le dossier de..."
- ✅ **Suppression** : "Il a supprimé la ressource..."
- ✅ **Consultation** : "Il a consulté les détails de..."
- ✅ **Export/Import** : "Il a exporté/importé..."
- ✅ **Navigation** : "Il a navigué vers..."
- ✅ **Clic** : "Il a cliqué sur..."
- ✅ **Téléchargement** : "Il a téléchargé..."

## 🔍 Vérification

Pour vérifier que les descriptions sont générées :

1. **Vérifier Ollama:**
   ```bash
   python manage.py check_llama
   ```

2. **Tester une action:**
   - Créer/modifier une fiche criminelle
   - Vérifier dans le journal d'audit que la description narrative apparaît

3. **Vérifier dans l'interface:**
   - Aller sur la page Journal d'Audit
   - Développer une entrée
   - Vérifier la boîte bleue "Description narrative (LLaMA 3.1)"

## ⚠️ Si les descriptions n'apparaissent pas

1. **Vérifier qu'Ollama fonctionne:**
   ```bash
   ollama list
   # Doit afficher: llama3.1
   ```

2. **Vérifier les logs Django:**
   - Chercher les erreurs dans les logs
   - Vérifier que `analyze_action()` est appelé

3. **Vérifier le fallback:**
   - Si Ollama n'est pas disponible, une description basique est générée
   - Vérifier que `entry.description` contient au moins une description

## 📚 Fichiers clés

- **Génération:** `backend_gn/services/ai_service.py` - `analyze_action()`
- **Stockage:** `backend_gn/audit/models.py` - `JournalAudit.save()`
- **API:** `backend_gn/audit/serializers.py` - `JournalAuditSerializer`
- **Affichage:** `frontend_gn/components/audit/AuditEntryCard.jsx`

## ✅ Résultat attendu

Pour chaque action, vous devriez voir :
- ✅ Une phrase narrative claire dans la boîte bleue
- ✅ Style naturel, sans jargon technique
- ✅ Dates et heures intégrées naturellement
- ✅ Noms complets des utilisateurs et ressources
- ✅ Continuité narrative entre actions successives

---

**Les descriptions narratives sont maintenant générées automatiquement pour toutes les actions !** 🎉

