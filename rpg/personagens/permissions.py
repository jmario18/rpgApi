from rest_framework.permissions import BasePermission, SAFE_METHODS

class EhDonoOuAdmin(BasePermission):  
    def has_permission(self, request, view):
        return True
    
    # tem que ser has_permission ou has_object_permission
    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True

        if request.method in SAFE_METHODS:
            return getattr(obj,'public',False) or getattr(obj,'dono',None) == request.user
        
        return getattr(obj, 'dono', None)== request.user

class EhDonoOuMestre(BasePermission):

    def has_object_permission(self, request, view, obj):
        user = request.user

        if not user.is_authenticated:
            return False

        if user.is_staff:
            return True

        if hasattr(obj, "dono") and obj.dono == user:
            return True

        if hasattr(obj, "campanha") and obj.campanha and obj.campanha.mestre == user:
            return True

        return False

class EhDonoOuMestreInventario(BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user

        personagem = obj.personagem

        if user.is_staff:
            return True
        
        if personagem.dono == user:
            return True
        
        if personagem.campanha and personagem.campanha.mestre == user:
            return True
        
        return False