# Système de Notifications - Gendarmerie Nationale

## 📋 Vue d'ensemble

Le système de notifications permet d'informer les utilisateurs en temps réel des événements importants dans l'application SGIC.

## 🎯 Fonctionnalités

### Types de notifications
- **Info** : Informations générales
- **Success** : Confirmations d'actions réussies
- **Warning** : Avertissements
- **Error** : Erreurs et problèmes

### Caractéristiques
- ✅ Notifications persistantes stockées en base de données
- ✅ Toast notifications temporaires
- ✅ Marquage comme lu/non lu
- ✅ Suppression individuelle ou en masse
- ✅ Compteur de notifications non lues
- ✅ Liens vers les ressources liées
- ✅ Actualisation automatique toutes les 30 secondes

## 🔧 API Endpoints

### Base URL
```
http://localhost:8000/api/notifications/
```

### Endpoints disponibles

#### 1. Liste des notifications
```http
GET /api/notifications/
```
**Paramètres query:**
- `lue` : `true` ou `false` pour filtrer

**Réponse:**
```json
[
  {
    "id": 1,
    "utilisateur": 1,
    "utilisateur_nom": "admin",
    "titre": "Nouvelle fiche criminelle",
    "message": "Une nouvelle fiche a été créée",
    "type": "info",
    "lue": false,
    "lien": "/fiches-criminelles/1",
    "date_creation": "2025-10-22T10:30:00Z",
    "date_lecture": null,
    "date_creation_formatee": "22/10/2025 10:30"
  }
]
```

#### 2. Notifications non lues
```http
GET /api/notifications/non_lues/
```

#### 3. Compteur de notifications non lues
```http
GET /api/notifications/count_non_lues/
```
**Réponse:**
```json
{
  "count": 5
}
```

#### 4. Marquer une notification comme lue
```http
PATCH /api/notifications/{id}/marquer_lue/
```

#### 5. Marquer toutes les notifications comme lues
```http
PATCH /api/notifications/marquer_toutes_lues/
```

#### 6. Supprimer une notification
```http
DELETE /api/notifications/{id}/
```

#### 7. Supprimer toutes les notifications lues
```http
DELETE /api/notifications/supprimer_lues/
```

#### 8. Créer une notification de test
```http
POST /api/notifications/tester/
```

## 💻 Utilisation Backend

### Créer une notification simple
```python
from Notification.utils import creer_notification

notification = creer_notification(
    utilisateur=utilisateur_instance,
    titre="Nouvelle fiche criminelle",
    message="Une nouvelle fiche #FC-2025-001 a été créée",
    type="info",
    lien="/fiches-criminelles/1"
)
```

### Créer une notification pour un rôle
```python
from Notification.utils import creer_notification_pour_role

notifications = creer_notification_pour_role(
    role="Administrateur",
    titre="Mise à jour système",
    message="Une mise à jour importante est disponible",
    type="warning"
)
```

### Utiliser les types prédéfinis
```python
from Notification.utils import NotificationTypes

# Notification pour une nouvelle fiche
NotificationTypes.fiche_creee(
    utilisateur=utilisateur,
    numero_fiche="FC-2025-001",
    createur="Admin"
)

# Notification pour une analyse IA terminée
NotificationTypes.analyse_ia_terminee(
    utilisateur=utilisateur,
    numero_fiche="FC-2025-001"
)

# Notification pour un rapport généré
NotificationTypes.rapport_genere(
    utilisateur=utilisateur,
    type_rapport="Rapport Mensuel"
)
```

## 🎨 Utilisation Frontend

### Service de notifications
```javascript
import notificationService from '../services/notificationService';

// Récupérer les notifications
const notifications = await notificationService.getNotifications();

// Marquer comme lue
await notificationService.markAsRead(notificationId);

// Créer une notification de test
await notificationService.createTestNotification();
```

### Toast notifications
```javascript
import { useToast } from '../context/ToastContext';

const Component = () => {
  const toast = useToast();

  const handleSuccess = () => {
    toast.showSuccess('Opération réussie !', 'Succès');
  };

  const handleError = () => {
    toast.showError('Une erreur est survenue', 'Erreur');
  };

  return (
    <button onClick={handleSuccess}>Tester</button>
  );
};
```

### Modal de confirmation
```javascript
import { useNotification } from '../context/NotificationContext';

const Component = () => {
  const { showConfirm } = useNotification();

  const handleDelete = async () => {
    const confirmed = await showConfirm({
      title: 'Confirmation',
      message: 'Voulez-vous vraiment supprimer cet élément ?'
    });

    if (confirmed) {
      // Effectuer la suppression
    }
  };

  return (
    <button onClick={handleDelete}>Supprimer</button>
  );
};
```

## 🔔 Intégration dans le système

### 1. En-tête (Header)
- Badge avec compteur de notifications non lues
- Dropdown avec les 5 dernières notifications
- Actualisation automatique toutes les 30 secondes

### 2. Page dédiée
- Liste complète des notifications
- Filtres (toutes, lues, non lues)
- Actions (marquer comme lu, supprimer)

### 3. Composant de test
Pour tester le système, utilisez le composant `TestNotifications`:

```javascript
import TestNotifications from '../components/TestNotifications';

<TestNotifications />
```

## 📊 Modèle de données

```python
class Notification(models.Model):
    utilisateur = ForeignKey(UtilisateurModel)
    titre = CharField(max_length=200)
    message = TextField()
    type = CharField(choices=['info', 'success', 'warning', 'error'])
    lue = BooleanField(default=False)
    lien = CharField(max_length=500, blank=True, null=True)
    date_creation = DateTimeField(auto_now_add=True)
    date_lecture = DateTimeField(null=True, blank=True)
```

## 🚀 Exemples d'intégration

### Dans une vue de création de fiche
```python
from rest_framework import viewsets
from Notification.utils import NotificationTypes

class FicheCriminelleViewSet(viewsets.ModelViewSet):
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        
        # Notifier les administrateurs
        from Utilisateur.models import RoleModel
        admins = UtilisateurModel.objects.filter(
            role__nom="Administrateur"
        )
        
        for admin in admins:
            NotificationTypes.fiche_creee(
                utilisateur=admin,
                numero_fiche=response.data['numero'],
                createur=request.user.username
            )
        
        return response
```

## 🔒 Permissions

Toutes les routes de notifications nécessitent une authentification JWT.
Chaque utilisateur ne peut voir que ses propres notifications.

## 📝 Notes importantes

1. Les notifications sont automatiquement triées par date de création (plus récentes en premier)
2. La suppression d'un utilisateur supprime toutes ses notifications (CASCADE)
3. Les notifications peuvent pointer vers n'importe quelle page via le champ `lien`
4. Le frontend actualise automatiquement le compteur toutes les 30 secondes

## 🐛 Dépannage

### Problème : Les notifications n'apparaissent pas
- Vérifier que le token JWT est valide
- Vérifier que l'utilisateur est authentifié
- Consulter la console du navigateur pour les erreurs

### Problème : Le compteur ne se met pas à jour
- Vérifier que l'API est accessible
- Vérifier les CORS si erreur réseau
- Recharger la page

### Problème : Erreur lors de la création de notification
- Vérifier que l'utilisateur existe
- Vérifier le type de notification (doit être dans les choix)
- Consulter les logs Django

## 📞 Support

Pour toute question ou problème, consultez l'équipe de développement.

