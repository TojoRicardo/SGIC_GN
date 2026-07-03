from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Notification
from .serializers import NotificationSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Notification.objects.filter(utilisateur=self.request.user)
        lue = self.request.query_params.get('lue')
        if lue is not None:
            queryset = queryset.filter(lue=lue.lower() in ('true', '1', 'yes'))
        return queryset

    def perform_create(self, serializer):
        serializer.save(utilisateur=self.request.user)

    @action(detail=False, methods=['get'])
    def non_lues(self, request):
        notifications = self.get_queryset().filter(lue=False)
        serializer = self.get_serializer(notifications, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def count_non_lues(self, request):
        count = self.get_queryset().filter(lue=False).count()
        return Response({'count': count})

    @action(detail=True, methods=['patch'])
    def marquer_lue(self, request, pk=None):
        notification = self.get_object()
        notification.marquer_comme_lue()
        serializer = self.get_serializer(notification)
        return Response(serializer.data)

    @action(detail=False, methods=['patch'])
    def marquer_toutes_lues(self, request):
        updated = self.get_queryset().filter(lue=False).update(lue=True)
        return Response({'updated': updated})

    @action(detail=False, methods=['delete'])
    def supprimer_lues(self, request):
        deleted, _ = self.get_queryset().filter(lue=True).delete()
        return Response({'deleted': deleted})

    @action(detail=False, methods=['post'])
    def tester(self, request):
        notification = Notification.objects.create(
            utilisateur=request.user,
            titre='Notification de test',
            message='Ceci est une notification de test du système SGIC.',
            type='info',
            lien='/notifications',
        )
        serializer = self.get_serializer(notification)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
