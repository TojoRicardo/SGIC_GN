# Guide d'Accès à l'Interface IA Pattern Recognition

## 🎯 Accès à l'Interface

### Option 1: Via le Menu de Navigation
1. Connectez-vous à l'application
2. Dans le menu latéral, cliquez sur **"Intelligence Artificielle"**
3. Sélectionnez **"Pattern Recognition"** dans les sous-menus

### Option 2: Via l'URL Directe
Accédez directement à: **`/ia/pattern-recognition`**

## 📋 Fonctionnalités Disponibles

### 1. Reconnaissance de Patterns
- **Onglet "Reconnaissance de Patterns"**
- Upload d'images (JPG, PNG)
- Détection automatique de visages
- Affichage des bounding boxes et points faciaux (106 landmarks)
- Correspondances avec la base de données criminelle
- Scores de similarité en temps réel

**Comment utiliser:**
1. Cliquez sur "Sélectionner une image"
2. Choisissez une image contenant un ou plusieurs visages
3. Ajustez le seuil de similarité (0.5 - 1.0)
4. Définissez le nombre de résultats (Top K)
5. Cliquez sur "Analyser l'image"
6. Visualisez les résultats avec les bounding boxes et scores

### 2. Analyse Prédictive
- **Onglet "Analyse Prédictive"**
- Analyse complète de dossiers criminels
- Prédiction de récidive
- Évaluation de dangerosité
- Détection de zones à risque
- Identification d'associations criminelles
- Recommandations basées sur l'IA

**Comment utiliser:**
1. Sélectionnez l'onglet "Analyse Prédictive"
2. Si vous avez un ID de fiche, il sera automatiquement chargé
3. Sinon, entrez un ID de fiche criminelle
4. Sélectionnez le type d'analyse (complet, récidive, dangerosité, etc.)
5. Cliquez sur "Lancer l'analyse"
6. Visualisez les résultats et recommandations

## 🔐 Permissions Requises

- **Admin/Administrateur Système**: Accès complet
- **Enquêteur/Enquêteur Principal**: Peut utiliser toutes les fonctionnalités
- **Analyste**: Peut utiliser toutes les fonctionnalités

## 🎨 Interface Utilisateur

L'interface est divisée en deux onglets principaux:

### Onglet 1: Reconnaissance de Patterns
- Zone d'upload d'image
- Contrôles (seuil, top K)
- Visualisation avec canvas superposé (bounding boxes, landmarks)
- Liste des correspondances avec scores

### Onglet 2: Analyse Prédictive
- Formulaire de sélection de fiche
- Contrôles de type d'analyse
- Affichage des scores de risque
- Graphiques et métriques détaillées
- Recommandations

## 🚀 Démarrage Rapide

1. **Pour analyser une image:**
   ```
   Menu → Intelligence Artificielle → Pattern Recognition
   → Onglet "Reconnaissance de Patterns"
   → Upload image → Analyser
   ```

2. **Pour analyser un dossier:**
   ```
   Menu → Intelligence Artificielle → Pattern Recognition
   → Onglet "Analyse Prédictive"
   → Entrer ID fiche → Lancer l'analyse
   ```

## 📱 Responsive Design

L'interface est entièrement responsive et fonctionne sur:
- Desktop (1920px+)
- Tablette (768px - 1920px)
- Mobile (320px - 768px)

## ⚡ Performance

- Temps de traitement: ~1-3 secondes par image
- Support multi-visages: Jusqu'à 10 visages par image
- Cache automatique des résultats

## 🐛 Dépannage

**Problème: "Aucun visage détecté"**
- Vérifiez que l'image contient bien un visage
- Essayez avec une image de meilleure qualité
- Vérifiez que le visage est bien visible et net

**Problème: "Permission denied"**
- Vérifiez que votre compte a les permissions nécessaires
- Contactez un administrateur

**Problème: "Erreur lors de l'analyse"**
- Vérifiez votre connexion internet
- Vérifiez que le serveur backend est démarré
- Consultez les logs dans la console du navigateur

## 📞 Support

Pour toute question ou problème:
- Consultez la documentation complète: `backend_gn/intelligence_artificielle/README_PATTERN_RECOGNITION.md`
- Vérifiez les logs: `backend_gn/logs/django.log`

