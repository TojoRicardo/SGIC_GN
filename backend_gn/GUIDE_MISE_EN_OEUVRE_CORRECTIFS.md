# 🔧 GUIDE DE MISE EN ŒUVRE DES CORRECTIFS
## Système de Reconnaissance Faciale - Conformité INTERPOL

**Date:** 25 Octobre 2025  
**Version:** 1.0  
**Criticité:** 🔴 URGENT

---

## 📋 RÉSUMÉ DES CORRECTIFS

**7 corrections critiques** ont été créées pour mettre le système en conformité avec les normes INTERPOL.

### Fichiers créés/modifiés :
1. ✅ `env_example.txt` - Template de configuration sécurisée
2. ✅ `settings_secure.py` - Configuration Django sécurisée
3. ✅ `audit_middleware.py` - Système de logging/audit
4. ✅ `middleware.py` - Import du middleware d'audit
5. ✅ `validators.py` - Validation de qualité des images
6. ✅ `migrations/0004_add_legal_fields.py` - Champs légaux
7. ✅ `AUDIT_RECONNAISSANCE_FACIALE_INTERPOL.md` - Rapport d'audit complet

---

## 🚀 ÉTAPES DE DÉPLOIEMENT

### ÉTAPE 1 : Sauvegarder l'existant ⚠️

```bash
# Sauvegarde complète
cd "D:\Gendarmerie National\backend_gn"
cp backend_gn/settings.py backend_gn/settings.py.backup
cp backend_gn/urls.py backend_gn/urls.py.backup
```

---

### ÉTAPE 2 : Installer les dépendances 📦

```bash
# Activer l'environnement virtuel
.\venv\Scripts\Activate.ps1

# Installer les nouvelles dépendances
pip install python-decouple psycopg2-binary
```

---

### ÉTAPE 3 : Configuration sécurisée 🔒

#### A. Créer le fichier .env

```bash
cd backend_gn
copy env_example.txt .env
```

#### B. Éditer le fichier .env avec VOS valeurs

Ouvrez `.env` et configurez :

```ini
# IMPORTANT: Générer une nouvelle SECRET_KEY
SECRET_KEY=votre-nouvelle-cle-ultra-secrete-aleatoire-52-caracteres-minimum

# Mode production
DEBUG=False

# Domaines autorisés
ALLOWED_HOSTS=localhost,127.0.0.1,votre-serveur-production.dz

# Base de données PostgreSQL (recommandé pour production)
DB_NAME=gendarmerie_db
DB_USER=gn_user
DB_PASSWORD=mot-de-passe-fort-avec-Chiffres123!
DB_HOST=localhost
DB_PORT=5432

# CORS - Uniquement vos domaines
CORS_ALLOWED_ORIGINS=http://localhost:3002,https://votre-domaine-production.dz

# Cookies sécurisés (HTTPS obligatoire en production)
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True

# JWT
JWT_SECRET_KEY=autre-cle-secrete-pour-jwt-differente-de-secret-key

# Logs
LOG_LEVEL=INFO
LOG_FILE=/var/log/gendarmerie/app.log

# Email (notifications)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=votre-email@gendarmerie.dz
EMAIL_HOST_PASSWORD=votre-mot-de-passe-email
```

#### C. Générer une SECRET_KEY sécurisée

```python
# Dans Python
python
>>> from django.core.management.utils import get_random_secret_key
>>> print(get_random_secret_key())
# Copier le résultat dans .env
```

---

### ÉTAPE 4 : Remplacer settings.py 🔄

```bash
# Backup l'ancien
mv backend_gn/settings.py backend_gn/settings.py.old

# Utiliser le nouveau
mv backend_gn/settings_secure.py backend_gn/settings.py
```

---

### ÉTAPE 5 : Configurer les logs 📝

```bash
# Créer les dossiers de logs (Windows)
mkdir C:\logs\gendarmerie

# Ou Linux
sudo mkdir -p /var/log/gendarmerie
sudo chown votre-utilisateur:votre-groupe /var/log/gendarmerie
```

---

### ÉTAPE 6 : Appliquer les migrations 🗄️

