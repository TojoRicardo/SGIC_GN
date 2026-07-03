from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q, Count, Avg
from .models import BiometriePhoto, BiometrieEmpreinte, BiometrieScanResultat, BiometrieHistorique
from .serializers import (
    BiometriePhotoSerializer, 
    BiometrieEmpreinteSerializer,
    BiometriePhotoCreateSerializer,
    BiometrieEmpreinteCreateSerializer,
    BiometrieScanResultatSerializer,
    BiometrieScanResultatCreateSerializer,
    BiometrieStatistiquesSerializer,
    BiometrieHistoriqueSerializer,
    ReconnaissanceFacialeUploadSerializer,
    ReconnaissanceFacialeResultatSerializer,
    ComparaisonCriminelSerializer,
    MiseAJourEncodagesSerializer,
    SuppressionSecuriseSerializer
)
from .services import ReconnaissanceFacialeService, BiometrieAuditService
import json


class BiometriePhotoViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les photos biométriques
    """
    queryset = BiometriePhoto.objects.all()
    permission_classes = [AllowAny]  # Temporairement pour debug
    
    def get_serializer_class(self):
        if self.action == 'create':
            return BiometriePhotoCreateSerializer
        return BiometriePhotoSerializer
    
    def get_queryset(self):
        queryset = BiometriePhoto.objects.select_related(
            'criminel', 'capture_par'
        )
        
        # Filtrer par criminel
        criminel_id = self.request.query_params.get('criminel', None)
        if criminel_id:
            queryset = queryset.filter(criminel_id=criminel_id)
        
        # Filtrer par type de photo
        type_photo = self.request.query_params.get('type', None)
        if type_photo:
            queryset = queryset.filter(type_photo=type_photo)
        
        return queryset
    
    def perform_create(self, serializer):
        # Sauvegarder avec l'utilisateur si authentifié, sinon None
        if self.request.user.is_authenticated:
            photo = serializer.save(capture_par=self.request.user)
        else:
            photo = serializer.save(capture_par=None)
        
        # Générer automatiquement l'encodage facial
        service_reconnaissance = ReconnaissanceFacialeService()
        encodage = service_reconnaissance.generer_encodage_facial(photo.image.path)
        
        if encodage:
            photo.encodage_facial = json.dumps(encodage)
            photo.save()
        
        # Enregistrer dans l'historique
        BiometrieAuditService.enregistrer_action(
            type_objet='photo',
            objet_id=photo.id,
            action='creation',
            criminel=photo.criminel,
            utilisateur=self.request.user if self.request.user.is_authenticated else None,
            description=f'Ajout d\'une photo biométrique de type {photo.type_photo}',
            donnees_apres={
                'type_photo': photo.type_photo,
                'qualite': photo.qualite,
                'encodage_genere': bool(encodage)
            },
            request=self.request
        )
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Récupérer toutes les photos d'un criminel"""
        criminel_id = request.query_params.get('criminel_id')
        if not criminel_id:
            return Response(
                {'error': 'criminel_id requis'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        photos = self.get_queryset().filter(criminel_id=criminel_id)
        serializer = self.get_serializer(photos, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['delete'])
    def supprimer(self, request, pk=None):
        """Supprimer une photo biométrique (DÉPRÉCIÉ - Utiliser supprimer_securise)"""
        photo = self.get_object()
        
        # Sauvegarder les infos pour l'historique
        criminel = photo.criminel
        donnees_avant = {
            'type_photo': photo.type_photo,
            'qualite': photo.qualite,
            'est_principale': photo.est_principale,
            'encodage_existe': bool(photo.encodage_facial)
        }
        
        # Enregistrer dans l'historique avant suppression
        BiometrieAuditService.enregistrer_action(
            type_objet='photo',
            objet_id=photo.id,
            action='suppression',
            criminel=criminel,
            utilisateur=self.request.user if self.request.user.is_authenticated else None,
            description='Suppression simple (sans confirmation)',
            donnees_avant=donnees_avant,
            request=self.request
        )
        
        photo.delete()
        return Response({'status': 'Photo supprimée avec succès'}, status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=True, methods=['post'])
    def supprimer_securise(self, request, pk=None):
        """Suppression sécurisée avec confirmation et raison obligatoire"""
        photo = self.get_object()
        
        # Valider les données de suppression
        serializer = SuppressionSecuriseSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        raison = serializer.validated_data['raison']
        
        # Sauvegarder les infos pour l'historique
        criminel = photo.criminel
        donnees_avant = {
            'type_photo': photo.type_photo,
            'qualite': photo.qualite,
            'est_principale': photo.est_principale,
            'encodage_existe': bool(photo.encodage_facial),
            'date_capture': photo.date_capture.isoformat(),
            'image_url': photo.image.url if photo.image else None
        }
        
        # Enregistrer dans l'historique avant suppression
        BiometrieAuditService.enregistrer_action(
            type_objet='photo',
            objet_id=photo.id,
            action='suppression',
            criminel=criminel,
            utilisateur=self.request.user,
            description=f'Suppression sécurisée - Raison: {raison}',
            donnees_avant=donnees_avant,
            request=self.request
        )
        
        # Supprimer la photo
        photo.delete()
        
        return Response({
            'status': 'Photo supprimée avec succès',
            'message': 'La suppression a été enregistrée dans l\'historique d\'audit',
            'photo_id': pk,
            'raison': raison
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def definir_principale(self, request, pk=None):
        """Définir une photo comme principale pour un criminel"""
        photo = self.get_object()
        
        # Retirer le statut principal des autres photos
        BiometriePhoto.objects.filter(
            criminel=photo.criminel,
            est_principale=True
        ).exclude(pk=photo.pk).update(est_principale=False)
        
        # Définir cette photo comme principale
        photo.est_principale = True
        photo.save()
        
        serializer = self.get_serializer(photo)
        return Response({
            'status': 'Photo définie comme principale',
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def activer(self, request, pk=None):
        """Activer une photo biométrique"""
        photo = self.get_object()
        photo.est_active = True
        photo.save()
        
        # Enregistrer dans l'historique
        BiometrieAuditService.enregistrer_action(
            type_objet='photo',
            objet_id=photo.id,
            action='activation',
            criminel=photo.criminel,
            utilisateur=self.request.user if self.request.user.is_authenticated else None,
            description='Photo biométrique activée',
            donnees_apres={'est_active': True},
            request=self.request
        )
        
        serializer = self.get_serializer(photo)
        return Response({
            'status': 'Photo activée',
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def desactiver(self, request, pk=None):
        """Désactiver une photo biométrique"""
        photo = self.get_object()
        photo.est_active = False
        photo.save()
        
        # Enregistrer dans l'historique
        BiometrieAuditService.enregistrer_action(
            type_objet='photo',
            objet_id=photo.id,
            action='desactivation',
            criminel=photo.criminel,
            utilisateur=self.request.user if self.request.user.is_authenticated else None,
            description='Photo biométrique désactivée',
            donnees_apres={'est_active': False},
            request=self.request
        )
        
        serializer = self.get_serializer(photo)
        return Response({
            'status': 'Photo désactivée',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def historique(self, request):
        """Récupérer l'historique des modifications de photos"""
        photo_id = request.query_params.get('photo_id')
        criminel_id = request.query_params.get('criminel_id')
        limite = int(request.query_params.get('limite', 50))
        
        historique = BiometrieAuditService.obtenir_historique(
            type_objet='photo',
            objet_id=int(photo_id) if photo_id else None,
            criminel_id=int(criminel_id) if criminel_id else None,
            limite=limite
        )
        
        serializer = BiometrieHistoriqueSerializer(historique, many=True)
        return Response(serializer.data)


class BiometrieEmpreinteViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les empreintes digitales
    """
    queryset = BiometrieEmpreinte.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return BiometrieEmpreinteCreateSerializer
        return BiometrieEmpreinteSerializer
    
    def get_queryset(self):
        queryset = BiometrieEmpreinte.objects.select_related(
            'criminel', 'enregistre_par'
        )
        
        # Filtrer par criminel
        criminel_id = self.request.query_params.get('criminel', None)
        if criminel_id:
            queryset = queryset.filter(criminel_id=criminel_id)
        
        # Filtrer par doigt
        doigt = self.request.query_params.get('doigt', None)
        if doigt:
            queryset = queryset.filter(doigt=doigt)
        
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(enregistre_par=self.request.user)
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Récupérer toutes les empreintes d'un criminel"""
        criminel_id = request.query_params.get('criminel_id')
        if not criminel_id:
            return Response(
                {'error': 'criminel_id requis'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        empreintes = self.get_queryset().filter(criminel_id=criminel_id)
        serializer = self.get_serializer(empreintes, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['delete'])
    def supprimer(self, request, pk=None):
        """Supprimer une empreinte digitale"""
        empreinte = self.get_object()
        empreinte.delete()
        return Response({'status': 'Empreinte supprimée avec succès'}, status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=True, methods=['post'])
    def activer(self, request, pk=None):
        """Activer une empreinte digitale"""
        empreinte = self.get_object()
        empreinte.est_active = True
        empreinte.save()
        
        serializer = self.get_serializer(empreinte)
        return Response({
            'status': 'Empreinte activée',
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def desactiver(self, request, pk=None):
        """Désactiver une empreinte digitale"""
        empreinte = self.get_object()
        empreinte.est_active = False
        empreinte.save()
        
        serializer = self.get_serializer(empreinte)
        return Response({
            'status': 'Empreinte désactivée',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def statistiques_main(self, request):
        """Statistiques par main (droite/gauche)"""
        empreintes_droite = BiometrieEmpreinte.objects.filter(
            doigt__contains='droit'
        ).count()
        empreintes_gauche = BiometrieEmpreinte.objects.filter(
            doigt__contains='gauche'
        ).count()
        
        return Response({
            'empreintes_main_droite': empreintes_droite,
            'empreintes_main_gauche': empreintes_gauche,
            'total': empreintes_droite + empreintes_gauche
        })


class BiometrieScanResultatViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les résultats de scans biométriques
    """
    queryset = BiometrieScanResultat.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return BiometrieScanResultatCreateSerializer
        return BiometrieScanResultatSerializer
    
    def get_queryset(self):
        queryset = BiometrieScanResultat.objects.select_related(
            'criminel_correspondant', 'execute_par'
        )
        
        # Filtrer par type de scan
        type_scan = self.request.query_params.get('type', None)
        if type_scan:
            queryset = queryset.filter(type_scan=type_scan)
        
        # Filtrer par statut
        statut = self.request.query_params.get('statut', None)
        if statut:
            queryset = queryset.filter(statut=statut)
        
        # Filtrer par criminel
        criminel_id = self.request.query_params.get('criminel', None)
        if criminel_id:
            queryset = queryset.filter(criminel_correspondant_id=criminel_id)
        
        # Filtrer les correspondances valides
        valide_only = self.request.query_params.get('valide', None)
        if valide_only == 'true':
            queryset = [scan for scan in queryset if scan.est_correspondance_valide()]
        
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(execute_par=self.request.user)
    
    @action(detail=False, methods=['get'])
    def statistiques(self, request):
        """Statistiques globales des scans"""
        total_scans = BiometrieScanResultat.objects.count()
        scans_reussis = BiometrieScanResultat.objects.filter(statut='termine').count()
        scans_echoues = BiometrieScanResultat.objects.filter(statut='echec').count()
        
        # Temps moyen d'exécution
        temps_moyen = BiometrieScanResultat.objects.aggregate(
            Avg('temps_execution')
        )['temps_execution__avg'] or 0
        
        # Taux de réussite
        taux_reussite = (scans_reussis / total_scans * 100) if total_scans > 0 else 0
        
        # Statistiques par type de scan
        stats_par_type = BiometrieScanResultat.objects.values('type_scan').annotate(
            count=Count('id'),
            temps_moyen=Avg('temps_execution')
        )
        
        return Response({
            'total_scans': total_scans,
            'scans_reussis': scans_reussis,
            'scans_echoues': scans_echoues,
            'taux_reussite': round(taux_reussite, 2),
            'temps_moyen_execution': round(temps_moyen, 2),
            'statistiques_par_type': list(stats_par_type)
        })
    
    @action(detail=False, methods=['get'])
    def recents(self, request):
        """Récupérer les scans les plus récents"""
        limit = int(request.query_params.get('limit', 10))
        scans = self.get_queryset()[:limit]
        serializer = self.get_serializer(scans, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def marquer_termine(self, request, pk=None):
        """Marquer un scan comme terminé"""
        scan = self.get_object()
        scan.statut = 'termine'
        scan.save()
        
        serializer = self.get_serializer(scan)
        return Response({
            'status': 'Scan marqué comme terminé',
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def marquer_echec(self, request, pk=None):
        """Marquer un scan comme échoué"""
        scan = self.get_object()
        scan.statut = 'echec'
        scan.save()
        
        serializer = self.get_serializer(scan)
        return Response({
            'status': 'Scan marqué comme échoué',
            'data': serializer.data
        })


class BiometrieStatistiquesViewSet(viewsets.ViewSet):
    """
    ViewSet pour les statistiques globales biométriques
    """
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """Statistiques globales du système biométrique (endpoint principal)"""
        total_photos = BiometriePhoto.objects.count()
        total_empreintes = BiometrieEmpreinte.objects.count()
        total_scans = BiometrieScanResultat.objects.count()
        
        scans_reussis = BiometrieScanResultat.objects.filter(statut='termine').count()
        scans_echoues = BiometrieScanResultat.objects.filter(statut='echec').count()
        
        taux_reussite = (scans_reussis / total_scans * 100) if total_scans > 0 else 0
        
        temps_moyen = BiometrieScanResultat.objects.aggregate(
            Avg('temps_execution')
        )['temps_execution__avg'] or 0
        
        data = {
            'total_photos': total_photos,
            'total_empreintes': total_empreintes,
            'total_scans': total_scans,
            'scans_reussis': scans_reussis,
            'scans_echoues': scans_echoues,
            'taux_reussite': round(taux_reussite, 2),
            'temps_moyen_scan': round(temps_moyen, 2)
        }
        
        serializer = BiometrieStatistiquesSerializer(data)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def globales(self, request):
        """Alias pour les statistiques globales"""
        return self.list(request)


class ReconnaissanceFacialeViewSet(viewsets.ViewSet):
    """
    ViewSet pour la reconnaissance faciale
    """
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def rechercher(self, request):
        """
        Rechercher un visage dans toute la base de données
        
        Endpoint: POST /api/biometrie/reconnaissance-faciale/rechercher/
        
        Body (multipart/form-data):
            - image: Image à rechercher
            - seuil_confiance: Seuil minimal (0.0 à 1.0)
            - limite_resultats: Nombre max de résultats
            - sauvegarder_resultat: Sauvegarder dans la BD (boolean)
        """
        # Valider les données
        serializer = ReconnaissanceFacialeUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        image = serializer.validated_data['image']
        seuil_confiance = serializer.validated_data.get('seuil_confiance', 0.6)
        limite_resultats = serializer.validated_data.get('limite_resultats', 10)
        sauvegarder = serializer.validated_data.get('sauvegarder_resultat', True)
        
        # Effectuer la recherche
        service = ReconnaissanceFacialeService(seuil_confiance=seuil_confiance)
        resultats = service.rechercher_dans_bd(
            image_source=image,
            limite_resultats=limite_resultats,
            utilisateur=request.user
        )
        
        # Sauvegarder le résultat si demandé
        if sauvegarder and resultats.get('succes'):
            meilleure = resultats.get('meilleure_correspondance')
            
            if meilleure:
                # Sauvegarder temporairement l'image
                from django.core.files.base import ContentFile
                import uuid
                
                image.seek(0)
                image_content = ContentFile(image.read(), name=f'scan_{uuid.uuid4()}.jpg')
                
                BiometrieScanResultat.objects.create(
                    type_scan='facial',
                    image_source=image_content,
                    criminel_correspondant_id=meilleure['criminel_id'],
                    score_correspondance=meilleure['score_correspondance'],
                    seuil_confiance=seuil_confiance,
                    resultats_json=json.dumps(resultats['tous_resultats'][:5]),
                    nombre_comparaisons=resultats['nombre_comparaisons'],
                    temps_execution=resultats['temps_execution'],
                    statut='termine',
                    execute_par=request.user
                )
        
        # Retourner les résultats
        return Response(resultats, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def comparer_avec_criminel(self, request):
        """
        Comparer une image avec un criminel spécifique
        
        Endpoint: POST /api/biometrie/reconnaissance-faciale/comparer_avec_criminel/
        
        Body (multipart/form-data):
            - image: Image à comparer
            - criminel_id: ID du criminel
            - seuil_confiance: Seuil minimal (0.0 à 1.0)
        """
        # Valider les données
        serializer = ComparaisonCriminelSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        image = serializer.validated_data['image']
        criminel_id = serializer.validated_data['criminel_id']
        seuil_confiance = serializer.validated_data.get('seuil_confiance', 0.6)
        
        # Effectuer la comparaison
        service = ReconnaissanceFacialeService(seuil_confiance=seuil_confiance)
        resultats = service.comparer_avec_criminel(
            image_source=image,
            criminel_id=criminel_id
        )
        
        return Response(resultats, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def generer_encodage(self, request):
        """
        Générer un encodage facial à partir d'une image
        
        Endpoint: POST /api/biometrie/reconnaissance-faciale/generer_encodage/
        """
        if 'image' not in request.FILES:
            return Response(
                {'erreur': 'Image requise'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        image = request.FILES['image']
        
        service = ReconnaissanceFacialeService()
        encodage = service.generer_encodage_facial(image)
        
        if encodage is None:
            return Response(
                {'succes': False, 'erreur': 'Aucun visage détecté dans l\'image'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return Response({
            'succes': True,
            'encodage': encodage,
            'longueur': len(encodage)
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def mettre_a_jour_encodages(self, request):
        """
        Recalculer les encodages faciaux
        
        Endpoint: POST /api/biometrie/reconnaissance-faciale/mettre_a_jour_encodages/
        
        Body (JSON):
            - criminel_id: ID du criminel (optionnel, si None = tous)
        """
        serializer = MiseAJourEncodagesSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        criminel_id = serializer.validated_data.get('criminel_id')
        
        service = ReconnaissanceFacialeService()
        resultats = service.mettre_a_jour_encodages(criminel_id=criminel_id)
        
        return Response(resultats, status=status.HTTP_200_OK)


class BiometrieHistoriqueViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour consulter l'historique biométrique (lecture seule)
    """
    queryset = BiometrieHistorique.objects.all()
    serializer_class = BiometrieHistoriqueSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = BiometrieHistorique.objects.select_related(
            'criminel', 'effectue_par'
        )
        
        # Filtrer par type d'objet
        type_objet = self.request.query_params.get('type_objet')
        if type_objet:
            queryset = queryset.filter(type_objet=type_objet)
        
        # Filtrer par objet_id
        objet_id = self.request.query_params.get('objet_id')
        if objet_id:
            queryset = queryset.filter(objet_id=objet_id)
        
        # Filtrer par criminel
        criminel_id = self.request.query_params.get('criminel_id')
        if criminel_id:
            queryset = queryset.filter(criminel_id=criminel_id)
        
        # Filtrer par action
        action = self.request.query_params.get('action')
        if action:
            queryset = queryset.filter(action=action)
        
        # Filtrer par utilisateur
        utilisateur_id = self.request.query_params.get('utilisateur_id')
        if utilisateur_id:
            queryset = queryset.filter(effectue_par_id=utilisateur_id)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def par_criminel(self, request):
        """Historique pour un criminel spécifique"""
        criminel_id = request.query_params.get('criminel_id')
        if not criminel_id:
            return Response(
                {'erreur': 'criminel_id requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        limite = int(request.query_params.get('limite', 50))
        
        historique = self.get_queryset().filter(criminel_id=criminel_id)[:limite]
        serializer = self.get_serializer(historique, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def par_utilisateur(self, request):
        """Historique des actions d'un utilisateur"""
        utilisateur_id = request.query_params.get('utilisateur_id')
        if not utilisateur_id:
            return Response(
                {'erreur': 'utilisateur_id requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        limite = int(request.query_params.get('limite', 50))
        
        historique = self.get_queryset().filter(effectue_par_id=utilisateur_id)[:limite]
        serializer = self.get_serializer(historique, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistiques(self, request):
        """Statistiques de l'historique"""
        queryset = self.get_queryset()
        
        stats_par_action = queryset.values('action').annotate(
            count=Count('id')
        ).order_by('-count')
        
        stats_par_type = queryset.values('type_objet').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'total_actions': queryset.count(),
            'par_action': list(stats_par_action),
            'par_type_objet': list(stats_par_type)
        })

