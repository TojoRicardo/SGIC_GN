from rest_framework.permissions import BasePermission, SAFE_METHODS


class AssignationEnquetePermission(BasePermission):
    """
    Autorise les administrateurs à effectuer toutes les actions.
    Les enquêteurs peuvent seulement consulter leurs propres assignations.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        # Seuls les administrateurs peuvent créer, mettre à jour ou supprimer
        role = (getattr(request.user, 'role', '') or '').lower()
        return request.user.is_staff or role.startswith('admin')

    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            # Lecture autorisée pour les admins et le propriétaire
            return (
                request.user.is_staff
                or obj.enqueteur_id == request.user.id
            )

        # Pour les modifications/destructions, seul admin autorisé
        role = (getattr(request.user, 'role', '') or '').lower()
        return request.user.is_staff or role.startswith('admin')

