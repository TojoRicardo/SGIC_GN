# Guide de pagination par curseur pour les fiches criminelles

## Vue d'ensemble

La pagination par curseur est une méthode de pagination optimale pour les grandes listes, particulièrement adaptée aux APIs temps réel et aux applications avec beaucoup de données. Contrairement à la pagination par offset (page 1, 2, 3...), la pagination par curseur utilise un "marqueur" (cursor) pour indiquer la position dans le résultat.

### Avantages

- ✅ **Performance** : Pas de `OFFSET` SQL coûteux, utilise des index
- ✅ **Stabilité** : Pas de doublons ou éléments manqués lors de modifications
- ✅ **Scalabilité** : Fonctionne bien avec des millions d'enregistrements
- ✅ **Déterministe** : Ordre garanti grâce au tri composite

### Inconvénients

- ❌ Pas de navigation directe vers une page (pas de "page 5")
- ❌ Pas de count total (intentionnel pour la performance)
- ❌ Navigation uniquement avant/arrière

---

## 1. Configuration de la pagination

### Fichier : `criminel/pagination.py`

La classe `StableCursorPagination` est déjà configurée avec :

```python
- page_size = 25              # Taille par défaut
- page_size_query_param = 'limit'  # Paramètre pour contrôler la taille
- max_page_size = 200         # Limite maximale (sécurité)
- cursor_query_param = 'cursor'    # Nom du paramètre cursor
- ordering = '-date_creation', '-id'  # Tri déterministe
```

### Pourquoi `-date_creation, -id` ?

Le tri par `date_creation` seul peut créer des ambiguïtés si plusieurs fiches ont la même date. En ajoutant `id` comme second critère, on garantit un ordre **unique et déterministe**.

---

## 2. Utilisation dans un ViewSet

### Option A : Ajouter au ViewSet existant

Dans `criminel/views.py`, ajoutez simplement :

```python
from .pagination import StableCursorPagination

class CriminalFicheCriminelleViewSet(...):
    ...
    pagination_class = StableCursorPagination  # Ajoutez cette ligne
    ...
```

### Option B : Créer un ViewSet dédié

Utilisez `views_cursor_pagination.py` comme exemple pour créer un endpoint séparé.

**Important** : Le queryset DOIT être ordonné par `-date_creation, -id` :

```python
queryset = CriminalFicheCriminelle.objects.all().order_by('-date_creation', '-id')
```

---

## 3. Index PostgreSQL

### Migration : `0023_add_cursor_pagination_index.py`

Cette migration crée un index composite optimisé :

```sql
CREATE INDEX idx_criminal_fiche_criminelle_cursor_pagination
ON criminal_fiche_criminelle (date_creation DESC, id DESC);
```

**Pourquoi cet index ?**

- PostgreSQL peut utiliser cet index pour trier rapidement
- Pas besoin de trier en mémoire (trie sur disque)
- Performance constante même avec des millions d'enregistrements

**Appliquer la migration :**

```bash
python manage.py migrate criminel
```

---

## 4. Utilisation de l'API

### Requête initiale

```http
GET /api/fiches-criminelles-cursor/?limit=50
Authorization: Bearer <token>
```

**Réponse :**

```json
{
  "next": "http://api/fiches-criminelles-cursor/?cursor=cj0xJnA9MjAyNC0wMS0wMQ%3D%3D&limit=50",
  "previous": null,
  "results": [
    {
      "id": 123,
      "numero_fiche": "FC-2024-001",
      "nom": "Dupont",
      "prenom": "Jean",
      "date_creation": "2024-01-15T10:30:00Z",
      ...
    },
    ...
  ]
}
```

### Page suivante

```http
GET /api/fiches-criminelles-cursor/?cursor=cj0xJnA9MjAyNC0wMS0wMQ%3D%3D&limit=50
```

### Page précédente

Utilisez l'URL dans `previous` de la réponse précédente.

---

## 5. Erreurs communes et solutions

### ❌ Erreur : Doublons dans les résultats

