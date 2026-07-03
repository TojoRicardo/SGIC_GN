# Instructions pour ajouter l'image du badge

Pour utiliser une photo du badge de la Gendarmerie Nationale sur la page de login :

1. Placez votre image dans ce dossier (`frontend_gn/public/`)
2. Nommez-la `gendarmerie-embleme.png` ou `gendarmerie-embleme.jpg`
3. Formats acceptés : PNG ou JPG
4. Taille recommandée : environ 400x500 pixels (ou proportion similaire)

Le système essaiera de charger l'image dans cet ordre :
1. `/gendarmerie-embleme.png`
2. `/gendarmerie-embleme.jpg`
3. `/gendarmerie-embleme.svg` (fallback automatique)

Si aucune image n'est trouvée, le SVG sera utilisé automatiquement.