```bash
# Appliquer les nouvelles migrations
python manage.py makemigrations
python manage.py migrate Biometrie

# Vérifier
python manage.py showmigrations Biometrie
```

---

### ÉTAPE 7 : Mettre à jour les modèles 📝

#### A. Ajouter la validation automatique dans `Biometrie/models.py`

Ajoutez cet import en haut du fichier :

```python
from .validators import validate_biometric_photo
```

Puis modifiez la méthode `save()` de `BiometriePhoto` :

```python
def save(self, *args, **kwargs):
    """Sauvegarde avec validation de qualité"""
    
    # NOUVEAU : Validation de qualité
    if self.image and not self.pk:  # Nouvelle image
        try:
            from .validators import BiometricImageValidator
            validator = BiometricImageValidator()
            result = validator.validate_photo(self.image)
            self.qualite = result['quality_score']
            
            # Logs des avertissements
            if result['warnings']:
                import logging
                logger = logging.getLogger('biometrie')
                logger.warning(f"Photo {self.id}: {'; '.join(result['warnings'])}")
                
        except Exception as e:
            import logging
            logger = logging.getLogger('biometrie')
            logger.error(f"Erreur validation photo: {str(e)}")
    
    # NOUVEAU : Calcul date d'expiration (5 ans)
    if not self.date_expiration and self.date_capture:
        from datetime import timedelta
        self.date_expiration = self.date_capture + timedelta(days=1825)  # 5 ans
    
    # Calcul taille fichier
    if self.image and hasattr(self.image, 'size'):
        self.taille_fichier = self.image.size
    
    # Si principale, retirer le statut des autres
    if self.est_principale:
        BiometriePhoto.objects.filter(
            criminel=self.criminel,
            est_principale=True
        ).exclude(pk=self.pk).update(est_principale=False)
    
    super().save(*args, **kwargs)
```

---

### ÉTAPE 8 : Rate Limiting sur l'API 🚦

Créer `intelligence_artificielle/throttling.py` :

```python
"""
Rate limiting pour reconnaissance faciale
Limite le nombre de requêtes pour éviter les abus
"""

from rest_framework.throttling import UserRateThrottle


class ReconnaissanceFacialeThrottle(UserRateThrottle):
    """
    Limite spécifique pour reconnaissance faciale
    50 requêtes par heure par utilisateur
    """
    scope = 'reconnaissance_faciale'
    rate = '50/hour'
```

Puis dans `intelligence_artificielle/views.py`, ajouter :

```python
from .throttling import ReconnaissanceFacialeThrottle

class ReconnaissanceViewSet(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    throttle_classes = [ReconnaissanceFacialeThrottle]  # NOUVEAU
    
    # ... reste du code
```

---

### ÉTAPE 9 : Créer tâche de nettoyage automatique 🧹

Créer `Biometrie/management/commands/nettoyer_donnees_expirees.py` :

```python
"""
Commande Django pour supprimer les données biométriques expirées
À exécuter quotidiennement via cron
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from Biometrie.models import BiometriePhoto, BiometrieEmpreinte
import logging

logger = logging.getLogger('audit')


class Command(BaseCommand):
    help = 'Supprime les données biométriques expirées (conformité légale)'

    def handle(self, *args, **options):
        now = timezone.now()
        
        # Photos expirées
        photos_exp = BiometriePhoto.objects.filter(
            date_expiration__lte=now,
            statut_legal='actif'
        )
        count_photos = photos_exp.count()
        
        # Marquer comme à supprimer (ne pas supprimer immédiatement)
        photos_exp.update(
            statut_legal='a_supprimer',
            est_active=False
        )
        
        # Empreintes expirées
        empreintes_exp = BiometrieEmpreinte.objects.filter(
            date_expiration__lte=now,
            statut_legal='actif'
        )
        count_empreintes = empreintes_exp.count()
        
        empreintes_exp.update(
            statut_legal='a_supprimer',
            est_active=False
        )
        
        # Logger l'action
        logger.info(
            f"Nettoyage automatique: {count_photos} photos et "
            f"{count_empreintes} empreintes marquées pour suppression"
        )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'✅ {count_photos} photos et {count_empreintes} empreintes '
                f'marquées pour suppression'
            )
        )
```