**Cause :** L'ordre de tri a changé pendant la pagination, ou plusieurs enregistrements ont la même `date_creation` sans tri secondaire.

**Solution :** 
- Vérifiez que `ordering = '-date_creation', '-id'` est bien défini
- Ne modifiez pas l'ordre pendant la pagination
- Utilisez toujours le tri composite (date + id)

### ❌ Erreur : Éléments manqués

**Cause :** Un nouvel enregistrement a été créé avec une `date_creation` plus récente que le cursor actuel.

**Solution :** C'est normal avec la pagination par curseur. Les nouveaux éléments apparaîtront en haut de la liste lors d'un rafraîchissement. C'est le comportement attendu pour les feeds temps réel.

### ❌ Erreur : Tri non déterministe

**Cause :** Tri uniquement par `date_creation` sans second critère.

**Solution :** Ajoutez toujours `id` (ou un autre identifiant unique) comme second critère :

```python
ordering = '-date_creation', '-id'  # ✅ Correct
ordering = '-date_creation'          # ❌ Peut créer des ambiguïtés
```

### ❌ Erreur : Performance lente

**Cause :** Pas d'index sur les champs de tri.

**Solution :** Appliquez la migration `0023_add_cursor_pagination_index.py` pour créer l'index.

### ❌ Erreur : "Invalid cursor"

**Cause :** Le cursor a été modifié ou corrompu côté client.

**Solution :** 
- Ne modifiez jamais le cursor manuellement
- Utilisez-le tel quel depuis la réponse API
- En cas d'erreur, recommencez depuis la première page

---

## 6. Bonnes pratiques

### ✅ À faire

1. **Respecter l'ordre** : Ne modifiez jamais l'ordre de tri pendant la pagination
2. **Utiliser l'index** : Créez toujours l'index composite sur les champs de tri
3. **Limiter la taille** : Utilisez `max_page_size` pour éviter les abus
4. **Gérer les erreurs** : Vérifiez toujours `response.ok` côté client
5. **Curseur opaque** : Ne tentez jamais de décoder/parser le cursor

### ❌ À éviter

1. **Modifier l'ordre** pendant la pagination
2. **Décoder le cursor** côté client
3. **Demander un count total** (pas disponible avec cursor pagination)
4. **Utiliser un offset** en même temps que le cursor
5. **Oublier l'index** sur les champs de tri

---

## 7. Comparaison avec la pagination par offset

| Critère | Cursor Pagination | Offset Pagination |
|---------|-------------------|-------------------|
| Performance | ✅ Constante | ❌ Dégradée avec l'offset |
| Stabilité | ✅ Pas de doublons | ❌ Risque de doublons |
| Navigation | ❌ Avant/arrière uniquement | ✅ Accès direct à une page |
| Count total | ❌ Non disponible | ✅ Disponible |
| Scalabilité | ✅ Excellente | ❌ Limite à ~10k résultats |

---

## 8. Exemple complet (React)

Voir `cursor_pagination_example_react.md` pour des exemples complets de code React/JavaScript.

---

## 9. Tests

Pour tester la pagination :

```python
# tests/test_cursor_pagination.py
from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

class CursorPaginationTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        # Créer des fiches de test...
    
    def test_cursor_pagination(self):
        response = self.client.get('/api/fiches-criminelles-cursor/?limit=10')
        self.assertEqual(response.status_code, 200)
        self.assertIn('next', response.data)
        self.assertIn('results', response.data)
        
        # Tester la page suivante
        if response.data['next']:
            next_response = self.client.get(response.data['next'])
            self.assertEqual(next_response.status_code, 200)
```

---

## 10. Support

Pour toute question ou problème :
1. Vérifiez que l'index est créé : `\d+ criminal_fiche_criminelle` dans psql
2. Vérifiez l'ordre du queryset : doit être `-date_creation, -id`
3. Vérifiez les logs Django pour les erreurs SQL
4. Testez avec `limit=1` pour isoler le problème

---

**Dernière mise à jour :** 2024

