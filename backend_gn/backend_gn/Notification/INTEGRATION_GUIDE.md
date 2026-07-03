# 🔔 Guide d'Intégration des Notifications Automatiques

## 📋 Vue d'ensemble

Ce guide explique comment les notifications sont automatiquement déclenchées dans le système et comment les intégrer dans vos vues personnalisées.

---

## ✅ Notifications Automatiques (Déjà Actives)

### 1. Fiches Criminelles

#### Création de fiche
**Événement:** Quand une nouvelle fiche criminelle est créée  
**Qui est notifié:** Tous les Administrateurs et Enquêteurs Principaux  
**Type:** Info  
**Automatique:** ✅ Oui (via signal)

```python
# Exemple dans views.py
from rest_framework import viewsets

class FicheCriminelleViewSet(viewsets.ModelViewSet):
    def create(self, request, *args, **kwargs):
        # Créer la fiche normalement
        response = super().create(request, *args, **kwargs)
        
        # La notification est AUTOMATIQUEMENT envoyée via le signal
        # Aucun code supplémentaire nécessaire!
        
        return response
```

#### Modification de fiche
**Événement:** Quand une fiche criminelle est modifiée  
**Qui est notifié:** Tous les Administrateurs  
**Type:** Info  
**Automatique:** ✅ Oui (via signal)

```python
def update(self, request, *args, **kwargs):
    # Mettre à jour la fiche normalement
    response = super().update(request, *args, **kwargs)
    
    # La notification est AUTOMATIQUEMENT envoyée via le signal
    
    return response
```

---

### 2. Utilisateurs

#### Création d'utilisateur
**Événement:** Quand un nouvel utilisateur est créé  
**Qui est notifié:**  
- Tous les Administrateurs
- L'utilisateur lui-même (message de bienvenue)

**Type:** Success  
**Automatique:** ✅ Oui (via signal)

#### Changement de statut
**Événement:** Quand le statut d'un utilisateur change (actif/inactif/suspendu)  
**Qui est notifié:**  
- L'utilisateur concerné
- Tous les Administrateurs

**Type:** Warning ou Success  
**Automatique:** ✅ Oui (via signal)

```python
# Exemple
utilisateur = UtilisateurModel.objects.get(id=user_id)
utilisateur.statut = 'inactif'
utilisateur.save()
# → Notification automatique envoyée
```

---

## 🔧 Notifications Manuelles (À Intégrer)

### 3. Analyses IA

Pour les analyses IA, vous devez appeler manuellement la fonction de notification :

```python
from Notification.utils import notifier_analyse_ia_terminee

class AnalyseIAViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['post'])
    def analyser_fiche(self, request):
        fiche_id = request.data.get('fiche_id')
        
        # Effectuer l'analyse IA
        resultats = effectuer_analyse_ia(fiche_id)
        
        # Notifier que l'analyse est terminée
        notifier_analyse_ia_terminee(
            fiche_id=fiche_id,
            utilisateur=request.user,
            resultats={
                'correspondances': resultats.get('matches', []),
                'score_risque': resultats.get('risk_score')
            }
        )
        
        return Response({'status': 'success', 'resultats': resultats})
```

**Qui est notifié:**
- L'utilisateur qui a lancé l'analyse
- Tous les Enquêteurs Principaux

---

### 4. Rapports

Pour la génération de rapports :

```python
from Notification.utils import notifier_rapport_genere

class RapportViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['post'])
    def generer_rapport(self, request):
        type_rapport = request.data.get('type', 'Rapport Mensuel')
        
        # Générer le rapport
        rapport = generer_rapport_pdf(type_rapport, request.user)
        
        # Notifier que le rapport est prêt
        notifier_rapport_genere(
            utilisateur=request.user,
            type_rapport=type_rapport,
            rapport_id=rapport.id  # Optionnel
        )
        
        return Response({'status': 'success', 'rapport_id': rapport.id})
```

**Qui est notifié:**
- L'utilisateur qui a demandé le rapport

---

### 5. Erreurs Système

Pour notifier les administrateurs d'erreurs critiques :

