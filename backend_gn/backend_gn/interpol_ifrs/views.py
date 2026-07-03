"""
Views API pour INTERPOL IFRS
Endpoints RESTful conformes aux standards
"""

import logging
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from django.utils import timezone
from django.db import transaction

from .models import Person, BiometricImage, FaceEncoding, AuditLog, SearchResult
from .serializers import (
    PersonListSerializer, PersonDetailSerializer, PersonCreateSerializer,
    BiometricImageSerializer, FaceEncodingSerializer,
    AuditLogSerializer, SearchResultSerializer,
    SearchProbeSerializer, ReviewMatchSerializer,
)
from .permissions import (
    IFRSReadOnlyOrAnalyst, IsIFRSAnalyst, CanSearchPerson, CanReviewMatch
)
from .services import FaceProcessorService, SearchEngineService

logger = logging.getLogger(__name__)


class PersonViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les Person (profils biométriques)
    
    Endpoints:
    - GET /api/interpol/persons/ - Liste
    - POST /api/interpol/persons/ - Créer (avec images optionnelles)
    - GET /api/interpol/persons/{uuid}/ - Détails
    - PUT/PATCH /api/interpol/persons/{uuid}/ - Mise à jour
    - DELETE /api/interpol/persons/{uuid}/ - Suppression
    """
    queryset = Person.objects.all()
    permission_classes = [IFRSReadOnlyOrAnalyst]
    lookup_field = 'uuid'
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PersonListSerializer
        elif self.action == 'create':
            return PersonCreateSerializer
        return PersonDetailSerializer
    
    def get_queryset(self):
        """Filtrage optionnel"""
        queryset = Person.objects.all()
        
        # Filtres query params
        is_active = self.request.query_params.get('is_active')
        is_flagged = self.request.query_params.get('is_flagged')
        matricule = self.request.query_params.get('matricule')
        
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        if is_flagged is not None:
            queryset = queryset.filter(is_flagged=is_flagged.lower() == 'true')
        
        if matricule:
            queryset = queryset.filter(matricule__icontains=matricule)
        
        return queryset.order_by('-created_at')
    
    @transaction.atomic
    def perform_create(self, serializer):
        """Créer Person et traiter les images"""
        # Extraire les images du validated_data
        image_frontal = serializer.validated_data.pop('image_frontal', None)
        image_left = serializer.validated_data.pop('image_left_profile', None)
        image_right = serializer.validated_data.pop('image_right_profile', None)
        
        # Créer la Person
        person = serializer.save(created_by=self.request.user)
        
        # Traiter les images si fournies
        processor = FaceProcessorService()
        images_to_process = [
            (image_frontal, 'FRONTAL'),
            (image_left, 'LEFT_PROFILE'),
            (image_right, 'RIGHT_PROFILE'),
        ]
        
        results = []
        for image_file, view_type in images_to_process:
            if image_file:
                bio_img, face_enc, result = processor.process_and_store(
                    person=person,
                    image_file=image_file,
                    view_type=view_type,
                    uploaded_by=self.request.user
                )
                results.append({
                    'view_type': view_type,
                    'success': result['success'],
                    'biometric_image_id': result.get('biometric_image_id'),
                    'quality_score': result.get('quality_score', 0),
                })
        
        # Log audit
        AuditLog.objects.create(
            action='CREATE_PERSON',
            user=self.request.user,
            user_role=getattr(self.request.user, 'role', ''),
            target_type='Person',
            target_id=str(person.uuid),
            target_matricule=person.matricule,
            ip_address=self.get_client_ip(),
            result_status='SUCCESS',
            details={
                'images_processed': results,
                'matricule': person.matricule,
                'full_name': person.full_name,
            }
        )
        
        return person
    
    def get_client_ip(self):
        """Récupérer l'IP du client"""
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self.request.META.get('REMOTE_ADDR')
        return ip
    
    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def add_image(self, request, uuid=None):
        """
        Ajouter une image biométrique à une Person existante
        POST /api/interpol/persons/{uuid}/add_image/
        """
        person = self.get_object()
        
        image_file = request.FILES.get('image')
        view_type = request.data.get('view_type', 'FRONTAL')
        
        if not image_file:
            return Response(
                {'error': 'Aucune image fournie'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Vérifier que le view_type est valide
        valid_views = [choice[0] for choice in BiometricImage.VIEW_CHOICES]
        if view_type not in valid_views:
            return Response(
                {'error': f'view_type invalide. Choix: {valid_views}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Traiter l'image
        processor = FaceProcessorService()
        bio_img, face_enc, result = processor.process_and_store(
            person=person,
            image_file=image_file,
            view_type=view_type,
            uploaded_by=request.user
        )
        
        if result['success']:
            return Response({
                'success': True,
                'biometric_image_id': result['biometric_image_id'],
                'face_encoding_id': result.get('face_encoding_id'),
                'quality_score': result['quality_score'],
                'iso_compliant': result['iso_compliant'],
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'success': False,
                'error': result['error'],
            }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def flagged(self, request):
        """
        Récupérer uniquement les personnes signalées
        GET /api/interpol/persons/flagged/
        """
        flagged_persons = self.queryset.filter(is_flagged=True, is_active=True)
        serializer = PersonListSerializer(flagged_persons, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def to_purge(self, request):
        """
        Récupérer les personnes dont les données devraient être purgées
        GET /api/interpol/persons/to_purge/
        """
        persons_to_purge = []
        for person in self.queryset.all():
            if person.should_be_purged():
                persons_to_purge.append(person)
        
        serializer = PersonListSerializer(persons_to_purge, many=True)
        return Response({
            'count': len(persons_to_purge),
            'persons': serializer.data
        })


class BiometricImageViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour consulter les images biométriques"""
    queryset = BiometricImage.objects.all()
    serializer_class = BiometricImageSerializer
    permission_classes = [IFRSReadOnlyOrAnalyst]
    
    def get_queryset(self):
        queryset = BiometricImage.objects.all()
        
        # Filtre par person
        person_uuid = self.request.query_params.get('person_uuid')
        if person_uuid:
            queryset = queryset.filter(person__uuid=person_uuid)
        
        # Filtre par view_type
        view_type = self.request.query_params.get('view_type')
        if view_type:
            queryset = queryset.filter(view_type=view_type)
        
        return queryset.order_by('-uploaded_at')


class FaceEncodingViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour consulter les encodages faciaux"""
    queryset = FaceEncoding.objects.all()
    serializer_class = FaceEncodingSerializer
    permission_classes = [IFRSReadOnlyOrAnalyst]
    
    def get_queryset(self):
        queryset = FaceEncoding.objects.all()
        
        # Filtre par person
        person_uuid = self.request.query_params.get('person_uuid')
        if person_uuid:
            queryset = queryset.filter(person__uuid=person_uuid)
        
        return queryset.order_by('-created_at')


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet en lecture seule pour les logs d'audit
    Traçabilité complète
    """
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    permission_classes = [IsIFRSAnalyst]
    
    def get_queryset(self):
        queryset = AuditLog.objects.all()
        
        # Filtres
        action = self.request.query_params.get('action')
        user_id = self.request.query_params.get('user_id')
        target_matricule = self.request.query_params.get('target_matricule')
        
        if action:
            queryset = queryset.filter(action=action)
        
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        
        if target_matricule:
            queryset = queryset.filter(target_matricule=target_matricule)
        
        return queryset.order_by('-timestamp')


class SearchAPIView(APIView):
    """
    API de recherche biométrique (probe)
    POST /api/interpol/search/
    """
    permission_classes = [CanSearchPerson]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Effectuer une recherche probe"""
        serializer = SearchProbeSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Extraire les données
            image_file = serializer.validated_data['image']
            max_results = serializer.validated_data['max_results']
            threshold = serializer.validated_data['threshold']
            only_flagged = serializer.validated_data['only_flagged']
            case_reference = serializer.validated_data.get('case_reference', '')
            legal_basis = serializer.validated_data['legal_basis']
            
            # Traiter l'image probe
            processor = FaceProcessorService()
            probe_hash = processor.compute_sha256(image_file)
            
            # Sauvegarder temporairement pour extraction
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp:
                for chunk in image_file.chunks():
                    tmp.write(chunk)
                temp_path = tmp.name
            
            # Extraire l'encodage
            face_result = processor.detect_and_extract_faces(temp_path)
            
            # Nettoyer le fichier temporaire
            import os
            os.unlink(temp_path)
            
            if not face_result['success']:
                return Response({
                    'success': False,
                    'error': face_result['error'],
                }, status=status.HTTP_400_BAD_REQUEST)
            
            probe_encoding = face_result['face_encodings'][0]
            
            # Effectuer la recherche
            search_engine = SearchEngineService()
            candidates = search_engine.search(
                probe_encoding=probe_encoding,
                max_results=max_results,
                threshold=threshold,
                only_flagged=only_flagged,
            )
            
            # Sauvegarder les résultats pour review
            search_results = search_engine.save_search_results(
                probe_hash=probe_hash,
                candidates=candidates,
                performed_by=request.user,
                case_reference=case_reference,
                legal_basis=legal_basis,
            )
            
            # Log audit
            AuditLog.objects.create(
                action='SEARCH_PROBE',
                user=request.user,
                user_role=getattr(request.user, 'role', ''),
                target_type='SearchProbe',
                target_id=probe_hash,
                ip_address=self.get_client_ip(request),
                result_status='SUCCESS',
                search_probe_hash=probe_hash,
                search_result_count=len(candidates),
                search_top_match_score=candidates[0]['similarity_score'] if candidates else 0.0,
                legal_basis_cited=legal_basis,
                case_reference=case_reference,
                details={
                    'max_results': max_results,
                    'threshold': threshold,
                    'only_flagged': only_flagged,
                    'faces_detected': face_result['faces_detected'],
                }
            )
            
            # Retourner les résultats
            serializer = SearchResultSerializer(search_results, many=True)
            return Response({
                'success': True,
                'probe_hash': probe_hash,
                'candidates_count': len(candidates),
                'results': serializer.data,
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            logger.error(f"Erreur lors de la recherche: {str(e)}", exc_info=True)
            
            # Log audit d'erreur
            AuditLog.objects.create(
                action='SEARCH_PROBE',
                user=request.user,
                target_type='SearchProbe',
                target_id='error',
                result_status='FAILURE',
                error_message=str(e),
            )
            
            return Response({
                'success': False,
                'error': str(e),
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class SearchResultsViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour consulter les résultats de recherche
    """
    queryset = SearchResult.objects.all()
    serializer_class = SearchResultSerializer
    permission_classes = [IsIFRSAnalyst]
    lookup_field = 'uuid'
    
    def get_queryset(self):
        queryset = SearchResult.objects.all()
        
        # Filtres
        probe_hash = self.request.query_params.get('probe_hash')
        reviewed = self.request.query_params.get('reviewed')
        review_decision = self.request.query_params.get('review_decision')
        
        if probe_hash:
            queryset = queryset.filter(probe_hash=probe_hash)
        
        if reviewed is not None:
            queryset = queryset.filter(reviewed=reviewed.lower() == 'true')
        
        if review_decision:
            queryset = queryset.filter(review_decision=review_decision)
        
        return queryset.order_by('-probe_uploaded_at', 'rank')
    
    @action(detail=False, methods=['get'])
    def pending_review(self, request):
        """Résultats en attente de validation humaine"""
        pending = self.queryset.filter(reviewed=False)
        serializer = self.get_serializer(pending, many=True)
        return Response({
            'count': pending.count(),
            'results': serializer.data
        })
    
    @action(detail=True, methods=['post'], permission_classes=[CanReviewMatch])
    def review(self, request, uuid=None):
        """
        Valider ou rejeter un match (Human-in-the-loop)
        POST /api/interpol/search-results/{uuid}/review/
        """
        search_result = self.get_object()
        
        serializer = ReviewMatchSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Mettre à jour le résultat
        search_result.reviewed = True
        search_result.reviewed_at = timezone.now()
        search_result.reviewed_by = request.user
        search_result.review_decision = serializer.validated_data['review_decision']
        search_result.review_notes = serializer.validated_data.get('review_notes', '')
        search_result.save()
        
        # Log audit
        AuditLog.objects.create(
            action='MATCH_CONFIRM' if search_result.review_decision == 'CONFIRMED' else 'MATCH_REJECT',
            user=request.user,
            user_role=getattr(request.user, 'role', ''),
            target_type='SearchResult',
            target_id=str(search_result.uuid),
            target_matricule=search_result.candidate_person.matricule,
            result_status='SUCCESS',
            details={
                'probe_hash': search_result.probe_hash,
                'candidate_matricule': search_result.candidate_person.matricule,
                'similarity_score': search_result.similarity_score,
                'review_decision': search_result.review_decision,
                'review_notes': search_result.review_notes,
            }
        )
        
        response_serializer = SearchResultSerializer(search_result)
        return Response(response_serializer.data, status=status.HTTP_200_OK)
