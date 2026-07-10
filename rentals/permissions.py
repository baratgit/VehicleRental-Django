from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        # Everyone can view vehicles
        if request.method in SAFE_METHODS:
            return True

        # Only ADMIN users can add/update/delete
        return (
            request.user.is_authenticated and
            request.user.role == "ADMIN"
        )