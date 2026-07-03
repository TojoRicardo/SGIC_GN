# Design System - Normes UI/UX Internationales

## Tailles Standardisées

### Typographie
- **H1**: 28px (24-32px range) - Desktop: 32px, Mobile: 24px
- **H2**: 20px (18-22px range) - Desktop: 22px, Mobile: 18px
- **H3**: 18px
- **Body**: 16px (14-16px range) - Mobile: 14px
- **Label**: 14px (12-14px range)
- **Label Small**: 12px

### Composants
- **Boutons**: 44px de hauteur (40-48px range)
  - Small: 40px
  - Standard: 44px
  - Large: 48px
- **Inputs**: 44px de hauteur (40-48px range)
  - Small: 40px
  - Standard: 44px
  - Large: 48px
- **Icônes**: 20px (18-24px range)
  - Small: 18px
  - Standard: 20px
  - Large: 24px

### Espacements (Grille 8px)
- **Padding interne**: 16px (12-16px range)
- **Marges entre sections**: 24px (16-24px range)
- **Espacement entre éléments**: 12px (8-12px range)
  - Small: 8px
  - Standard: 12px
  - Large: 16px

## Classes Utilitaires

### Padding
- `.p-standard` - 16px
- `.p-sm` - 12px
- `.p-lg` - 24px
- `.px-standard` - 16px horizontal
- `.py-standard` - 16px vertical

### Espacements
- `.gap-element` - 12px
- `.gap-element-sm` - 8px
- `.gap-element-lg` - 16px
- `.m-section` - 24px bottom margin
- `.m-section-sm` - 16px bottom margin

### Tailles
- `.h-btn` / `.min-h-btn` - 44px
- `.h-btn-sm` / `.min-h-btn-sm` - 40px
- `.h-btn-lg` / `.min-h-btn-lg` - 48px

### Typographie
- `.text-h1` - 28px
- `.text-h2` - 20px
- `.text-h3` - 18px
- `.text-body` - 16px
- `.text-body-sm` - 14px
- `.text-label` - 14px
- `.text-label-sm` - 12px

### Icônes
- `.icon-standard` - 20px
- `.icon-sm` - 18px
- `.icon-lg` - 24px

## Responsive Breakpoints

- **Mobile**: ≤ 600px
- **Tablet**: 601px - 1024px
- **Desktop**: ≥ 1200px

## Accessibilité (WCAG)

- Zones cliquables: ≥ 44px
- Contraste texte/fond: 4.5:1 minimum
- Taille texte minimale: 14px
- Focus visible sur tous les éléments interactifs

## Utilisation

### Exemple Button
```jsx
import Button from './components/commun/Button'

<Button variant="primary" size="standard">
  Cliquer
</Button>
```

### Exemple Input
```jsx
import Input from './components/commun/Input'

<Input 
  label="Nom"
  size="standard"
  error={errors.nom}
/>
```

### Classes Tailwind personnalisées
```jsx
<div className="p-standard gap-element">
  <h1 className="text-h1">Titre</h1>
  <button className="h-btn min-h-btn">Action</button>
</div>
```