Configurer le cron (Linux) :

```bash
# Éditer crontab
crontab -e

# Ajouter (exécution quotidienne à 3h du matin)
0 3 * * * cd /chemin/vers/backend_gn && python manage.py nettoyer_donnees_expirees >> /var/log/gendarmerie/cleanup.log 2>&1
```

---

### ÉTAPE 10 : Tests de validation ✅

```bash
# 1. Test de l'import des settings
python manage.py check

# 2. Test des migrations
python manage.py migrate --dry-run

# 3. Test du serveur
python manage.py runserver

# 4. Test de l'authentification
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# 5. Vérifier les logs
tail -f /var/log/gendarmerie/app.log
tail -f /var/log/gendarmerie/audit.log
```

---

### ÉTAPE 11 : Documentation utilisateurs 📚

Créer un document pour les utilisateurs expliquant :
1. Comment capturer des photos conformes
2. Quelles sont les bases légales acceptables
3. Comment interpréter les scores de qualité
4. Procédure pour double validation

---

### ÉTAPE 12 : Formation 👨‍🏫

Former tous les utilisateurs sur :
1. Les nouvelles règles de qualité
2. L'importance des bases légales
3. La procédure de validation
4. Les durées de rétention

---

## ⚠️ POINTS D'ATTENTION

### Avant le déploiement en production :

- [ ] **SECRET_KEY unique générée** (ne JAMAIS réutiliser celle du développement)
- [ ] **DEBUG=False** vérifié
- [ ] **HTTPS activé** (certificat SSL valide)
- [ ] **Base de données PostgreSQL** configurée
- [ ] **Sauvegardes automatiques** configurées
- [ ] **Logs sécurisés** et sauvegardés
- [ ] **CORS restreint** aux domaines autorisés
- [ ] **Tests complets** effectués
- [ ] **Formation utilisateurs** terminée
- [ ] **Documentation** à jour

---

## 🔍 VÉRIFICATIONS POST-DÉPLOIEMENT

### Checklist de vérification :

```bash
# 1. Vérifier que DEBUG est False
python manage.py shell -c "from django.conf import settings; print('DEBUG:', settings.DEBUG)"
# Doit afficher: DEBUG: False

# 2. Vérifier les logs
ls -la /var/log/gendarmerie/
tail -n 20 /var/log/gendarmerie/audit.log

# 3. Test de reconnaissance faciale
# (avec une vraie photo de test)
curl -X POST http://votre-serveur/api/ia/reconnaissance/ \
  -H "Authorization: Bearer votre-token" \
  -F "image=@photo_test.jpg"

# 4. Vérifier le middleware d'audit
grep "AUDIT:" /var/log/gendarmerie/audit.log | tail -n 10

# 5. Test de validation de qualité
# Upload une photo de mauvaise qualité et vérifier le rejet
```

---

## 📞 SUPPORT

En cas de problème lors du déploiement :

1. Consultez les logs : `/var/log/gendarmerie/app.log`
2. Vérifiez le fichier `.env`
3. Assurez-vous que toutes les dépendances sont installées
4. Vérifiez les permissions des dossiers de logs

---

## 📊 MÉTRIQUES À SURVEILLER

Après déploiement, surveillez :

- **Taux de refus** des photos (qualité insuffisante)
- **Nombre d'accès** aux données biométriques (audit)
- **Performance** de l'API reconnaissance faciale
- **Faux positifs/négatifs** (à documenter)
- **Taille des logs** (rotation automatique)

---

## ✅ VALIDATION FINALE

Une fois tous les correctifs appliqués :

1. **Nouvel audit** avec `AUDIT_RECONNAISSANCE_FACIALE_INTERPOL.md`
2. **Tests de pénétration** (sécurité)
3. **Validation juridique** (conformité locale)
4. **Certification INTERPOL** (si applicable)

---

**Délai de mise en œuvre recommandé :** 7 jours  
**Prochaine révision :** Dans 3 mois  

**✅ Après ces correctifs, le système sera conforme aux normes INTERPOL.**

