from django.contrib.auth import get_user_model
from django.db.models import Q
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from criminel.models import CriminalFicheCriminelle
from .models import AssignationEnquete, EmailNotification, EmailInterne
from .permissions import AssignationEnquetePermission
from .serializers import (
    AssignationEnqueteSerializer,
    EmailNotificationSerializer,
    EmailInterneListSerializer,
    EmailInterneDetailSerializer,
    EmailInterneCreateSerializer,
)

User = get_user_model()


class AssignationEnqueteViewSet(viewsets.ModelViewSet):
    """
    CRUD complet pour les assignations d'enquête.
    """

    serializer_class = AssignationEnqueteSerializer
    permission_classes = [IsAuthenticated & AssignationEnquetePermission]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ('dossier__numero_fiche', 'dossier__nom', 'dossier__prenom', 'enqueteur__username', 'etat_enquete')
    ordering_fields = ('date_assignation', 'etat_enquete')
    ordering = ('-date_assignation',)

    def get_queryset(self):
        queryset = (
            AssignationEnquete.objects
            .select_related('dossier', 'enqueteur')
            .all()
        )
        request = self.request
        user = request.user

        # Filtrage par paramètre enqueteur
        enqueteur_id = request.query_params.get('enqueteur')
        if enqueteur_id:
            queryset = queryset.filter(enqueteur_id=enqueteur_id)

        # Filtrage par état
        etat = request.query_params.get('etat')
        if etat:
            queryset = queryset.filter(etat_enquete=etat)

        # Les enquêteurs ne peuvent voir que leurs assignations
        role = (getattr(user, 'role', '') or '').lower()
        is_admin = user.is_staff or role.startswith('administrateur')
        if not is_admin:
            queryset = queryset.filter(enqueteur=user)
        return queryset

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def dossiers(self, request):
        """
        Retourne une liste simplifiée des dossiers disponibles pour l'assignation.
        """
        dossiers = (
            CriminalFicheCriminelle.objects
            .order_by('-date_creation')
            .values('id', 'numero_fiche', 'nom', 'prenom')
        )
        return Response(list(dossiers))

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def enqueteurs(self, request):
        """
        Retourne la liste des utilisateurs avec un rôle d'enquêteur.
        """
        enqueteurs = (
            User.objects
            .filter(role__icontains='Enquêteur', is_active=True)
            .values('id', 'username', 'first_name', 'last_name', 'email', 'role')
            .order_by('username')
        )
        return Response(list(enqueteurs))

    def perform_create(self, serializer):
        serializer.save(_assigned_by=self.request.user)


class EmailNotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Consultation des emails envoyés aux enquêteurs (journal automatique).
    """

    serializer_class = EmailNotificationSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ('sujet', 'message', 'destinataire__username', 'assignation__dossier__numero_fiche')
    ordering_fields = ('date_envoi',)
    ordering = ('-date_envoi',)

    def get_queryset(self):
        queryset = (
            EmailNotification.objects
            .select_related('assignation', 'assignation__dossier', 'assignation__enqueteur', 'destinataire')
        )
        user = self.request.user
        role = (getattr(user, 'role', '') or '').lower()
        is_admin = user.is_staff or role.startswith('administrateur')
        if not is_admin:
            queryset = queryset.filter(destinataire=user)
        return queryset


class EmailInterneViewSet(viewsets.ModelViewSet):
    """
    Gestion complète des emails internes (réception, envoi, lecture).
    """

    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'patch', 'delete']
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ('sujet', 'message', 'expediteur__username', 'destinataire__username')
    ordering_fields = ('date_envoi',)
    ordering = ('-date_envoi',)

    def get_queryset(self):
        user = self.request.user
        return EmailInterne.objects.filter(
            Q(destinataire=user) | Q(expediteur=user)
        ).select_related('expediteur', 'destinataire', 'reponse_a')

    def get_serializer_class(self):
        if self.action in ['list', 'envoyes']:
            return EmailInterneListSerializer
        if self.action in ['create']:
            return EmailInterneCreateSerializer
        return EmailInterneDetailSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset().filter(destinataire=request.user))
        return self._build_paginated_response(queryset)

    @action(detail=False, methods=['get'])
    def envoyes(self, request):
        queryset = self.filter_queryset(self.get_queryset().filter(expediteur=request.user))
        return self._build_paginated_response(queryset)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.save(expediteur=request.user)
        output = EmailInterneDetailSerializer(email, context={'request': request})
        return Response(output.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['patch'], url_path='lu')
    def mark_as_read(self, request, pk=None):
        email = self.get_object()
        if email.destinataire != request.user and not request.user.is_staff:
            return Response({'detail': 'Action non autorisée.'}, status=status.HTTP_403_FORBIDDEN)

        lu = request.data.get('lu', True)
        email.lu = bool(lu)
        email.save(update_fields=['lu'])
        serializer = EmailInterneDetailSerializer(email, context={'request': request})
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        email = self.get_object()
        user = request.user
        is_admin = user.is_staff or (getattr(user, 'role', '') or '').lower().startswith('administrateur')
        if email.expediteur != user and not is_admin:
            return Response({'detail': 'Seul l\'expéditeur peut supprimer ce message.'}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)

    def _build_paginated_response(self, queryset):
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

