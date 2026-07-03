# Module Reports - Génération de Fiches Dactylographiques

## Description
Ce module permet de générer des fiches dactylographiques en format DOCX incluant les photos biométriques et les empreintes digitales des criminels.

## Fonctionnalités

### Génération de Fiche Dactylographique
- **Endpoint**: `GET /api/reports/fiche-dactylo/<criminel_id>/`
- **Authentification**: Requise (JWT Token)
- **Format de sortie**: Document Word (.docx)

### Contenu de la fiche
1. **En-tête** avec logo et titre
2. **Informations personnelles** :
   - Nom, Prénom
   - Date et lieu de naissance
   - Nationalité, CIN
   - Adresse
   - Niveau de danger
   
3. **Photos biométriques** :
   - Photo de face
   - Profil gauche
   - Profil droit
   
4. **Empreintes digitales** :
   - 10 empreintes (tous les doigts)
   - Organisées en deux rangées (main gauche et main droite)
   
5. **Antécédents judiciaires** (si disponibles)

6. **Footer** avec date de génération

## Utilisation

### Depuis le Frontend
```javascript
const handleDownload = async (criminelId) => {
  const response = await fetch(
    `http://localhost:8000/api/reports/fiche-dactylo/${criminelId}/`,
    {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`,
      },
    }
  );
  
  const blob = await response.blob();
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `Fiche_Dactylo_${criminelId}.docx`;
  link.click();
};
```

### Upload de Photos et Empreintes
Le frontend permet maintenant d'ajouter des photos et empreintes via :
- Bouton "Ajouter une photo" dans l'onglet Biométrie
- Bouton "Ajouter une empreinte" dans l'onglet Biométrie

Les images uploadées sont automatiquement incluses dans la fiche dactylographique générée.

## Dépendances
- `python-docx` : Génération de documents Word
- `Pillow` : Traitement d'images

## Installation
```bash
pip install python-docx Pillow
```

## Structure des fichiers
```
Reports/
├── __init__.py
├── apps.py
├── models.py
├── admin.py
├── views.py          # Vue pour générer la fiche
├── urls.py           # Configuration des routes
└── README.md         # Ce fichier
```

## Notes
- Les images sont automatiquement redimensionnées pour s'adapter au document
- Le document généré respecte le format officiel de la Gendarmerie Nationale
- Les images manquantes sont remplacées par "N/D" (Non Disponible)

