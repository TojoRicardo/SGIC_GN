"""
URLs simplifiées pour debug - Si ceci fonctionne, le problème vient d'un des ViewSets
"""
from django.urls import path
from django.core.files.storage import default_storage
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime

# Stockage temporaire en mémoire pour les tests
PHOTOS_STORAGE = {}
PHOTO_ID_COUNTER = 1
EMPREINTES_STORAGE = {}
EMPREINTE_ID_COUNTER = 1

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def photos_simple(request):
    """Vue ultra-simple pour tester si l'URL fonctionne"""
    global PHOTO_ID_COUNTER
    
    if request.method == 'GET':
        # Filtrer par criminel si spécifié
        criminel_id = request.GET.get('criminel')
        if criminel_id:
            photos = [p for p in PHOTOS_STORAGE.values() if str(p['criminel']) == str(criminel_id)]
            return Response(photos)
        return Response(list(PHOTOS_STORAGE.values()))
        
    elif request.method == 'POST':
        # Sauvegarder vraiment l'image
        image_file = request.FILES.get('image')
        image_url = '/media/test.jpg'  # Par défaut
        
        if image_file:
            # Sauvegarder l'image dans le dossier media
            file_path = f'biometrie/photos/{image_file.name}'
            saved_path = default_storage.save(file_path, image_file)
            relative_url = default_storage.url(saved_path)
            
            # Construire l'URL complète avec le domaine du serveur
            # Ex: http://localhost:8000/media/biometrie/photos/image.jpg
            base_url = request.build_absolute_uri('/')[:-1]  # Enlever le dernier slash
            image_url = f"{base_url}{relative_url}"
        
        # Créer l'objet photo
        photo = {
            'id': PHOTO_ID_COUNTER,
            'criminel': int(request.data.get('criminel')),
            'criminel_nom': 'TEST',
            'criminel_prenom': 'Criminel',
            'criminel_numero_fiche': '000-TEST',
            'image': image_url,
            'type_photo': request.data.get('type_photo', 'face'),
            'qualite': int(request.data.get('qualite', 85)),
            'notes': request.data.get('notes', ''),
            'date_capture': datetime.now().isoformat(),
            'est_principale': request.data.get('est_principale') == 'true',
            'est_active': request.data.get('est_active') == 'true',
            'taille_fichier': image_file.size if image_file else 0,
            'taille_fichier_kb': round(image_file.size / 1024, 2) if image_file else 0,
            'file_extension': '.jpg',
            'capture_par': None,
            'capture_par_nom': 'Test User',
        }
        
        # Stocker la photo
        PHOTOS_STORAGE[PHOTO_ID_COUNTER] = photo
        PHOTO_ID_COUNTER += 1
        
        return Response(photo, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@permission_classes([AllowAny])
def test_biometrie(request):
    return Response({
        'message': 'API Biometrie connectée !',
        'photos_count': len(PHOTOS_STORAGE),
        'empreintes_count': len(EMPREINTES_STORAGE)
    })

@api_view(['DELETE'])
@permission_classes([AllowAny])
def supprimer_photo(request, pk):
    """Supprimer une photo"""
    if pk in PHOTOS_STORAGE:
        del PHOTOS_STORAGE[pk]
        return Response(status=status.HTTP_204_NO_CONTENT)
    return Response({'error': 'Photo non trouvée'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def empreintes_simple(request):
    """Vue pour gérer les empreintes digitales"""
    global EMPREINTE_ID_COUNTER
    
    if request.method == 'GET':
        # Filtrer par criminel si spécifié
        criminel_id = request.GET.get('criminel')
        if criminel_id:
            empreintes = [e for e in EMPREINTES_STORAGE.values() if str(e['criminel']) == str(criminel_id)]
            return Response(empreintes)
        return Response(list(EMPREINTES_STORAGE.values()))
        
    elif request.method == 'POST':
        # Le composant TeleverseurEmpreinte envoie un FormData avec plusieurs fichiers
        # Récupérer le suspectId (criminel)
        suspect_id = request.data.get('suspectId')
        
        if not suspect_id:
            return Response({'error': 'suspectId est requis'}, status=status.HTTP_400_BAD_REQUEST)
        
        empreintes_uploadees = []
        base_url = request.build_absolute_uri('/')[:-1]
        
        # Parcourir tous les fichiers dans la requête
        for key, file in request.FILES.items():
            if file:
                # Sauvegarder l'image dans le dossier media
                file_path = f'biometrie/empreintes/{file.name}'
                saved_path = default_storage.save(file_path, file)
                relative_url = default_storage.url(saved_path)
                image_url = f"{base_url}{relative_url}"
                
                # Créer l'objet empreinte
                empreinte = {
                    'id': EMPREINTE_ID_COUNTER,
                    'criminel': int(suspect_id),
                    'image': image_url,
                    'doigt': key,  # Le nom du champ indique quel doigt/paume
                    'type_empreinte': 'digitale',
                    'qualite': 85,
                    'date_enregistrement': datetime.now().isoformat(),
                    'est_active': True,
                    'taille_fichier': file.size,
                    'taille_fichier_kb': round(file.size / 1024, 2),
                }
                
                # Stocker l'empreinte
                EMPREINTES_STORAGE[EMPREINTE_ID_COUNTER] = empreinte
                EMPREINTE_ID_COUNTER += 1
                empreintes_uploadees.append(empreinte)
        
        return Response({
            'message': f'{len(empreintes_uploadees)} empreinte(s) uploadée(s) avec succès',
            'empreintes': empreintes_uploadees
        }, status=status.HTTP_201_CREATED)

@api_view(['DELETE'])
@permission_classes([AllowAny])
def supprimer_empreinte(request, pk):
    """Supprimer une empreinte"""
    if pk in EMPREINTES_STORAGE:
        del EMPREINTES_STORAGE[pk]
        return Response(status=status.HTTP_204_NO_CONTENT)
    return Response({'error': 'Empreinte non trouvée'}, status=status.HTTP_404_NOT_FOUND)

urlpatterns = [
    path('test/', test_biometrie),
    path('photos/', photos_simple),
    path('photos/<int:pk>/', supprimer_photo),
    path('empreintes/', empreintes_simple),
    path('empreintes/<int:pk>/', supprimer_empreinte),
]

