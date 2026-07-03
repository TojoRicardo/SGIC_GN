"""
Views for referentiels app
"""
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import (
    RefStatutFiche, RefTypeInfraction, RefStatutAffaire,
    RefTypePhoto, RefTypeRapport, RefFormatRapport,
    RefTypeNotification, RefStatutCompte, RefTypeSession,
    RefTypeBiometrie, RefTypePrediction
)
from .serializers import (
    RefStatutFicheSerializer, RefTypeInfractionSerializer,
    RefStatutAffaireSerializer, RefTypePhotoSerializer,
    RefTypeRapportSerializer, RefFormatRapportSerializer,
    RefTypeNotificationSerializer, RefStatutCompteSerializer,
    RefTypeSessionSerializer, RefTypeBiometrieSerializer,
    RefTypePredictionSerializer
)


class RefStatutFicheViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefStatutFiche.objects.filter(actif=True)
    serializer_class = RefStatutFicheSerializer
    permission_classes = [IsAuthenticated]


class RefTypeInfractionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypeInfraction.objects.filter(actif=True)
    serializer_class = RefTypeInfractionSerializer
    permission_classes = [IsAuthenticated]


class RefStatutAffaireViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefStatutAffaire.objects.filter(actif=True)
    serializer_class = RefStatutAffaireSerializer
    permission_classes = [IsAuthenticated]


class RefTypePhotoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypePhoto.objects.filter(actif=True)
    serializer_class = RefTypePhotoSerializer
    permission_classes = [IsAuthenticated]


class RefTypeRapportViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypeRapport.objects.filter(actif=True)
    serializer_class = RefTypeRapportSerializer
    permission_classes = [IsAuthenticated]


class RefFormatRapportViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefFormatRapport.objects.filter(actif=True)
    serializer_class = RefFormatRapportSerializer
    permission_classes = [IsAuthenticated]


class RefTypeNotificationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypeNotification.objects.filter(actif=True)
    serializer_class = RefTypeNotificationSerializer
    permission_classes = [IsAuthenticated]


class RefStatutCompteViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefStatutCompte.objects.filter(actif=True)
    serializer_class = RefStatutCompteSerializer
    permission_classes = [IsAuthenticated]


class RefTypeSessionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypeSession.objects.filter(actif=True)
    serializer_class = RefTypeSessionSerializer
    permission_classes = [IsAuthenticated]


class RefTypeBiometrieViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypeBiometrie.objects.filter(actif=True)
    serializer_class = RefTypeBiometrieSerializer
    permission_classes = [IsAuthenticated]


class RefTypePredictionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RefTypePrediction.objects.filter(actif=True)
    serializer_class = RefTypePredictionSerializer
    permission_classes = [IsAuthenticated]

