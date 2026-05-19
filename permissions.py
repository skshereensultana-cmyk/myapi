from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow only owners of an object
    to edit or delete it.

    Read-only access is allowed for everyone.
    """

    def has_object_permission(self, request, view, obj):
        # Allow GET, HEAD, and OPTIONS requests
        if request.method in permissions.SAFE_METHODS:
            return True

        # Allow write access only to the owner
        return obj.owner == request.user