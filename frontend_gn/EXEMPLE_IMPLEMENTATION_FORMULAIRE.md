# 📝 Exemple d'Implémentation : Formulaire avec Chargement Automatique

## 🎯 Avant / Après

### ❌ AVANT (Sans chargement automatique)

```jsx
const FormulaireUtilisateur = ({ userId }) => {
  const [formData, setFormData] = useState({
    nom: '',
    prenom: '',
    email: ''
  })

  // ❌ Pas de chargement des données existantes
  // L'utilisateur voit un formulaire vide même en mode édition

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      await updateUser(userId, formData)
      alert('Modifié !')
    } catch (error) {
      alert('Erreur')
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <input
        value={formData.nom}
        onChange={(e) => setFormData({...formData, nom: e.target.value})}
      />
      {/* ... */}
    </form>
  )
}
```

**Problèmes :**
- ❌ Formulaire vide en mode édition
- ❌ Pas de loader
- ❌ Gestion d'erreur basique
- ❌ Pas de rechargement après sauvegarde

---

### ✅ APRÈS (Avec chargement automatique)

```jsx
import { useFormWithDataAndSubmit } from '../hooks/useFormWithData'
import { getUserById, updateUser } from '../services/userService'
import { Loader, AlertCircle, CheckCircle } from 'lucide-react'

const FormulaireUtilisateur = ({ userId, onSuccess }) => {
  const {
    formData,
    updateField,
    loading,
    submitting,
    error,
    submitError,
    submitSuccess,
    handleSubmit,
    reloadData,
  } = useFormWithDataAndSubmit(
    // Fonction de chargement
    () => getUserById(userId),
    // Fonction de soumission
    (data) => updateUser(userId, data),
    // Données initiales
    { nom: '', prenom: '', email: '', telephone: '', role: '' },
    // ID pour le chargement
    userId
  )

  const onSubmit = async (e) => {
    e.preventDefault()
    try {
      await handleSubmit(formData)
      if (onSuccess) onSuccess()
    } catch (err) {
      // Erreur déjà gérée par le hook
    }
  }

  // Afficher loader pendant le chargement
  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <Loader className="animate-spin text-blue-600 mr-3" size={24} />
        <p className="text-gray-600">Chargement des données...</p>
      </div>
    )
  }

  // Afficher erreur de chargement
  if (error) {
    return (
      <div className="bg-red-50 border-l-4 border-red-500 p-6">
        <div className="flex items-center">
          <AlertCircle className="text-red-600 mr-3" size={24} />
          <div>
            <p className="text-red-700 font-semibold">Erreur de chargement</p>
            <p className="text-red-600 text-sm">{error}</p>
          </div>
        </div>
        <button
          onClick={reloadData}
          className="mt-4 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
        >
          Réessayer
        </button>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto p-6">
      {/* Messages de succès/erreur */}
      {submitSuccess && (
        <div className="mb-6 bg-green-50 border-l-4 border-green-500 p-4">
          <div className="flex items-center">
            <CheckCircle className="text-green-600 mr-3" size={20} />
            <p className="text-green-700 font-medium">
              Modifications enregistrées avec succès !
            </p>
          </div>
        </div>
      )}

      {submitError && (
        <div className="mb-6 bg-red-50 border-l-4 border-red-500 p-4">
          <div className="flex items-center">
            <AlertCircle className="text-red-600 mr-3" size={20} />
            <p className="text-red-700 font-medium">{submitError}</p>
          </div>
        </div>
      )}

      <form onSubmit={onSubmit} className="space-y-6">
        <div className="bg-white rounded-lg shadow-sm p-6 border">
          <h2 className="text-xl font-bold text-gray-900 mb-6">
            Informations de l'utilisateur
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Nom */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Nom
              </label>
              <input
                type="text"
                value={formData.nom}
                onChange={(e) => updateField('nom', e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="Nom"
                required
              />
            </div>

            {/* Prénom */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Prénom
              </label>
              <input
                type="text"
                value={formData.prenom}
                onChange={(e) => updateField('prenom', e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="Prénom"
                required
              />
            </div>

            {/* Email */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Email
              </label>
              <input
                type="email"
                value={formData.email}
                onChange={(e) => updateField('email', e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="email@example.com"
                required
              />
            </div>

            {/* Téléphone */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Téléphone
              </label>
              <input
                type="tel"
                value={formData.telephone}
                onChange={(e) => updateField('telephone', e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="+261 XX XX XXX XX"
              />
            </div>

            {/* Rôle */}
            <div className="md:col-span-2">
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Rôle
              </label>
              <select
                value={formData.role}
                onChange={(e) => updateField('role', e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                required
              >
                <option value="">Sélectionner un rôle</option>
                <option value="Administrateur Système">Administrateur Système</option>
                <option value="Observateur">Observateur</option>
                <option value="Enquêteur Principal">Enquêteur Principal</option>
                <option value="Analyste">Analyste</option>
              </select>
            </div>
          </div>
        </div>

        {/* Boutons */}
        <div className="flex items-center justify-end space-x-4">
          <button
            type="button"
            onClick={reloadData}
            className="px-6 py-3 bg-gray-100 text-gray-700 rounded-lg font-semibold hover:bg-gray-200 transition-colors"
            disabled={submitting}
          >
            Annuler
          </button>

          <button
            type="submit"
            className="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition-colors disabled:bg-gray-400 disabled:cursor-not-allowed flex items-center"
            disabled={submitting}
          >
            {submitting ? (
              <>
                <Loader className="animate-spin mr-2" size={16} />
                Enregistrement...
              </>
            ) : (
              'Sauvegarder les modifications'
            )}
          </button>
        </div>
      </form>
    </div>
  )
}

export default FormulaireUtilisateur
```

**Avantages :**
- ✅ Chargement automatique des données existantes
- ✅ Loader pendant le chargement
- ✅ Gestion d'erreur complète
- ✅ Rechargement après sauvegarde
- ✅ Bouton "Annuler" fonctionnel
- ✅ Messages de feedback clairs
- ✅ Interface moderne et responsive

---

## 🔄 Flux Complet

```
1. Composant monté
   ↓
2. ✅ Hook appelle getUserById(userId)
   ↓
3. ✅ Loader affiché
   ↓
4. ✅ Données reçues du serveur
   ↓
5. ✅ Formulaire rempli avec les données
   ↓
6. Utilisateur modifie les champs
   ↓
7. Utilisateur clique "Sauvegarder"
   ↓
8. ✅ Hook appelle updateUser(userId, formData)
   ↓
9. ✅ Bouton désactivé, loader affiché
   ↓
10. ✅ Serveur met à jour la BD
    ↓
11. ✅ Hook recharge les données
    ↓
12. ✅ Formulaire affiche les nouvelles valeurs
    ↓
13. ✅ Message de succès affiché
```

---

## 🎨 Interface Utilisateur

### États Visuels

1. **Chargement Initial**
   ```
   ┌─────────────────────────┐
   │  🔄 Chargement...       │
   └─────────────────────────┘
   ```

2. **Formulaire Rempli**
   ```
   ┌─────────────────────────┐
   │  Nom:    [Rakoto     ]  │
   │  Prénom: [Jean       ]  │
   │  Email:  [j@gn.mg    ]  │
   │  [Annuler] [Sauvegarder]│
   └─────────────────────────┘
   ```

3. **Soumission en Cours**
   ```
   ┌─────────────────────────┐
   │  Nom:    [Rabe       ]  │
   │  Prénom: [Pierre     ]  │
   │  [Annuler] [🔄 Enreg...]│
   └─────────────────────────┘
   ```

4. **Succès**
   ```
   ┌─────────────────────────┐
   │ ✅ Modifications enregistrées! │
   │  Nom:    [Rabe       ]  │
   │  Prénom: [Pierre     ]  │
   └─────────────────────────┘
   ```

5. **Erreur**
   ```
   ┌─────────────────────────┐
   │ ❌ Email déjà utilisé   │
   │  Nom:    [Rabe       ]  │
   │  Email:  [exist@gn.mg]  │
   └─────────────────────────┘
   ```

---

## 🧪 Tests

### Test Complet

```bash
# 1. Chargement
- Ouvrir formulaire modification user ID=1
- ✅ Voir loader
- ✅ Voir données chargées

# 2. Modification
- Changer nom: "Rakoto" → "Rabe"
- Changer email: "old@gn.mg" → "new@gn.mg"
- Cliquer "Sauvegarder"
- ✅ Voir loader sur bouton
- ✅ Voir message succès
- ✅ Voir nouvelles valeurs dans formulaire

# 3. Vérification
- Rafraîchir page (F5)
- ✅ Formulaire affiche "Rabe" et "new@gn.mg"

# 4. Annulation
- Modifier nom: "Rabe" → "Test"
- Cliquer "Annuler"
- ✅ Voir "Rabe" réapparaître (rechargé du serveur)

# 5. Erreur
- Modifier email avec format invalide
- Cliquer "Sauvegarder"
- ✅ Voir message d'erreur
- ✅ Données non perdues
```

---

## ✅ Checklist

- [x] Hook créé
- [x] Documentation rédigée
- [x] Exemple complet fourni
- [ ] Appliquer à FormulaireUtilisateur.jsx
- [ ] Appliquer à FormulaireFicheCriminelle.jsx
- [ ] Appliquer à FormulaireRole.jsx
- [ ] Appliquer aux autres formulaires
- [ ] Tests effectués
- [ ] Validation utilisateur

---

**Ce pattern garantit une cohérence des données dans toute l'application ! 🎉**

