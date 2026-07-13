from django.shortcuts import render
from .models import Campanha
from .serializers import CampanhaSerializer
from django.db.models import Q
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .permissions import IsMestre
# Create your views here.

class ViewSetCampanha(ModelViewSet):
    queryset = Campanha.objects.all()
    serializer_class = CampanhaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        return Campanha.objects.filter(
            Q(mestre=user) |
            Q(membros__user=user)
        ).distinct()
    
    def perform_create(self, serializer):
        serializer.save(mestre=self.request.user)

    def get_permissions(self):
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsMestre()]
        return [IsAuthenticated()]
