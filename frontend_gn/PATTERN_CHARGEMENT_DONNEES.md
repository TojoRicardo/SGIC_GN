# 🔄 Pattern : Chargement Automatique des Données Avant Modification

## 🎯 Objectif

**Assurer que tous les formulaires de modification chargent et affichent les données existantes depuis le serveur avant toute modification.**

---

## 📋 Principe

```
1. L'utilisateur ouvre un formulaire de modification
2. ✅ Les données actuelles sont chargées depuis le serveur
3. ✅ Le formulaire affiche ces données
4. L'utilisateur modifie les champs
5. L'utilisateur sauvegarde
6. ✅ Les données sont rechargées depuis le serveur
7. ✅ Le formulaire affiche les nouvelles valeurs
```

---

## 🛠️ Hook Personnalisé : `useFormWithData`

### Fonctionnalités

✅ **Chargement automatique** des données au montage  
✅ **Rechargement** après modification  
✅ **Gestion du loading** et des erreurs  
✅ **Mise à jour facile** des champs  
✅ **Réinitialisation** du formulaire  

### Installation

Le hook est disponible dans : `frontend_gn/src/hooks/useFormWithData.js`

---

## 📖 Exemples d'Utilisation

### Exemple 1 : Modification d'Utilisateur

```jsx
import { useFormWithDataAndSubmit } from '../hooks/useFormWithData'
import { getUserById, updateUser } from '../services/userService'

const FormulaireUtilisateur = ({ userId }) => {
  const {
    formData,
    updateField,
    loading,
    submitting,
    error,
    submitError,
    handleSubmit,
    reloadData,
  } = useFormWithDataAndSubmit(
    // Fonction pour charger les données
    () => getUserById(userId),
    // Fonction pour soumettre
    (data) => updateUser(userId, data),
    // Données initiales (si pas de chargement)
    { nom: '', prenom: '', email: '' },
    // ID des données à charger
    userId
  )

  const onSubmit = async (e) => {
    e.preventDefault()
    try {
      await handleSubmit(formData)
      alert('Utilisateur modifié avec succès !')
      // Les données sont automatiquement rechargées
    } catch (err) {
      // Erreur déjà gérée
    }
  }

  if (loading) {
    return <div>Chargement des données...</div>
  }

  return (
    <form onSubmit={onSubmit}>
      {error && <div className="error">{error}</div>}
      {submitError && <div className="error">{submitError}</div>}
      
      <input
        type="text"
        value={formData.nom}
        onChange={(e) => updateField('nom', e.target.value)}
        placeholder="Nom"
      />
      
      <input
        type="text"
        value={formData.prenom}
        onChange={(e) => updateField('prenom', e.target.value)}
        placeholder="Prénom"
      />
      
      <input
        type="email"
        value={formData.email}
        onChange={(e) => updateField('email', e.target.value)}
        placeholder="Email"
      />
      
      <button type="submit" disabled={submitting}>
        {submitting ? 'Enregistrement...' : 'Sauvegarder'}
      </button>
      
      <button type="button" onClick={reloadData}>
        Annuler (Recharger)
      </button>
    </form>
  )
}
```

### Exemple 2 : Modification de Fiche Criminelle

```jsx
import { useFormWithDataAndSubmit } from '../hooks/useFormWithData'
import { getFicheById, updateFiche } from '../services/ficheService'

const FormulaireFicheCriminelle = ({ ficheId }) => {
  const {
    formData,
    updateField,
    updateFields,
    loading,
    submitting,
    handleSubmit,
    reloadData,
  } = useFormWithDataAndSubmit(
    () => getFicheById(ficheId),
    (data) => updateFiche(ficheId, data),
    {
      nom: '',
      prenom: '',
      dateNaissance: '',
      lieuNaissance: '',
      infractions: [],
    },
    ficheId
  )

  const onSubmit = async (e) => {
    e.preventDefault()
    await handleSubmit(formData)
  }

  if (loading) {
    return <Loader />
  }

  return (
    <form onSubmit={onSubmit}>
      <input
        value={formData.nom}
        onChange={(e) => updateField('nom', e.target.value)}
      />
      
      <input
        value={formData.prenom}
        onChange={(e) => updateField('prenom', e.target.value)}
      />
      
      <input
        type="date"
        value={formData.dateNaissance}
        onChange={(e) => updateField('dateNaissance', e.target.value)}
      />
      
      <button type="submit" disabled={submitting}>
        Sauvegarder
      </button>
      
      <button type="button" onClick={reloadData}>
        Annuler
      </button>
    </form>
  )
}
```

