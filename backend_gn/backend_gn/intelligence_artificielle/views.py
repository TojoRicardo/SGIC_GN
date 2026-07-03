from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import (
    IAReconnaissanceFaciale, IAAnalyseStatistique, IAMatchBiometrique, 
    IAPrediction, IAPattern, IACorrelation
)
from .serializers import (
    IAReconnaissanceFacialeSerializer, IAReconnaissanceFacialeCreateSerializer,
    IAAnalyseStatistiqueSerializer, IAAnalyseStatistiqueCreateSerializer,
    IAMatchBiometriqueSerializer, IAMatchBiometriqueCreateSerializer,
    IAPredictionSerializer, IAPredictionCreateSerializer,
    IAPatternSerializer, IAPatternCreateSerializer,
    IACorrelationSerializer, IACorrelationCreateSerializer
)


class IAReconnaissanceFacialeViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les analyses de reconnaissance faciale IA
    """
    queryset = IAReconnaissanceFaciale.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IAReconnaissanceFacialeCreateSerializer
        return IAReconnaissanceFacialeSerializer
    
    @action(detail=False, methods=['get'])
    def par_statut(self, request):
        """Filtrer les analyses par statut"""
        statut = request.query_params.get('statut', None)
        if statut:
            analyses = self.queryset.filter(statut=statut)
            serializer = self.get_serializer(analyses, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre statut requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Obtenir toutes les analyses pour un criminel"""
        criminel_id = request.query_params.get('criminel_id', None)
        if criminel_id:
            analyses = self.queryset.filter(criminel_identifie_id=criminel_id)
            serializer = self.get_serializer(analyses, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre criminel_id requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=True, methods=['patch'])
    def valider(self, request, pk=None):
        """Valider une analyse de reconnaissance faciale"""
        analyse = self.get_object()
        analyse.statut = 'correspondance_trouvee'
        analyse.save()
        serializer = self.get_serializer(analyse)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def rejeter(self, request, pk=None):
        """Rejeter une analyse de reconnaissance faciale"""
        analyse = self.get_object()
        analyse.statut = 'aucune_correspondance'
        analyse.save()
        serializer = self.get_serializer(analyse)
        return Response(serializer.data)


class IAAnalyseStatistiqueViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les analyses statistiques IA
    """
    queryset = IAAnalyseStatistique.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IAAnalyseStatistiqueCreateSerializer
        return IAAnalyseStatistiqueSerializer
    
    @action(detail=False, methods=['get'])
    def recherche(self, request):
        """Rechercher des analyses par titre ou description"""
        query = request.query_params.get('q', None)
        if query:
            analyses = self.queryset.filter(
                Q(titre__icontains=query) | Q(description__icontains=query)
            )
            serializer = self.get_serializer(analyses, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre q (recherche) requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def recentes(self, request):
        """Obtenir les analyses les plus récentes"""
        limite = int(request.query_params.get('limite', 10))
        analyses = self.queryset.order_by('-date_generation')[:limite]
        serializer = self.get_serializer(analyses, many=True)
        return Response(serializer.data)


class IAMatchBiometriqueViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les correspondances biométriques IA
    """
    queryset = IAMatchBiometrique.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IAMatchBiometriqueCreateSerializer
        return IAMatchBiometriqueSerializer
    
    @action(detail=False, methods=['get'])
    def par_type(self, request):
        """Filtrer les correspondances par type"""
        type_match = request.query_params.get('type', None)
        if type_match:
            matches = self.queryset.filter(type_match=type_match)
            serializer = self.get_serializer(matches, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre type requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def en_attente(self, request):
        """Obtenir toutes les correspondances en attente de validation"""
        matches = self.queryset.filter(statut_validation='en_attente')
        serializer = self.get_serializer(matches, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def valider(self, request, pk=None):
        """Valider une correspondance biométrique"""
        match = self.get_object()
        match.statut_validation = 'valide'
        match.valide_par = request.user
        match.save()
        serializer = self.get_serializer(match)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def rejeter(self, request, pk=None):
        """Rejeter une correspondance biométrique"""
        match = self.get_object()
        match.statut_validation = 'rejete'
        match.valide_par = request.user
        match.save()
        serializer = self.get_serializer(match)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Obtenir toutes les correspondances pour un criminel"""
        criminel_id = request.query_params.get('criminel_id', None)
        if criminel_id:
            matches = self.queryset.filter(
                Q(criminel_source_id=criminel_id) | 
                Q(criminel_correspondant_id=criminel_id)
            )
            serializer = self.get_serializer(matches, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre criminel_id requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )


class IAPredictionViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les prédictions IA
    """
    queryset = IAPrediction.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IAPredictionCreateSerializer
        return IAPredictionSerializer
    
    @action(detail=False, methods=['get'])
    def par_type(self, request):
        """Filtrer les prédictions par type"""
        type_pred = request.query_params.get('type', None)
        if type_pred:
            predictions = self.queryset.filter(type_prediction=type_pred)
            serializer = self.get_serializer(predictions, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre type requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def par_fiche(self, request):
        """Obtenir toutes les prédictions pour une fiche criminelle"""
        fiche_id = request.query_params.get('fiche_id', None)
        if fiche_id:
            predictions = self.queryset.filter(fiche_criminelle_id=fiche_id)
            serializer = self.get_serializer(predictions, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre fiche_id requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def risques_eleves(self, request):
        """Obtenir les prédictions avec un score de confiance élevé"""
        seuil = float(request.query_params.get('seuil', 70.00))
        predictions = self.queryset.filter(score_confiance__gte=seuil)
        serializer = self.get_serializer(predictions, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def par_uuid(self, request):
        """Rechercher une prédiction par UUID"""
        uuid_val = request.query_params.get('uuid', None)
        if uuid_val:
            try:
                prediction = self.queryset.get(uuid=uuid_val)
                serializer = self.get_serializer(prediction)
                return Response(serializer.data)
            except IAPrediction.DoesNotExist:
                return Response(
                    {'error': 'Prédiction introuvable'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        return Response(
            {'error': 'Paramètre uuid requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )


class IAPatternViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les schémas criminels détectés par l'IA
    """
    queryset = IAPattern.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IAPatternCreateSerializer
        return IAPatternSerializer
    
    @action(detail=False, methods=['get'])
    def par_type(self, request):
        """Filtrer les patterns par type"""
        type_pattern = request.query_params.get('type', None)
        if type_pattern:
            patterns = self.queryset.filter(type_pattern=type_pattern)
            serializer = self.get_serializer(patterns, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre type requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def risques_eleves(self, request):
        """Obtenir les patterns avec un niveau de risque élevé"""
        seuil = float(request.query_params.get('seuil', 70.00))
        patterns = self.queryset.filter(niveau_risque__gte=seuil)
        serializer = self.get_serializer(patterns, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def plus_frequents(self, request):
        """Obtenir les patterns les plus fréquents"""
        limite = int(request.query_params.get('limite', 10))
        patterns = self.queryset.order_by('-frequence')[:limite]
        serializer = self.get_serializer(patterns, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def par_uuid(self, request):
        """Rechercher un pattern par UUID"""
        uuid_val = request.query_params.get('uuid', None)
        if uuid_val:
            try:
                pattern = self.queryset.get(uuid=uuid_val)
                serializer = self.get_serializer(pattern)
                return Response(serializer.data)
            except IAPattern.DoesNotExist:
                return Response(
                    {'error': 'Pattern introuvable'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        return Response(
            {'error': 'Paramètre uuid requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )


class IACorrelationViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les corrélations détectées par l'IA
    """
    queryset = IACorrelation.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return IACorrelationCreateSerializer
        return IACorrelationSerializer
    
    @action(detail=False, methods=['get'])
    def par_type(self, request):
        """Filtrer les corrélations par type"""
        type_corr = request.query_params.get('type', None)
        if type_corr:
            correlations = self.queryset.filter(type_correlation=type_corr)
            serializer = self.get_serializer(correlations, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre type requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Obtenir toutes les corrélations impliquant un criminel"""
        criminel_id = request.query_params.get('criminel_id', None)
        if criminel_id:
            correlations = self.queryset.filter(criminels__id=criminel_id)
            serializer = self.get_serializer(correlations, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre criminel_id requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def par_pattern(self, request):
        """Obtenir toutes les corrélations associées à un pattern"""
        pattern_id = request.query_params.get('pattern_id', None)
        if pattern_id:
            correlations = self.queryset.filter(pattern_associe_id=pattern_id)
            serializer = self.get_serializer(correlations, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Paramètre pattern_id requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def degre_eleve(self, request):
        """Obtenir les corrélations avec un degré de corrélation élevé"""
        seuil = float(request.query_params.get('seuil', 75.00))
        correlations = self.queryset.filter(degre_correlation__gte=seuil)
        serializer = self.get_serializer(correlations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def par_uuid(self, request):
        """Rechercher une corrélation par UUID"""
        uuid_val = request.query_params.get('uuid', None)
        if uuid_val:
            try:
                correlation = self.queryset.get(uuid=uuid_val)
                serializer = self.get_serializer(correlation)
                return Response(serializer.data)
            except IACorrelation.DoesNotExist:
                return Response(
                    {'error': 'Corrélation introuvable'}, 
                    status=status.HTTP_404_NOT_FOUND
                )
        return Response(
            {'error': 'Paramètre uuid requis'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=False, methods=['get'])
    def statistiques(self, request):
        """Obtenir des statistiques sur les corrélations"""
        stats = {
            'total': self.queryset.count(),
            'par_type': {},
            'degre_moyen': 0
        }
        
        # Compter par type
        for choice in IACorrelation._meta.get_field('type_correlation').choices:
            type_val = choice[0]
            count = self.queryset.filter(type_correlation=type_val).count()
            stats['par_type'][type_val] = count
        
        # Calculer le degré moyen
        correlations = self.queryset.all()
        if correlations.exists():
            total_degre = sum(c.degre_correlation for c in correlations)
            stats['degre_moyen'] = float(total_degre) / correlations.count()
        
        return Response(stats)


# ==================== NOUVEAUX ENDPOINTS IA FONCTIONNELS ====================

from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from . import services


class ReconnaissanceViewSet(APIView):
    """
    Endpoint pour la reconnaissance faciale IA
    POST /api/ia/reconnaissance/ - Analyser une photo
    """
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """
        Analyse une photo pour identifier un criminel
        
        Paramètres:
            - image: Fichier image
            - criminel_id: (optionnel) ID du criminel pour comparaison ciblée
        """
        image_file = request.FILES.get('image')
        criminel_id = request.data.get('criminel_id')
        
        if not image_file:
            return Response(
                {'error': 'Aucune image fournie'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Analyser le visage
        resultat = services.analyser_visage(
            criminel_id=criminel_id,
            image_file=image_file
        )
        
        return Response(resultat)


class ReconnaissanceStreamingViewSet(APIView):
    """
    Endpoint pour la reconnaissance faciale en temps réel (streaming)
    POST /api/ia/reconnaissance-streaming/ - Analyser un frame de vidéo en temps réel
    
    CORRIGÉ COMPLÈTEMENT : Gestion robuste des erreurs 500
    """
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def post(self, request):
        """
        Analyse un frame vidéo pour identification en temps réel
        
        Utilise ArcFace pour la reconnaissance faciale en temps réel.
        
        Paramètres acceptés:
            - image: Fichier image (multipart/form-data)
        """
        from datetime import datetime
        
        try:
            # Vérifier que l'image est fournie
            if 'image' not in request.FILES:
                return Response({
                    'status': 'error',
                    'message': 'Aucune image fournie',
                    'timestamp': datetime.now().isoformat()
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Utiliser le service ArcFace pour la reconnaissance
            from Biometrie.services import ReconnaissanceFacialeService
            
            service = ReconnaissanceFacialeService()
            image = request.FILES['image']
            
            resultats = service.rechercher_dans_bd(
                image_source=image,
                limite_resultats=5,
                utilisateur=request.user
            )
            
            if resultats.get('succes'):
                return Response({
                    'status': 'success',
                    'timestamp': datetime.now().isoformat(),
                    'faces_detected': 1 if resultats.get('meilleure_correspondance') else 0,
                    'correspondances': resultats.get('tous_resultats', []),
                    'nombre_comparaisons': resultats.get('nombre_comparaisons', 0),
                    'temps_execution': resultats.get('temps_execution', 0)
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'status': 'error',
                    'message': resultats.get('erreur', 'Erreur lors de l\'analyse'),
                    'timestamp': datetime.now().isoformat()
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': str(e),
                'timestamp': datetime.now().isoformat()
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# === FIN DE ReconnaissanceStreamingViewSet ===

# === Vieux code supprimé (voir historique git si nécessaire) ===


class PredictionViewSet(APIView):
    """
    Endpoint pour l'analyse prédictive IA
    POST /api/ia/prediction/ - Prédire les risques
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        Prédit les risques pour un criminel
        
        Paramètres:
            - criminel_id: ID du criminel (requis)
            - type: Type de prédiction ('recidive', 'zone_risque', 'dangerosite', 'association')
        """
        criminel_id = request.data.get('criminel_id')
        type_prediction = request.data.get('type', 'recidive')
        
        if not criminel_id:
            return Response(
                {'error': 'ID du criminel requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Effectuer la prédiction
        resultat = services.predire_risque(
            criminel_id=criminel_id,
            type_prediction=type_prediction
        )
        
        return Response(resultat)
    
    def get(self, request):
        """
        Récupère les prédictions existantes
        
        Paramètres de query:
            - criminel_id: Filtrer par criminel
            - type: Filtrer par type de prédiction
        """
        criminel_id = request.query_params.get('criminel_id')
        type_prediction = request.query_params.get('type')
        
        queryset = IAPrediction.objects.all()
        
        if criminel_id:
            queryset = queryset.filter(fiche_criminelle_id=criminel_id)
        if type_prediction:
            queryset = queryset.filter(type_prediction=type_prediction)
        
        predictions = []
        for pred in queryset.order_by('-date_generation')[:20]:
            predictions.append({
                'id': pred.id,
                'uuid': str(pred.uuid),
                'criminel_id': pred.fiche_criminelle.id,
                'numero_fiche': pred.fiche_criminelle.numero_fiche,
                'type_prediction': pred.type_prediction,
                'score_confiance': float(pred.score_confiance),
                'date_generation': pred.date_generation.isoformat(),
                'resultat': pred.resultat_prediction
            })
        
        return Response({
            'success': True,
            'predictions': predictions,
            'count': len(predictions)
        })


class PatternsViewSet(APIView):
    """
    Endpoint pour les patterns et corrélations IA
    GET /api/ia/patterns/ - Analyser les patterns
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """
        Analyse les patterns et corrélations
        
        Paramètres de query:
            - type: Type d'analyse ('global', 'temporel', 'geographique', 'statistiques')
            - periode: Période en jours (défaut: 365)
            - criminel_id: (optionnel) Analyse ciblée
        """
        type_analyse = request.query_params.get('type', 'global')
        periode_jours = int(request.query_params.get('periode', 365))
        criminel_id = request.query_params.get('criminel_id')
        
        # Effectuer l'analyse
        resultat = services.detecter_correlation(
            type_analyse=type_analyse,
            periode_jours=periode_jours,
            criminel_id=criminel_id
        )
        
        return Response(resultat)
    
    def post(self, request):
        """
        Lance une nouvelle analyse de patterns personnalisée
        
        Body:
            - type: Type d'analyse
            - parametres: Paramètres spécifiques
        """
        type_analyse = request.data.get('type', 'global')
        periode = request.data.get('periode', 365)
        criminel_id = request.data.get('criminel_id')
        
        resultat = services.detecter_correlation(
            type_analyse=type_analyse,
            periode_jours=periode,
            criminel_id=criminel_id
        )
        
        return Response(resultat)


class StatistiquesIAViewSet(APIView):
    """
    Endpoint pour les statistiques globales IA
    GET /api/ia/statistiques/ - Obtenir les statistiques
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Retourne les statistiques globales du module IA"""
        stats = services.obtenir_statistiques_ia()
        return Response(stats)


# ==================== RECONNAISSANCE FACIALE ARCFACE ====================

from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from Criminel.models import CriminalFicheCriminelle
from .utils.face_recognition_arcface import get_arcface_instance
import numpy as np
import os
import json


class FaceRecognitionView(APIView):
    """
    API pour la reconnaissance faciale avec ArcFace
    POST: Envoyer une image pour identifier un criminel
    """
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """
        Reconnaît un visage à partir d'une image uploadée
        
        Body (form-data):
            - image: fichier image (JPG, PNG)
            - threshold: seuil de similarité optionnel (défaut: 0.6)
        
        Returns:
            JSON avec le résultat de la reconnaissance
        """
        try:
            # Vérifier la présence de l'image
            if 'image' not in request.FILES:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucune image fournie',
                        'error': 'Le champ "image" est requis'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Récupérer l'image et le seuil
            image_file = request.FILES['image']
            threshold = float(request.data.get('threshold', 0.6))
            
            # Valider le seuil
            if threshold < 0 or threshold > 1:
                return Response(
                    {
                        'success': False,
                        'message': 'Seuil invalide',
                        'error': 'Le seuil doit être entre 0 et 1'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Extraire l'embedding de l'image uploadée
            arcface = get_arcface_instance()
            query_embedding = arcface.extract_embedding_from_bytes(image_file.read())
            
            if query_embedding is None:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucun visage détecté',
                        'error': 'Impossible de détecter un visage dans l\'image fournie'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Récupérer tous les criminels avec embeddings
            criminels = CriminalFicheCriminelle.objects.exclude(
                embedding_facial__isnull=True
            ).exclude(
                embedding_facial={}
            ).values('id', 'numero_fiche', 'nom', 'prenom', 'embedding_facial', 'photo')
            
            if not criminels:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucun correspondant trouvé',
                        'info': 'La base de données ne contient aucun embedding facial',
                        'resultat': None
                    },
                    status=status.HTTP_200_OK
                )
            
            # Préparer la base de données d'embeddings
            database_embeddings = []
            for criminel in criminels:
                embedding_data = criminel['embedding_facial']
                if embedding_data and 'embedding' in embedding_data:
                    database_embeddings.append({
                        'id': criminel['id'],
                        'numero_fiche': criminel['numero_fiche'],
                        'nom': criminel['nom'],
                        'prenom': criminel['prenom'],
                        'photo': str(criminel['photo']) if criminel['photo'] else None,
                        'embedding': embedding_data['embedding']
                    })
            
            if not database_embeddings:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucun correspondant trouvé',
                        'info': 'Aucun embedding valide dans la base de données',
                        'resultat': None
                    },
                    status=status.HTTP_200_OK
                )
            
            # Rechercher la meilleure correspondance
            best_match, score = arcface.find_best_match(
                query_embedding, 
                database_embeddings, 
                threshold
            )
            
            if best_match is None:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucun correspondant trouvé',
                        'meilleur_score': float(score),
                        'seuil': threshold,
                        'info': f'Le meilleur score ({score:.4f}) est inférieur au seuil ({threshold})',
                        'resultat': None
                    },
                    status=status.HTTP_200_OK
                )
            
            # Correspondance trouvée
            return Response(
                {
                    'success': True,
                    'message': 'Criminel reconnu',
                    'resultat': {
                        'id': best_match['id'],
                        'numero_fiche': best_match['numero_fiche'],
                        'nom': best_match['nom'],
                        'prenom': best_match['prenom'],
                        'nom_complet': f"{best_match['nom']} {best_match['prenom']}",
                        'photo': best_match['photo'],
                        'similarite': float(score),
                        'confiance': 'Haute' if score > 0.8 else 'Moyenne' if score > 0.7 else 'Faible'
                    },
                    'seuil': threshold,
                    'nb_criminels_compares': len(database_embeddings)
                },
                status=status.HTTP_200_OK
            )
            
        except Exception as e:
            return Response(
                {
                    'success': False,
                    'message': 'Erreur lors de la reconnaissance faciale',
                    'error': str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class GenerateEmbeddingView(APIView):
    """
    API pour générer et enregistrer l'embedding facial d'un criminel
    POST: Générer l'embedding à partir de la photo du criminel
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request, criminel_id):
        """
        Génère l'embedding facial pour un criminel spécifique
        
        Args:
            criminel_id: ID du criminel
            
        Returns:
            JSON avec le résultat de la génération
        """
        try:
            # Récupérer le criminel
            try:
                criminel = CriminalFicheCriminelle.objects.get(id=criminel_id)  # type: ignore
            except CriminalFicheCriminelle.DoesNotExist:
                return Response(
                    {
                        'success': False,
                        'message': 'Criminel introuvable',
                        'error': f'Aucun criminel avec l\'ID {criminel_id}'
                    },
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Vérifier la présence de la photo
            if not criminel.photo:
                return Response(
                    {
                        'success': False,
                        'message': 'Aucune photo disponible',
                        'error': 'Le criminel n\'a pas de photo enregistrée'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Extraire l'embedding
            arcface = get_arcface_instance()
            embedding = arcface.extract_embedding(criminel.photo.path)
            
            if embedding is None:
                return Response(
                    {
                        'success': False,
                        'message': 'Échec de l\'extraction',
                        'error': 'Aucun visage détecté dans la photo ou erreur de traitement'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Enregistrer l'embedding dans la base de données
            criminel.embedding_facial = {
                'embedding': embedding.tolist(),
                'model': 'arcface-buffalo_l',
                'dimensions': len(embedding),
                'generated_by': request.user.username,
                'generated_at': str(np.datetime64('now'))
            }
            criminel.save()
            
            return Response(
                {
                    'success': True,
                    'message': 'Embedding généré avec succès',
                    'criminel': {
                        'id': criminel.id,
                        'numero_fiche': criminel.numero_fiche,
                        'nom': criminel.nom,
                        'prenom': criminel.prenom,
                        'nom_complet': criminel.nom_complet
                    },
                    'embedding': {
                        'dimensions': len(embedding),
                        'model': 'arcface-buffalo_l',
                        'generated_at': criminel.embedding_facial['generated_at']
                    }
                },
                status=status.HTTP_200_OK
            )
            
        except Exception as e:
            return Response(
                {
                    'success': False,
                    'message': 'Erreur lors de la génération de l\'embedding',
                    'error': str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )