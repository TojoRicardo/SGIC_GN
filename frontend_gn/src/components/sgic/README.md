# Composants UI Standardisés SGIC

Ce dossier contient tous les composants UI standardisés selon les normes SGIC pour garantir une cohérence totale dans l'interface.

## 📐 Standards de Taille

### Layout
- **Largeur pages max** : 1280px (`sgic-container`)
- **Marges horizontales** : 24px
- **Espacements sections** : 32px
- **Hauteur minimale écran** : 100vh

### Composants
- **Boutons** : 44px de hauteur, padding 14px, border-radius 10px
- **Inputs** : 44px de hauteur, padding 16px, border-radius 8px
- **Cartes** : 360px × 220px (min-height), padding 16px, border-radius 12px
- **Tableaux** : lignes de 48px de hauteur
- **Icônes** : 20-24px

### Typographie
- **Titre** : 22px
- **Sous-titre** : 18px
- **Texte normal** : 16px
- **Texte secondaire** : 14px

## 🖼️ Images Standardisées

### Images Criminelles
- **Profil (face, gauche, droit)** : 350×450px
- **Miniature liste** : 96×96px

### Preuves et Fichiers
- **Images de preuve** : max-width 480px
- **Aperçu PDF** : max-height 600px
- **Empreintes digitales** : 350×450px
- **Icônes preuves** : 32×32px

## 🎨 Composants Disponibles

### SGICButton
Bouton standardisé avec toutes les variantes.

```jsx
import { SGICButton } from '@/components/sgic'
import { Save } from 'lucide-react'

<SGICButton variant="primary" icon={Save}>
  Enregistrer
</SGICButton>

// Variantes: primary, secondary, danger, outline
// Tailles: standard (44px), sm (40px), lg (48px)
```

### SGICInput
Champ de saisie standardisé.

```jsx
import { SGICInput } from '@/components/sgic'
import { User } from 'lucide-react'

<SGICInput
  label="Nom"
  placeholder="Entrez votre nom"
  icon={User}
  iconPosition="left"
/>

// Tailles: standard (44px), sm (40px), lg (48px)
```

### SGICCard
Carte standardisée.

```jsx
import { SGICCard } from '@/components/sgic'

<SGICCard variant="standard" hover>
  <h3>Titre</h3>
  <p>Contenu de la carte</p>
</SGICCard>

// Variantes: standard (360×220px), full (100% width)
```

### SGICImagePreview
Aperçu d'image standardisé pour les profils criminels.

```jsx
import { SGICImagePreview } from '@/components/sgic'

// Image de profil
<SGICImagePreview
  src="/path/to/image.jpg"
  alt="Photo de profil"
  type="profile" // ou 'thumb', 'evidence', 'fingerprint'
/>

// Types:
// - profile: 350×450px (face, profil gauche, profil droit)
// - thumb: 96×96px (miniature liste)
// - evidence: max-width 480px (images preuves)
// - fingerprint: 350×450px (empreintes)
```

### SGICEvidencePreview
Aperçu de preuve standardisé (images, PDF, empreintes).

```jsx
import { SGICEvidencePreview } from '@/components/sgic'

<SGICEvidencePreview
  src="/path/to/evidence.jpg"
  alt="Preuve"
  type="image" // 'image', 'pdf', 'fingerprint', 'document'
  fileName="evidence.jpg"
/>
```

### SGICSection
Section avec espacement standardisé.

```jsx
import { SGICSection } from '@/components/sgic'

<SGICSection title="Titre de section" subtitle="Description">
  <p>Contenu de la section</p>
</SGICSection>
```

## 📱 Responsive

### Mobile (< 768px)
- Tout passe en single column
- Marges réduites à 16px
- Cartes à 100% width
- Images à 100% width
- Boutons/inputs: 40px de hauteur

### Tablette (768-1024px)
- Grille 2 colonnes
- Images à 50% width (max 350px)

### Desktop (> 1024px)
- Layout large 1280px max
- Toutes les tailles standard

## 🎯 Utilisation des Classes CSS

### Container
```jsx
<div className="sgic-container">
  {/* Contenu avec max-width 1280px et padding 24px */}
</div>
```

### Espacements
```jsx
<div className="sgic-section-spacing">
  {/* Margin-bottom 32px */}
</div>
```

### Grille 2 colonnes (Fiche Criminelle)
```jsx
<div className="sgic-grid-2cols">
  {/* Grille 2 colonnes, responsive */}
</div>
```

### Images
```jsx
<img className="sgic-img-criminal-profile" src="..." />
<img className="sgic-img-criminal-thumb" src="..." />
<img className="sgic-img-evidence" src="..." />
```

## 📝 Pages Sensibles

### Page Fiche Criminelle
- Utiliser `sgic-grid-2cols` pour la grille 2 colonnes
- Images profil: `SGICImagePreview` type="profile"
- Miniatures: `SGICImagePreview` type="thumb"

### Page Enquête
- Sections avec `SGICSection`
- Hauteurs fixes pour sections critiques

### Page Audit Log
- Tableau avec classe `sgic-table`
- Lignes `sgic-table-row` (48px)

### Page Connexion
- Container `sgic-container-login` (420px max-width)

## 🔄 Migration

Pour migrer un composant existant:

1. Remplacer les boutons par `SGICButton`
2. Remplacer les inputs par `SGICInput`
3. Utiliser `SGICImagePreview` pour toutes les images criminelles
4. Appliquer les classes `sgic-*` pour le layout
5. Vérifier le responsive

## 📚 Référence Complète

Voir `src/styles/design-system.css` pour toutes les classes CSS disponibles.

