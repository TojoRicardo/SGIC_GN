# 🛡️ Gendarmerie Nationale - Système de Gestion Criminelle

## 📋 Description

Application web moderne pour la gestion des dossiers criminels de la Gendarmerie Nationale. Interface intuitive et sécurisée pour la gestion des fiches criminelles, utilisateurs, biométrie et intelligence artificielle.

## 🚀 Technologies Utilisées

- **Frontend**: React 18.3.1 + Vite 6.0.1
- **Styling**: TailwindCSS 3.4.15
- **Routing**: React Router DOM 6.28.0
- **Icons**: Lucide React 0.468.0
- **HTTP Client**: Axios 1.7.7
- **Charts**: Recharts 2.13.3
- **Code Quality**: ESLint + Prettier

## 🏗️ Structure du Projet

```
frontend_gn/
├── src/
│   ├── components/          # Composants réutilisables
│   │   ├── authentification/
│   │   ├── biometrie/
│   │   ├── commun/
│   │   ├── fiches-criminelles/
│   │   ├── intelligence-artificielle/
│   │   ├── notifications/
│   │   ├── rapports/
│   │   ├── roles/
│   │   └── utilisateurs/
│   ├── pages/              # Pages de l'application
│   ├── services/           # Services API
│   ├── context/            # Contextes React
│   ├── hooks/              # Hooks personnalisés
│   ├── utils/              # Utilitaires
│   └── config/             # Configuration
├── public/                 # Fichiers statiques
└── docs/                   # Documentation
```

## 🛠️ Installation et Démarrage

### Prérequis
- Node.js >= 18.0.0
- npm >= 9.0.0

### Installation
```bash
# Cloner le projet
git clone [repository-url]
cd frontend_gn

# Installer les dépendances
npm install

# Démarrer le serveur de développement
npm run dev
```

### Scripts Disponibles

```bash
# Développement
npm run dev          # Serveur de développement avec hot reload
npm run start        # Alias pour npm run dev

# Production
npm run build        # Build de production
npm run preview      # Prévisualisation du build

# Qualité du code
npm run lint         # Vérification ESLint
npm run lint:fix     # Correction automatique ESLint
npm run format       # Formatage avec Prettier
npm run format:check # Vérification du formatage

# Maintenance
npm run clean        # Nettoyage des fichiers temporaires
npm run install:clean # Réinstallation propre des dépendances
```

## 🎯 Fonctionnalités

### 🔐 Authentification & Sécurité
- Connexion sécurisée avec authentification
- Gestion des rôles et permissions
- Protection des routes sensibles
- Session utilisateur persistante

### 📋 Gestion des Fiches Criminelles
- Création et modification de fiches
- Gestion des suspects et infractions
- Historique et timeline des actions
- Recherche et filtrage avancés

### 👥 Gestion des Utilisateurs
- Administration des comptes
- Attribution des rôles
- Gestion des permissions
- Audit des actions utilisateurs

### 🔍 Biométrie
- Gestion des empreintes digitales
- Upload et traitement des photos
- Reconnaissance faciale
- Correspondances et matches

### 🤖 Intelligence Artificielle
- Analyse prédictive
- Reconnaissance de patterns
- Correspondances automatiques
- Rapports d'analyse

### 📊 Rapports & Statistiques
- Génération de rapports personnalisés
- Graphiques et visualisations
- Export en PDF/Excel
- Tableaux de bord dynamiques

### 🔔 Notifications
- Système de notifications en temps réel
- Paramétrage personnalisé
- Historique des notifications
- Alertes système

## 🎨 Interface Utilisateur

- **Design moderne** avec dégradés bleus professionnels
- **Responsive** pour tous les écrans
- **Navigation intuitive** avec menu latéral
- **Animations fluides** et micro-interactions
- **Thème cohérent** avec l'identité Gendarmerie Nationale

## 🔧 Configuration

### Variables d'Environnement
Créer un fichier `.env.local` :
```env
VITE_API_URL=http://localhost:8000/api
VITE_APP_NAME=SGIC Gendarmerie Nationale
VITE_APP_VERSION=1.0.0
```

### TailwindCSS
Configuration personnalisée avec couleurs Gendarmerie Nationale dans `tailwind.config.js`.

## 📱 Compatibilité

- **Navigateurs supportés** : Chrome, Firefox, Safari, Edge (versions récentes)
- **Responsive** : Mobile, tablette, desktop
- **Accessibilité** : Standards WCAG 2.1

## 🚀 Déploiement

### Build de Production
```bash
npm run build
```

### Serveur de Production
```bash
npm run preview
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👥 Équipe

- **Développement** : Équipe Gendarmerie Nationale
- **Design** : Service Communication
- **Architecture** : Direction des Systèmes d'Information

## 📞 Support

Pour toute question ou problème :
- 📧 Email : support@gendarmerie.dz
- 📱 Téléphone : +213 XX XX XX XX XX
- 🌐 Web : www.gendarmerie.dz

---

**© 2025 Gendarmerie Nationale - Tous droits réservés**