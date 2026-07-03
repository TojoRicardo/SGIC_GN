# 🔧 Correction de l'Erreur CSS - Unknown at rule @apply

## 📋 Problème

L'erreur `Unknown at rule @apply css(unknownAtRules)` apparaît dans VS Code car l'éditeur ne reconnaît pas nativement les directives Tailwind CSS comme `@apply`, `@tailwind`, `@layer`, etc.

## ✅ Solution Appliquée

J'ai créé les fichiers de configuration suivants pour résoudre ce problème :

### 1. `.vscode/settings.json`

Configuration VS Code pour :
- ✅ Désactiver la validation CSS native (`"css.validate": false`)
- ✅ Ignorer les règles at-rule inconnues (`"css.lint.unknownAtRules": "ignore"`)
- ✅ Configurer Tailwind CSS IntelliSense
- ✅ Associer les fichiers CSS avec Tailwind

### 2. `.vscode/css_custom_data.json`

Définitions personnalisées pour les directives Tailwind :
- `@tailwind` - Insérer les styles base, components, utilities
- `@apply` - Appliquer des classes utilitaires dans CSS personnalisé
- `@layer` - Définir la couche d'un style
- `@screen` - Créer des media queries
- `@variants` - Générer des variantes
- `@responsive` - Générer des variantes responsive

### 3. `.vscode/extensions.json`

Extensions recommandées :
- **Tailwind CSS IntelliSense** (`bradlc.vscode-tailwindcss`)
- **Prettier** (`esbenp.prettier-vscode`)
- **ESLint** (`dbaeumer.vscode-eslint`)
- **Stylelint** (`stylelint.vscode-stylelint`)

### 4. `.stylelintrc.json`

Configuration Stylelint pour ignorer les directives Tailwind.

---

## 🚀 Étapes pour Appliquer la Correction

### 1. Installer les Extensions Recommandées

Dans VS Code, appuyez sur `Ctrl+Shift+P` (ou `Cmd+Shift+P` sur Mac) et tapez :
```
Extensions: Show Recommended Extensions
```

Installez les extensions suivantes :
- **Tailwind CSS IntelliSense**
- **Prettier - Code formatter**
- **ESLint**

### 2. Recharger VS Code

Après installation, rechargez VS Code :
- Appuyez sur `Ctrl+Shift+P` (ou `Cmd+Shift+P`)
- Tapez : `Developer: Reload Window`
- Ou fermez et rouvrez VS Code

### 3. Vérifier la Configuration

Ouvrez le fichier `src/index.css` et vérifiez que :
- ✅ Les lignes avec `@apply` n'ont plus d'erreur
- ✅ L'autocomplétion Tailwind fonctionne
- ✅ Aucun soulignement rouge sur `@tailwind`, `@layer`, etc.

---

## 📝 Vérifications

### ✅ Fichiers Créés

- [x] `.vscode/settings.json`
- [x] `.vscode/css_custom_data.json`
- [x] `.vscode/extensions.json`
- [x] `.stylelintrc.json`

### ✅ Configuration PostCSS

Le fichier `postcss.config.js` est déjà correctement configuré :
```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

### ✅ Configuration Tailwind

Le fichier `tailwind.config.js` est déjà correctement configuré avec :
- Content paths corrects
- Thème personnalisé étendu

---

## 🔍 Si l'Erreur Persiste

### Solution 1 : Recharger VS Code
```
Ctrl+Shift+P → Developer: Reload Window
```

### Solution 2 : Vérifier les Extensions

Dans VS Code :
1. Aller dans Extensions (`Ctrl+Shift+X`)
2. Chercher "Tailwind CSS IntelliSense"
3. S'assurer qu'elle est installée et activée

### Solution 3 : Paramètres Utilisateur

Si les paramètres du workspace ne fonctionnent pas, ajoutez dans vos paramètres utilisateur :

1. `Ctrl+Shift+P` → `Preferences: Open User Settings (JSON)`
2. Ajouter :
```json
{
  "css.validate": false,
  "css.lint.unknownAtRules": "ignore"
}
```

### Solution 4 : Désactiver Temporairement

Dans le fichier CSS, ajoutez en haut (déjà fait dans `index.css`) :
```css
/* stylelint-disable at-rule-no-unknown */
```

---

## 🎯 Extensions Recommandées

### Obligatoires

1. **Tailwind CSS IntelliSense**
   - ID : `bradlc.vscode-tailwindcss`
   - Autocomplétion des classes Tailwind
   - Aperçu des couleurs
   - Linting

2. **Prettier - Code formatter**
   - ID : `esbenp.prettier-vscode`
   - Formatage automatique du code

### Optionnelles mais Recommandées

3. **ESLint**
   - ID : `dbaeumer.vscode-eslint`
   - Linting JavaScript/TypeScript

4. **Stylelint**
   - ID : `stylelint.vscode-stylelint`
   - Linting CSS

5. **PostCSS Language Support**
   - ID : `csstools.postcss`
   - Support syntaxe PostCSS

---

## 📚 Documentation

- [Tailwind CSS - Editor Setup](https://tailwindcss.com/docs/editor-setup)
- [VS Code - CSS Data](https://code.visualstudio.com/api/extension-guides/custom-data-extension)
- [PostCSS Documentation](https://postcss.org/)

---

## ✅ Résultat Attendu

Après application de cette correction :

✅ Plus d'erreur `Unknown at rule @apply`  
✅ Autocomplétion Tailwind dans les fichiers JSX/TSX  
✅ Autocomplétion dans les `@apply`  
✅ Aperçu des couleurs Tailwind  
✅ Linting et formatage corrects  

---

## 🆘 Support

Si le problème persiste après toutes ces étapes :

1. Vérifiez les logs de VS Code : `Help → Toggle Developer Tools → Console`
2. Désinstallez et réinstallez l'extension Tailwind CSS IntelliSense
3. Supprimez le dossier `.vscode` et recréez les fichiers
4. Vérifiez qu'il n'y a pas de conflit avec d'autres extensions CSS

---

**Correction appliquée avec succès !** ✅

