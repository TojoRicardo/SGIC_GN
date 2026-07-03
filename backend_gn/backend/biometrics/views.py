"""
Views for biometrics app
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Empreinte, PhotoCriminelle, ReconnaissanceFaciale, CorrespondanceFaciale
from .serializers import (
    EmpreinteSerializer, PhotoCriminelleSerializer,
    ReconnaissanceFacialeSerializer, CorrespondanceFacialeSerializer
)
from .services import biometric_service


class EmpreinteViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des empreintes digitales
    """
    queryset = Empreinte.objects.all()
    serializer_class = EmpreinteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['criminel', 'type_doigt']
    ordering_fields = ['date_capture', 'qualite']
    
    def perform_create(self, serializer):
        serializer.save(capture_par=self.request.user)


class PhotoCriminelleViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des photos criminelles
    """
    queryset = PhotoCriminelle.objects.all()
    serializer_class = PhotoCriminelleSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['criminel', 'type_photo']
    ordering_fields = ['date_prise']
    
    def perform_create(self, serializer):
        serializer.save(prise_par=self.request.user)
    
    @action(detail=True, methods=['post'])
    def encoder(self, request, pk=None):
        """Encode manuellement une photo"""
        photo = self.get_object()
        
        encoding = biometric_service.encode_face_photo(photo)
        
        if encoding:
            landmarks = biometric_service.extract_face_landmarks(photo)
            photo.encodage_facial = encoding
            photo.points_faciaux = landmarks or {}
            photo.save()
            
            return Response({
                'status': 'success',
                'message': 'Photo encodée avec succès',
                'has_landmarks': bool(landmarks)
            })
        else:
            return Response({
                'status': 'error',
                'message': 'Aucun visage détecté dans la photo'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def analyser(self, request, pk=None):
        """Analyse les attributs faciaux (âge, genre, émotion)"""
        photo = self.get_object()
        
        analysis = biometric_service.analyze_face_attributes(photo)
        
        if analysis:
            return Response({
                'status': 'success',
                'analysis': analysis
            })
        else:
            return Response({
                'status': 'error',
                'message': 'Impossible d\'analyser la photo'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'])
    def encoder_batch(self, request):
        """Encode en masse les photos sans encodage"""
        stats = biometric_service.batch_encode_photos()
        
        return Response({
            'status': 'success',
            'statistics': stats
        })


class ReconnaissanceFacialeViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la reconnaissance faciale
    """
    queryset = ReconnaissanceFaciale.objects.all()
    serializer_class = ReconnaissanceFacialeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['enquete', 'recherche_par']
    ordering_fields = ['date_recherche']
    
    def perform_create(self, serializer):
        reconnaissance = serializer.save(recherche_par=self.request.user)
        
        # Lancer automatiquement la reconnaissance faciale
        confidence_threshold = self.request.data.get('confidence_threshold', 0.6)
        max_results = self.request.data.get('max_results', 10)
        
        biometric_service.perform_facial_recognition(
            reconnaissance, 
            confidence_threshold=float(confidence_threshold),
            max_results=int(max_results)
        )
        
    @action(detail=True, methods=['post'])
    def rechercher(self, request, pk=None):
        """Lance une recherche de reconnaissance faciale"""
        reconnaissance = self.get_object()
        
        # Paramètres de recherche
        confidence_threshold = request.data.get('confidence_threshold', 0.6)
        max_results = request.data.get('max_results', 10)
        
        # Appel au service de reconnaissance faciale IA
        correspondances = biometric_service.perform_facial_recognition(
            reconnaissance,
            confidence_threshold=float(confidence_threshold),
            max_results=int(max_results)
        )
        
        serializer = self.get_serializer(reconnaissance)
        return Response({
            'status': 'success',
            'reconnaissance': serializer.data,
            'correspondances_count': len(correspondances),
            'message': f'{len(correspondances)} correspondance(s) trouvée(s)'
        })


class CorrespondanceFacialeViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des correspondances faciales
    """
    queryset = CorrespondanceFaciale.objects.all()
    serializer_class = CorrespondanceFacialeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['reconnaissance', 'criminel', 'validee']
    ordering_fields = ['score_confiance', 'created_at']
    
    @action(detail=True, methods=['post'])
    def valider(self, request, pk=None):
        """Valide une correspondance faciale"""
        correspondance = self.get_object()
        correspondance.validee = True
        correspondance.validee_par = request.user
        correspondance.save()
        
        serializer = self.get_serializer(correspondance)
        return Response(serializer.data)

