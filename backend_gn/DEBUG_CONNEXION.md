# 🔍 Guide de Débogage - Erreur "Mot de passe incorrect"

## Problème

Vous recevez l'erreur **"Mot de passe incorrect. Veuillez réessayer."** lors de la connexion.

## Solutions possibles

### 1. Vérifier que le mot de passe est correct

Assurez-vous que :
- Vous utilisez le bon mot de passe
- Il n'y a pas d'espaces avant/après le mot de passe
- La casse (majuscules/minuscules) est correcte

### 2. Réinitialiser le mot de passe d'un utilisateur

Si vous pensez que le mot de passe est mal stocké dans la base de données, réinitialisez-le :

```bash
python manage.py reset_user_password <email_ou_username>
```

**Exemple :**
```bash
python manage.py reset_user_password tojoricardo@gmail.com
```

Un mot de passe sera généré automatiquement et affiché.

**Ou avec un mot de passe spécifique :**
```bash
python manage.py reset_user_password tojoricardo@gmail.com --password "MonNouveauMotDePasse123"
```

### 3. Vérifier les logs Django

Regardez les logs dans la console Django pour voir :
- Si l'utilisateur est trouvé
- Si le mot de passe est vérifié
- Les détails de l'erreur

Cherchez des messages comme :
```
Vérification mot de passe pour username: type=..., len=...
Échec de connexion pour username - mot de passe incorrect
```

### 4. Vérifier le statut de l'utilisateur

Assurez-vous que :
- L'utilisateur n'est pas suspendu (`statut != 'suspendu'`)
- L'utilisateur est actif (`is_active = True`)

Pour vérifier :
```bash
python manage.py shell
```

Puis dans le shell Python :
```python
from utilisateur.models import UtilisateurModel
user = UtilisateurModel.objects.get(email="votre_email@example.com")
print(f"Statut: {user.statut}")
print(f"Actif: {user.is_active}")
print(f"A un mot de passe: {bool(user.password)}")
```

### 5. Créer un nouvel utilisateur de test

Si le problème persiste, créez un nouvel utilisateur pour tester :

```bash
python manage.py shell
```

```python
from utilisateur.models import UtilisateurModel
user = UtilisateurModel.objects.create_user(
    username='test_user',
    email='test@example.com',
    password='TestPassword123!',
    statut='actif'
)
print(f"Utilisateur créé: {user.username}")
```

Puis essayez de vous connecter avec :
- Email: `test@example.com`
- Mot de passe: `TestPassword123!`

### 6. Vérifier la configuration AUTH_USER_MODEL

Assurez-vous que `AUTH_USER_MODEL` est correctement configuré dans `settings.py` :

```python
AUTH_USER_MODEL = 'utilisateur.UtilisateurModel'
```

## Commandes utiles

### Réinitialiser le mot de passe
```bash
python manage.py reset_user_password <email> --password "NouveauMotDePasse"
```

### Vérifier un utilisateur
```bash
python manage.py shell
```
```python
from utilisateur.models import UtilisateurModel
user = UtilisateurModel.objects.get(email="email@example.com")
print(user.username, user.email, user.statut, user.is_active)
```

### Lister tous les utilisateurs
```bash
python manage.py shell
```
```python
from utilisateur.models import UtilisateurModel
for user in UtilisateurModel.objects.all():
    print(f"{user.username} ({user.email}) - Statut: {user.statut}, Actif: {user.is_active}")
```

## Si le problème persiste

1. Vérifiez les logs Django complets
2. Vérifiez que le serveur Django est bien démarré
3. Vérifiez que la base de données est accessible
4. Essayez de vous connecter avec un autre utilisateur
5. Vérifiez que le frontend envoie bien les données (email et password) dans la requête

