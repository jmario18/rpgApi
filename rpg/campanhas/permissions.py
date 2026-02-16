from rest_framework.permissions import BasePermission

class IsMestre(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.mestre == request.user
    