```python
from Notification.utils import notifier_erreur_systeme

try:
    # Code critique
    operation_importante()
except Exception as e:
    # Notifier les administrateurs
    notifier_erreur_systeme(
        utilisateurs="Administrateur",  # Nom du rôle
        message_erreur="Erreur lors de l'opération importante",
        details=str(e)
    )
    raise
```

**Qui est notifié:**
- Tous les utilisateurs du rôle spécifié (ou liste d'utilisateurs)

---

## 📝 Exemples d'Intégration Complète

### Exemple 1: Vue personnalisée avec analyse IA

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from Notification.utils import notifier_analyse_ia_terminee, notifier_erreur_systeme

class IntelligenceArtificielleViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def lancer_analyse_predictive(self, request):
        """Lancer une analyse prédictive sur une fiche"""
        try:
            fiche_id = request.data.get('fiche_id')
            
            if not fiche_id:
                return Response(
                    {'error': 'fiche_id requis'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Lancer l'analyse IA (simulation)
            resultats = {
                'correspondances': [
                    {'fiche_id': 123, 'score': 0.85},
                    {'fiche_id': 456, 'score': 0.72},
                ],
                'score_risque': 'Élevé',
                'recommandations': ['Surveillance accrue', 'Vérification d\'antécédents']
            }
            
            # IMPORTANT: Notifier la fin de l'analyse
            notifier_analyse_ia_terminee(
                fiche_id=fiche_id,
                utilisateur=request.user,
                resultats=resultats
            )
            
            return Response({
                'status': 'success',
                'message': 'Analyse terminée avec succès',
                'resultats': resultats
            })
            
        except Exception as e:
            # Notifier l'erreur aux administrateurs
            notifier_erreur_systeme(
                utilisateurs="Administrateur",
                message_erreur="Erreur lors de l'analyse IA",
                details=f"Fiche {fiche_id}: {str(e)}"
            )
            
            return Response(
                {'error': 'Erreur lors de l\'analyse'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
```

### Exemple 2: Vue de génération de rapport

```python
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from Notification.utils import notifier_rapport_genere
import time

class RapportViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def generer_rapport_mensuel(self, request):
        """Générer un rapport mensuel des activités"""
        try:
            # Récupérer les paramètres
            mois = request.data.get('mois', 'Janvier')
            annee = request.data.get('annee', 2025)
            
            # Simuler la génération du rapport
            type_rapport = f"Rapport Mensuel - {mois} {annee}"
            
            # Générer le rapport (simulation)
            time.sleep(2)  # Simuler le traitement
            rapport_id = 123  # ID du rapport généré
            
            # IMPORTANT: Notifier que le rapport est prêt
            notifier_rapport_genere(
                utilisateur=request.user,
                type_rapport=type_rapport,
                rapport_id=rapport_id
            )
            
            return Response({
                'status': 'success',
                'message': 'Rapport généré avec succès',
                'rapport_id': rapport_id,
                'url': f'/rapports/{rapport_id}'
            })
            
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
```

### Exemple 3: Tâche asynchrone avec Celery (optionnel)

Si vous utilisez Celery pour les tâches asynchrones :

```python
from celery import shared_task
from Notification.utils import notifier_analyse_ia_terminee, notifier_erreur_systeme
from Utilisateur.models import UtilisateurModel

@shared_task
def analyser_fiche_async(fiche_id, user_id):
    """Tâche Celery pour analyser une fiche en arrière-plan"""
    try:
        utilisateur = UtilisateurModel.objects.get(id=user_id)
        
        # Effectuer l'analyse
        resultats = effectuer_analyse_complexe(fiche_id)
        
        # Notifier la fin
        notifier_analyse_ia_terminee(
            fiche_id=fiche_id,
            utilisateur=utilisateur,
            resultats=resultats
        )
        
    except Exception as e:
        notifier_erreur_systeme(
            utilisateurs="Administrateur",
            message_erreur=f"Erreur dans la tâche async d'analyse",
            details=str(e)
        )

# Dans la vue
@action(detail=False, methods=['post'])
def lancer_analyse_async(self, request):
    fiche_id = request.data.get('fiche_id')
    
    # Lancer la tâche en arrière-plan
    analyser_fiche_async.delay(fiche_id, request.user.id)
    
    return Response({'status': 'analyse lancée en arrière-plan'})
```

---

## 🎯 Types de Notifications Prédéfinis

Utilisez la classe `NotificationTypes` pour les notifications standards :

```python
from Notification.utils import NotificationTypes

# Nouvelle fiche
NotificationTypes.fiche_creee(
    utilisateur=admin_user,
    numero_fiche="FC-2025-001",
    createur="Jean Dupont"
)

# Fiche modifiée
NotificationTypes.fiche_modifiee(
    utilisateur=createur_original,
    numero_fiche="FC-2025-001",
    modificateur="Marie Martin"
)

# Analyse IA terminée
NotificationTypes.analyse_ia_terminee(
    utilisateur=request.user,
    numero_fiche="FC-2025-001"
)

# Rapport généré
NotificationTypes.rapport_genere(
    utilisateur=request.user,
    type_rapport="Rapport Annuel"
)
```

---

## 📊 Tableau Récapitulatif

| Événement | Automatique | Fonction à appeler | Qui reçoit |
|-----------|-------------|-------------------|------------|
| Création fiche | ✅ Oui | - | Admins + Enquêteurs |
| Modification fiche | ✅ Oui | - | Admins |
| Création utilisateur | ✅ Oui | - | Admins + Utilisateur |
| Changement statut | ✅ Oui | - | Admins + Utilisateur |
| Analyse IA | ❌ Manuel | `notifier_analyse_ia_terminee()` | Lanceur + Enquêteurs |
| Rapport généré | ❌ Manuel | `notifier_rapport_genere()` | Demandeur |
| Erreur système | ❌ Manuel | `notifier_erreur_systeme()` | Admins |

---

## 🚀 Points d'Intégration Recommandés

### À Intégrer dans votre système :

1. **✅ FAIT** - Création/Modification de fiches
2. **✅ FAIT** - Gestion des utilisateurs
3. **⏳ À FAIRE** - Analyses IA (reconnaissance faciale, analyse prédictive)
4. **⏳ À FAIRE** - Génération de rapports
5. **⏳ À FAIRE** - Opérations critiques (backup, maintenance)

---

## 🔍 Débogage

### Vérifier si les notifications sont créées

```python
from Notification.models import Notification

# Voir toutes les notifications d'un utilisateur
notifications = Notification.objects.filter(utilisateur=user)

# Voir les notifications non lues
notifications_non_lues = Notification.objects.filter(utilisateur=user, lue=False)

# Voir toutes les notifications créées aujourd'hui
from datetime import date
notifications_today = Notification.objects.filter(date_creation__date=date.today())
```

### Activer les logs

Dans vos vues, ajoutez des logs :

```python
import logging
logger = logging.getLogger(__name__)

logger.info(f"Notification envoyée à {utilisateur.username}")
```

---

## 📝 Notes Importantes

1. **Les signals sont actifs** - Les notifications pour fiches et utilisateurs sont automatiques
2. **Pas de duplication** - Les signals gèrent déjà la création de notifications, n'ajoutez pas de code manuel pour ces événements
3. **Permissions** - Seuls les utilisateurs authentifiés peuvent recevoir des notifications
4. **Performance** - Les notifications sont créées de manière asynchrone via les signals
5. **Erreurs** - Les erreurs de création de notifications sont loguées mais ne bloquent pas l'opération principale

---

## ✨ Prochaines Étapes

Pour activer complètement le système :

1. ✅ **Backend configuré** - Signals actifs
2. ✅ **Frontend prêt** - Toast + Page notifications
3. ⏳ **Intégrer dans les vues IA** - Ajouter les appels manuels
4. ⏳ **Intégrer dans les rapports** - Ajouter les appels manuels
5. ⏳ **Tester en conditions réelles** - Créer/modifier des fiches, utilisateurs, etc.

---

**Le système de notifications est maintenant opérationnel ! 🎉**