### Exemple 3 : Modification de Rôle

```jsx
import { useFormWithDataAndSubmit } from '../hooks/useFormWithData'
import { getRoleById, updateRole } from '../services/roleService'

const FormulaireRole = ({ roleId }) => {
  const {
    formData,
    setFormData,
    loading,
    submitting,
    handleSubmit,
  } = useFormWithDataAndSubmit(
    () => getRoleById(roleId),
    (data) => updateRole(roleId, data),
    { nom: '', permissions: [] },
    roleId
  )

  const togglePermission = (permission) => {
    setFormData(prev => ({
      ...prev,
      permissions: prev.permissions.includes(permission)
        ? prev.permissions.filter(p => p !== permission)
        : [...prev.permissions, permission]
    }))
  }

  if (loading) return <Loader />

  return (
    <form onSubmit={(e) => {
      e.preventDefault()
      handleSubmit(formData)
    }}>
      <input
        value={formData.nom}
        onChange={(e) => setFormData({ ...formData, nom: e.target.value })}
      />
      
      {/* Permissions */}
      {PERMISSIONS.map(perm => (
        <label key={perm}>
          <input
            type="checkbox"
            checked={formData.permissions.includes(perm)}
            onChange={() => togglePermission(perm)}
          />
          {perm}
        </label>
      ))}
      
      <button type="submit" disabled={submitting}>
        Sauvegarder
      </button>
    </form>
  )
}
```

---

## 🔧 Hooks Disponibles

### 1. `useFormWithData`

Pour formulaires simples avec chargement uniquement.

```javascript
const {
  formData,           // Données du formulaire
  setFormData,        // Modifier tout le formulaire
  loading,            // État de chargement
  error,              // Erreur de chargement
  isDataLoaded,       // Données chargées ?
  reloadData,         // Recharger depuis le serveur
  resetForm,          // Réinitialiser
  updateField,        // Modifier un champ
  updateFields,       // Modifier plusieurs champs
} = useFormWithData(
  fetchFunction,      // Fonction async de chargement
  initialData,        // Données par défaut
  dataId             // ID des données (optionnel)
)
```

### 2. `useFormSubmit`

Pour gérer uniquement la soumission.

```javascript
const {
  submitting,         // En cours de soumission ?
  submitError,        // Erreur de soumission
  submitSuccess,      // Soumission réussie ?
  handleSubmit,       // Fonction de soumission
  clearMessages,      // Effacer messages d'erreur/succès
} = useFormSubmit(
  submitFunction,     // Fonction async de soumission
  onSuccess,          // Callback succès (optionnel)
  onError            // Callback erreur (optionnel)
)
```

### 3. `useFormWithDataAndSubmit`

Combinaison des deux (recommandé).

```javascript
const {
  formData,
  setFormData,
  updateField,
  updateFields,
  loading,
  submitting,
  error,
  submitError,
  submitSuccess,
  handleSubmit,
  reloadData,
  resetForm,
} = useFormWithDataAndSubmit(
  fetchFunction,
  submitFunction,
  initialData,
  dataId
)
```

---

## 📁 Fichiers à Modifier

### Liste des Formulaires à Mettre à Jour

