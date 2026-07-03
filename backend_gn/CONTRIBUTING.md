# 🤝 Guide de Contribution - SGIC Backend

Merci de contribuer au projet SGIC ! Ce guide vous aidera à contribuer efficacement.

---

## 📋 Table des Matières

1. [Code de Conduite](#code-de-conduite)
2. [Prérequis](#prérequis)
3. [Configuration Développement](#configuration-développement)
4. [Standards de Code](#standards-de-code)
5. [Processus de Contribution](#processus-de-contribution)
6. [Conventions de Nommage](#conventions-de-nommage)
7. [Tests](#tests)
8. [Documentation](#documentation)

---

## 📜 Code de Conduite

- ✅ Respecter tous les membres de l'équipe
- ✅ Accepter les critiques constructives
- ✅ Se concentrer sur ce qui est meilleur pour le projet
- ✅ Faire preuve d'empathie envers les autres contributeurs

---

## 🔧 Prérequis

Avant de contribuer, assurez-vous d'avoir :

- Python 3.9+
- PostgreSQL 13+
- Redis 6+
- Git
- Éditeur de code (VS Code recommandé)

---

## 🚀 Configuration Développement

### 1. Fork et Clone

```bash
# Fork le dépôt sur GitHub
# Puis cloner votre fork
git clone <votre-fork-url>
cd backend_gn
```

### 2. Créer une Branche

```bash
git checkout -b feature/ma-nouvelle-fonctionnalite
# ou
git checkout -b fix/correction-bug
```

### 3. Configurer l'Environnement

```bash
# Créer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Installer les dépendances de dev
pip install -r requirements/dev.txt

# Créer le .env
cp env_example_config.txt .env
# Remplir avec vos valeurs

# Migrations
python manage.py migrate
```

---

## 📏 Standards de Code

### Style Python (PEP 8)

Nous utilisons **Black** pour le formatage automatique et **Flake8** pour le linting.

```bash
# Formatter le code
black apps/

# Vérifier le style
flake8 apps/

# Type checking (optionnel)
mypy apps/
```

### Configuration Black

```python
# pyproject.toml
[tool.black]
line-length = 88
target-version = ['py39']
include = '\.pyi?$'
```

### Configuration Flake8

```ini
# .flake8
[flake8]
max-line-length = 88
exclude = migrations,venv,__pycache__
ignore = E203, W503
```

---

## 🎯 Processus de Contribution

### 1. Créer une Issue (si nécessaire)

Avant de commencer, créer une issue pour :
- Nouvelle fonctionnalité
- Bug découvert
- Amélioration proposée

### 2. Développer

```bash
# Créer une branche
git checkout -b feature/nom-descriptif

# Faire vos modifications
# ...

# Commiter régulièrement
git add .
git commit -m "feat: ajout de la fonctionnalité X"
```

### 3. Tester

```bash
# Lancer les tests
python manage.py test

# Vérifier la couverture
pytest --cov=apps --cov-report=html

# Vérifier le style
black apps/ --check
flake8 apps/
```

### 4. Push et Pull Request

```bash
# Push vers votre fork
git push origin feature/nom-descriptif

# Créer une Pull Request sur GitHub
# Remplir le template de PR
```

---

## 📝 Conventions de Commit

Nous utilisons **Conventional Commits** :

### Format

```
<type>(<scope>): <description>

[corps optionnel]

[pied optionnel]
```

### Types

- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation uniquement
- `style`: Formatage, points-virgules manquants, etc.
- `refactor`: Refactoring du code
- `test`: Ajout ou modification de tests
- `chore`: Maintenance, dépendances, etc.

### Exemples

```bash
# Nouvelle fonctionnalité
git commit -m "feat(biometrie): ajout de la validation d'empreintes"

# Correction de bug
git commit -m "fix(utilisateur): correction de la validation email"

# Documentation
git commit -m "docs(readme): mise à jour des instructions d'installation"

# Refactoring
git commit -m "refactor(criminel): optimisation des requêtes de recherche"
```

---

## 🏗️ Conventions de Nommage

### Fichiers et Dossiers

```
# Applications Django
apps/nom_application/

# Fichiers Python
snake_case.py

# Classes
class MaClasse(models.Model):
    pass
```

### Variables et Fonctions

```python
# Variables
ma_variable = "valeur"
NOM_CONSTANTE = "VALEUR"

# Fonctions
def ma_fonction():
    pass

def calculer_total_infractions():
    pass
```

### Modèles Django

```python
class CriminalFicheCriminelle(models.Model):
    """
    Docstring décrivant le modèle
    """
    # Champs en snake_case
    numero_fiche = models.CharField(max_length=50)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'criminel_fiche'
        verbose_name = "Fiche criminelle"
        verbose_name_plural = "Fiches criminelles"
    
    def __str__(self):
        return self.numero_fiche
```

### URLs

```python
# urls.py - kebab-case pour les URLs
path('fiches-criminelles/', views.FicheCriminelleViewSet.as_view())
path('types-infractions/', views.TypeInfractionViewSet.as_view())
```

---

## ✅ Tests

### Structure des Tests

```python
# apps/utilisateur/tests/test_models.py
from django.test import TestCase
from apps.utilisateur.models import UtilisateurModel

class UtilisateurModelTest(TestCase):
    """Tests du modèle Utilisateur"""
    
    def setUp(self):
        """Configuration avant chaque test"""
        self.utilisateur = UtilisateurModel.objects.create_user(
            username='test',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_creation_utilisateur(self):
        """Test de création d'un utilisateur"""
        self.assertIsNotNone(self.utilisateur)
        self.assertEqual(self.utilisateur.email, 'test@example.com')
    
    def test_str_representation(self):
        """Test de la représentation string"""
        self.assertEqual(str(self.utilisateur), 'test')
```

### Tests d'API

```python
# apps/utilisateur/tests/test_views.py
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse

class UtilisateurAPITest(APITestCase):
    """Tests des endpoints utilisateur"""
    
    def setUp(self):
        self.login_url = reverse('utilisateur-login')
    
    def test_login_valide(self):
        """Test de login avec credentials valides"""
        data = {
            'username': 'test',
            'password': 'testpass123'
        }
        response = self.client.post(self.login_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
```

### Couverture de Tests

Objectif : **≥ 80% de couverture**

```bash
# Générer le rapport de couverture
pytest --cov=apps --cov-report=html

# Ouvrir htmlcov/index.html dans un navigateur
```

---

## 📚 Documentation

### Docstrings

Utiliser le format **Google Style** :

```python
def calculer_correspondance_faciale(photo_id, seuil=0.8):
    """
    Calcule la correspondance faciale pour une photo.
    
    Args:
        photo_id (int): ID de la photo à analyser
        seuil (float): Seuil de confiance (0.0 à 1.0)
    
    Returns:
        dict: Résultats de la correspondance avec scores
        
    Raises:
        ValueError: Si le seuil est invalide
        PhotoNotFoundError: Si la photo n'existe pas
        
    Example:
        >>> resultat = calculer_correspondance_faciale(123, seuil=0.85)
        >>> print(resultat['score'])
        0.92
    """
    if not 0 <= seuil <= 1:
        raise ValueError("Le seuil doit être entre 0 et 1")
    # ...
```

### Commentaires

```python
# ✅ BON : Commentaire expliquant le "pourquoi"
# On utilise un timeout de 60s car l'IA peut prendre du temps
response = requests.post(url, timeout=60)

# ❌ MAUVAIS : Commentaire expliquant le "quoi" (évident)
# Créer une variable utilisateur
utilisateur = UtilisateurModel()
```

---

## 🔍 Review Process

### Checklist PR

Avant de soumettre une PR, vérifier :

- [ ] Le code suit les standards PEP 8
- [ ] Les tests passent tous
- [ ] La couverture de tests est maintenue/augmentée
- [ ] La documentation est à jour
- [ ] Les migrations sont incluses (si modèles modifiés)
- [ ] Pas de secrets/credentials dans le code
- [ ] Les dépendances sont à jour dans requirements/

### Critères d'Acceptation

Une PR sera acceptée si :

1. ✅ Tous les tests CI passent
2. ✅ Au moins 1 review approuvée
3. ✅ Pas de conflits avec main
4. ✅ La documentation est à jour
5. ✅ Le code respecte les standards

---

## 🚫 À Éviter

### ❌ Anti-patterns

```python
# ❌ MAUVAIS : Logique métier dans les views
class MonView(APIView):
    def post(self, request):
        # 100 lignes de logique métier ici
        pass

# ✅ BON : Logique dans un service
class MonView(APIView):
    def post(self, request):
        MonService.faire_quelque_chose(request.data)
```

### ❌ Secrets dans le Code

```python
# ❌ MAUVAIS
PASSWORD = "motdepasse123"

# ✅ BON
PASSWORD = os.environ.get('DB_PASSWORD')
```

### ❌ Imports Wildcard

```python
# ❌ MAUVAIS
from models import *

# ✅ BON
from apps.utilisateur.models import UtilisateurModel
```

---

## 🆘 Besoin d'Aide ?

- 📖 Lire la documentation dans `/docs`
- 💬 Demander sur le canal de discussion de l'équipe
- 🐛 Créer une issue sur GitHub
- 📧 Contacter les mainteneurs

---

## 🎉 Merci !

Votre contribution rend le projet SGIC meilleur pour tous. Merci de prendre le temps de suivre ces guidelines !

---

**Mainteneurs :**
- Équipe Backend SGIC
- Contact : dev.backend@gendarmerie.dz

