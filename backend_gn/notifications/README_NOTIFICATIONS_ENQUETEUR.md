# Système de Notifications pour Modifications d'Enquêteurs

## 🎯 Objectif

Ce système permet de notifier automatiquement les administrateurs lorsqu'un enquêteur modifie des fichiers (fiches criminelles, photos biométriques, empreintes digitales).

## ✅ Fonctionnalités

- ✅ **Détection automatique** : Détecte quand un enquêteur modifie un fichier
- ✅ **Comparaison intelligente** : Compare les anciennes et nouvelles valeurs
- ✅ **Notifications détaillées** : Affiche exactement ce qui a été modifié
- ✅ **Notifications en temps réel** : Les admins reçoivent immédiatement la notification
- ✅ **Lien direct** : Chaque notification contient un lien vers le fichier modifié

## 📋 Types de fichiers surveillés

1. **Fiches Criminelles** (`CriminalFicheCriminelle`)
   - Nom, prénom, date de naissance
   - Adresse, téléphone, email
   - Motif d'arrestation, date d'arrestation
   - Niveau de danger, antécédents judiciaires
   - Et plus...

2. **Photos Biométriques** (`BiometriePhoto`)
   - Type de photo
   - Notes
   - Qualité

3. **Empreintes Digitales** (`BiometrieEmpreinte`)
   - Doigt
   - Type d'empreinte
   - Qualité
   - Notes

## 🔧 Fonctionnement

### 1. Détection de l'utilisateur

Le système vérifie automatiquement si l'utilisateur qui modifie est un enquêteur :
- Rôle contenant "Enquêteur" ou "enquêteur"
- Rôles surveillés : "Enquêteur", "Enquêteur Principal", "Enquêteur Junior"

### 2. Capture de l'état avant modification

Avant chaque modification, le système capture l'état actuel du fichier via le signal `pre_save`.

### 3. Comparaison après modification

Après la modification (`post_save`), le système :
- Compare les anciennes et nouvelles valeurs
- Identifie les champs modifiés
- Formate les changements pour l'affichage

### 4. Envoi de notification

Une notification est envoyée à tous les administrateurs avec :
- **Titre** : "Modification de [type de fichier] par un enquêteur"
- **Message détaillé** : Liste de tous les champs modifiés avec anciennes/nouvelles valeurs
- **Type** : "warning" (pour attirer l'attention)
- **Lien** : Lien direct vers le fichier modifié

## 📝 Exemple de notification

```
Titre: Modification de fiche criminelle par un enquêteur

Message:
L'enquêteur Jean Dupont a modifié la fiche criminelle #FC-2025-001 (Suspect: Martin Durand).

Modifications apportées:
• Nom:
  - Ancien: Martin
  - Nouveau: Martin Jean
• Adresse:
  - Ancien: 123 Rue de la Paix
  - Nouveau: 456 Avenue des Champs
• Niveau de danger:
  - Ancien: 2
  - Nouveau: 3
```

## 🔐 Permissions

Les enquêteurs ont le droit de modifier les fichiers. Le système vérifie uniquement le rôle de l'utilisateur, pas les permissions Django spécifiques.

### Rôles reconnus comme enquêteurs :
- "Enquêteur"
- "Enquêteur Principal"
- "Enquêteur Junior"
- Tout rôle contenant "enquêteur" (insensible à la casse)

### Rôles reconnus comme administrateurs :
- "Administrateur Système"
- Tout rôle contenant "administrateur" (insensible à la casse)
- Superutilisateurs Django

## 🚀 Activation

Le système est **automatiquement activé** dès que l'application Django démarre. Aucune configuration supplémentaire n'est nécessaire.

Les signals sont enregistrés dans `notifications/apps.py` :
```python
def ready(self):
    import notifications.signals_enqueteur  # noqa
```

## 📊 Interface utilisateur

Les notifications apparaissent dans :
- **Centre de notifications** : `/notifications` (interface React)
- **API REST** : `GET /api/notifications/`
- **Notifications non lues** : `GET /api/notifications/non_lues/`

## 🛠️ Personnalisation

### Modifier les champs surveillés

Pour ajouter ou retirer des champs surveillés, modifiez le paramètre `champs_importants` dans `signals_enqueteur.py` :

```python
champs_importants = [
    'nom', 'prenom', 'date_naissance',
    # Ajoutez vos champs ici
]
```

### Ajouter un nouveau modèle à surveiller

1. Importez le modèle dans `signals_enqueteur.py`
2. Créez deux signals :
   - `pre_save` : Pour capturer l'état avant modification
   - `post_save` : Pour comparer et notifier

Exemple :
```python
@receiver(pre_save, sender=VotreModele)
def capturer_etat_avant(sender, instance, **kwargs):
    # Code de capture...

@receiver(post_save, sender=VotreModele)
def notifier_modification(sender, instance, created, **kwargs):
    # Code de notification...
```

## 🐛 Dépannage

### Les notifications ne sont pas envoyées

1. Vérifiez que l'utilisateur a bien le rôle "Enquêteur"
2. Vérifiez que des administrateurs existent dans la base
3. Vérifiez les logs Django pour les erreurs

### Les modifications ne sont pas détectées

1. Vérifiez que les champs modifiés sont dans la liste `champs_importants`
2. Vérifiez que le signal `pre_save` capture bien l'état avant modification

## 📚 Fichiers concernés

- `notifications/signals_enqueteur.py` : Signals de détection et notification
- `notifications/utils.py` : Fonctions utilitaires pour créer des notifications
- `notifications/models.py` : Modèle Notification
- `notifications/apps.py` : Enregistrement des signals

## ✅ Résultat attendu

- ✅ Les enquêteurs peuvent modifier les fichiers normalement
- ✅ Les administrateurs reçoivent une notification immédiate
- ✅ La notification affiche clairement ce qui a été modifié
- ✅ Un lien direct permet d'accéder au fichier modifié

