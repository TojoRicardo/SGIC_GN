#!/usr/bin/env node

/**
 * Script pour corriger les warnings CSS @apply de Tailwind
 * 
 * Ce script met à jour automatiquement les paramètres VSCode
 * pour désactiver la validation CSS qui ne comprend pas Tailwind.
 */

const fs = require('fs');
const path = require('path');

console.log('\n🔧 Correction des warnings CSS Tailwind...\n');

// Chemin vers le fichier de settings
const settingsPath = path.join(__dirname, '.vscode', 'settings.json');

// Configuration à ajouter
const tailwindSettings = {
  "css.validate": false,
  "less.validate": false,
  "scss.validate": false,
  "stylelint.enable": true,
  "stylelint.validate": ["css", "postcss"],
  "tailwindCSS.emmetCompletions": true,
  "tailwindCSS.includeLanguages": {
    "javascript": "javascript",
    "javascriptreact": "javascriptreact",
    "html": "html"
  }
};

try {
  // Créer le dossier .vscode s'il n'existe pas
  const vscodePath = path.join(__dirname, '.vscode');
  if (!fs.existsSync(vscodePath)) {
    fs.mkdirSync(vscodePath, { recursive: true });
    console.log('✅ Dossier .vscode créé');
  }

  // Lire ou créer le fichier settings.json
  let settings = {};
  if (fs.existsSync(settingsPath)) {
    const content = fs.readFileSync(settingsPath, 'utf8');
    // Supprimer les commentaires JSON
    const cleanContent = content.replace(/\/\/.*/g, '').replace(/\/\*[\s\S]*?\*\//g, '');
    try {
      settings = JSON.parse(cleanContent);
      console.log('✅ Fichier settings.json existant lu');
    } catch (e) {
      console.log('⚠️  Fichier settings.json invalide, création d\'un nouveau');
      settings = {};
    }
  }

  // Fusionner les paramètres
  settings = { ...settings, ...tailwindSettings };

  // Écrire le fichier
  fs.writeFileSync(
    settingsPath,
    JSON.stringify(settings, null, 2),
    'utf8'
  );

  console.log('✅ Fichier settings.json mis à jour\n');
  console.log('📝 Paramètres ajoutés :');
  console.log('   - css.validate: false');
  console.log('   - less.validate: false');
  console.log('   - scss.validate: false');
  console.log('   - stylelint.enable: true');
  console.log('   - tailwindCSS configuration\n');
  console.log('🎯 Prochaine étape :');
  console.log('   1. Rechargez VSCode (Ctrl+Shift+P > "Reload Window")');
  console.log('   2. Les warnings devraient avoir disparu !\n');

} catch (error) {
  console.error('❌ Erreur:', error.message);
  process.exit(1);
}