| Fichier | Description | Priorité |
|---------|-------------|----------|
| `components/utilisateurs/FormulaireUtilisateur.jsx` | Modification d'utilisateur | 🔴 Haute |
| `components/fiches-criminelles/FormulaireFicheCriminelle.jsx` | Modification de fiche | 🔴 Haute |
| `components/roles/FormulaireRole.jsx` | Modification de rôle | 🟡 Moyenne |
| `components/fiches-criminelles/FormulaireInfraction.jsx` | Modification d'infraction | 🟡 Moyenne |
| `src/pages/Profil.jsx` | ✅ Déjà implémenté | ✅ Fait |

---

## 🎨 Pattern d'Interface Utilisateur

### États à Afficher

```jsx
{loading && (
  <div className="flex items-center justify-center py-8">
    <Loader />
    <p className="ml-3">Chargement des données...</p>
  </div>
)}

{error && (
  <div className="bg-red-50 border-l-4 border-red-500 p-4">
    <p className="text-red-700">{error}</p>
  </div>
)}

{submitError && (
  <div className="bg-red-50 border-l-4 border-red-500 p-4">
    <p className="text-red-700">{submitError}</p>
  </div>
)}

{submitSuccess && (
  <div className="bg-green-50 border-l-4 border-green-500 p-4">
    <p className="text-green-700">Modifications enregistrées avec succès !</p>
  </div>
)}
```

---

## ✅ Checklist d'Implémentation

Pour chaque formulaire de modification :

- [ ] Importer `useFormWithDataAndSubmit`
- [ ] Créer fonction de chargement (`fetchFunction`)
- [ ] Créer fonction de soumission (`submitFunction`)
- [ ] Définir `initialData`
- [ ] Utiliser le hook avec les bons paramètres
- [ ] Afficher loader pendant `loading`
- [ ] Afficher erreurs si présentes
- [ ] Utiliser `updateField` ou `setFormData` pour les changements
- [ ] Appeler `handleSubmit` lors de la soumission
- [ ] Bouton "Annuler" appelle `reloadData`
- [ ] Tester le chargement initial
- [ ] Tester la modification
- [ ] Tester le rechargement après sauvegarde
- [ ] Tester le bouton Annuler

---

## 🧪 Tests à Effectuer

### Test 1 : Chargement Initial
```
1. Ouvrir un formulaire de modification
2. ✅ Vérifier que les données actuelles s'affichent
3. ✅ Vérifier que le loader apparaît puis disparaît
```

### Test 2 : Modification et Sauvegarde
```
1. Modifier plusieurs champs
2. Cliquer "Sauvegarder"
3. ✅ Vérifier le message de succès
4. ✅ Vérifier que les champs affichent les nouvelles valeurs
5. Rafraîchir la page (F5)
6. ✅ Vérifier que les modifications sont persistées
```

### Test 3 : Annulation
```
1. Modifier plusieurs champs
2. Cliquer "Annuler" (sans sauvegarder)
3. ✅ Vérifier que les valeurs originales sont restaurées
```

### Test 4 : Gestion d'Erreur
```
1. Modifier un champ avec une valeur invalide
2. Cliquer "Sauvegarder"
3. ✅ Vérifier qu'un message d'erreur s'affiche
4. ✅ Vérifier que les données ne sont pas perdues
5. Corriger la valeur
6. Sauvegarder à nouveau
7. ✅ Vérifier le succès
```

---

## 📚 Ressources

- **Hook principal** : `frontend_gn/src/hooks/useFormWithData.js`
- **Exemple d'implémentation** : `frontend_gn/src/pages/Profil.jsx`
- **Documentation** : Ce fichier

---

## 🚀 Prochaines Étapes

1. ✅ Hook créé et documenté
2. ⏳ Appliquer aux formulaires prioritaires
3. ⏳ Tester tous les formulaires
4. ⏳ Former l'équipe sur le pattern

---

## ✅ Statut

**Date** : Octobre 2025  
**Version** : 1.0  
**Statut** : 🟢 Prêt à utiliser

Le pattern est **documenté** et **prêt à être déployé** dans tout le projet.

