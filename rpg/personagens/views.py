from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from .models import Personagem, PersonagemArma, PersonagemArmadura, PersonagemItem
from .serializers import SerializerPersonagem, SerializerArma, SerializerPersonagemArma, SerializerPersonagemArmadura, SerializerPersonagemItem
from .permissions import EhDonoOuAdmin, EhDonoOuMestre, EhDonoOuMestreInventario


# Create your views here.

class ViewSetPersonagem(viewsets.ModelViewSet):
    queryset = Personagem.objects.all()
    serializer_class = SerializerPersonagem
    #permission_classes = [permissions.IsAuthenticated]
    permission_classes = [permissions.IsAuthenticated, EhDonoOuMestre]

    def get_queryset(self):
        user = self.request.user

        return Personagem.objects.filter(
            Q(dono = user) |
            Q(campanha__mestre = user)
        ).distinct()
    
    def perform_create(self, serializer):
        serializer.save(dono=self.request.user)

class ViewSetPersonagemArma(viewsets.ModelViewSet):
    queryset = PersonagemArma.objects.all()
    serializer_class = SerializerPersonagemArma
    #verificar as permissões
    permission_classes = [IsAuthenticated, EhDonoOuMestreInventario]

    @action(detail=True, methods=['post'])
    def equipar(self, request, pk=None):
        # get object pega o objeto PersonagemArma
        personagem_arma = self.get_object()
        soma = 0
        personagem = personagem_arma.personagem
        for c in personagem.armas.all():
            # c == PersonagemArma, pegar valores equipado
            soma += c.equipado

        if soma >=2:
            return Response(
                {"error":"Não é possivel equipar mais do que 2 armas."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if personagem_arma.equipado >= personagem_arma.quantidade:
            return Response(
                {"error":"Não é possivel equipar mais armas do que você possui."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        personagem_arma.equipado += 1
        personagem_arma.save()

        return Response(
            {"message":"Arma equipada com sucesso."},
            status=status.HTTP_200_OK
        )
    @action(detail=True, methods=['post'])
    def desequipar(self, request, pk=None):
        personagem_arma = self.get_object()

        if personagem_arma.equipado > personagem_arma.quantidade:
            return Response(
                {"error":"Não é possivel desequipar mais armas do que você possui."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if personagem_arma.equipado == 0:
            return Response(
                {"error":"Não é possivel desequipar uma arma que não está equipada"},
                status=status.HTTP_400_BAD_REQUEST
            )

        personagem_arma.equipado -= 1
        personagem_arma.save()

        return Response(
            {"message":"Arma desequipada com sucesso."},
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'])
    def remover(self, request, pk=None):


        personagem_arma = self.get_object()

        if personagem_arma.quantidade > 1:
            personagem_arma.quantidade -= 1
            personagem_arma.save()

            return Response(
                {"message":"Quantidade reduzida"},
                status=status.HTTP_200_OK
            )
    
        personagem_arma.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

    def perform_create(self, serializer):
        personagem = serializer.validated_data['personagem']
        user = self.request.user

        if personagem.dono == user:
            serializer.save()
            return
        
        if personagem.campanha and personagem.campanha.mestre == user:
            serializer.save()
            return
        
        raise PermissionDenied('Sem permissão')
    
class ViewSetPersonagemArmadura(viewsets.ModelViewSet):
    queryset = PersonagemArmadura.objects.all()
    serializer_class = SerializerPersonagemArmadura
    permission_classes = [IsAuthenticated, EhDonoOuMestreInventario]

    @action(detail=True, methods=['post'])
    def equipar(self, request, pk=None):
        personagem_armadura = self.get_object()
        eq = False
        for a in personagem_armadura.personagem.armaduras.all():
            if a.equipado == True:
                eq = True

        if eq:
            return Response(
                {"error":"Não é possivel equipar outra armadura"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if personagem_armadura.equipado:
            return Response(
                {"error":"Não é possivel equipar essa armadura mais de uma vez."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        personagem_armadura.equipado = True
        personagem_armadura.save()

        return Response(
            {"message":"Armadura equipada com sucesso!"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'])
    def desequipar(self, request, pk=None):
        personagem_armadura = self.get_object()
        if not personagem_armadura.equipado:
            return Response(
                {"error":"Você não está com essa armadura equipada!"},
                status=status.HTTP_400_BAD_REQUEST
            )

        personagem_armadura.equipado = False
        personagem_armadura.save()
        
        return Response(
            {"message":"Armadura desequipada com sucesso!"},
            status=status.HTTP_200_OK
        )
    
    def perform_create(self, serializer):
        personagem = serializer.validated_data['personagem']
        user = self.request.user

        if personagem.dono == user:
            serializer.save()
            return
        
        if personagem.campanha and personagem.campanha.mestre == user:
            serializer.save()
            return
        
        raise PermissionDenied('Sem permissão')

class ViewSetPersonagemItem(viewsets.ModelViewSet):
    queryset = PersonagemItem.objects.all()
    serializer_class = SerializerPersonagemItem
    permission_classes = [IsAuthenticated, EhDonoOuAdmin]

    @action(detail=True, methods=['post'])
    def equipar(self, request, pk=None):
        personagem_item = self.get_object()
        sintonizados = 0
        if personagem_item.item.sintonizacao:
            for c in personagem_item.personagem.itens.all():
                if c.sintonizado:
                    sintonizados +=1
            if sintonizados == 3:
                return Response(
                    {'error':'Você não pode sintonizar mais itens'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        if personagem_item.equipado:
            return Response(
                {'error':'Esse item ja está equipado'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if personagem_item.item.consumivel:
            return Response(
                {'error':'Esse item é um consumivel'},
                status=status.HTTP_400_BAD_REQUEST
            )
        if personagem_item.item.sintonizacao:
            personagem_item.sintonizado = True
        personagem_item.equipado = True
        personagem_item.save()
        return Response(
            {'message':'Item equipado com sucesso'},
            status=status.HTTP_200_OK
        )

    @action(detail=True, methods=['post'])
    def sintonizar(self, request, pk=None):
        personagem_item = self.get_object()
        sintonizados = 0
        if personagem_item.item.sintonizacao:
            for c in personagem_item.personagem.itens.all():
                if c.sintonizado:
                    sintonizados +=1
            if sintonizados == 3:
                return Response(
                    {'error':'Você não pode sintonizar mais itens'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if personagem_item.sintonizado:
                return Response(
                    {'error':'Não é possivel sintonizar esse item novamente'}
                )
            personagem_item.sintonizado = True
            personagem_item.save()
            return Response(
                {'message':'Item sintonizado com sucesso'},
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {'error':'Esse item não pode ser sintonizado'},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['post'])
    def usar(self, request, pk=None):
        personagem_item = self.get_object()
        if personagem_item.quantidade == 0:
            return Response(
                {'error':'Não há item para utilizar'},
                status=status.HTTP_400_BAD_REQUEST
            )
        if personagem_item.item.consumivel == False:
            return Response(
                {'error':'O item não é consumível'},
                status=status.HTTP_400_BAD_REQUEST
            )
        personagem_item.quantidade -= 1
        personagem_item.save()
        return Response(
            {'message':'Item utilizado com sucesso'},
            status=status.HTTP_200_OK
        )

    def perform_create(self, serializer):
        personagem = serializer.validated_data['personagem']
        user = self.request.user

        if personagem.dono == user:
            serializer.save()
            return
        
        if personagem.campanha and personagem.campanha.mestre == user:
            serializer.save()
            return
        
        raise PermissionDenied('Sem permissão')

# --- Inspecionar item (WIP)
    @action(detail=True, methods='post')
    def ver(self, request, pk=None):
        personagem_item = self. get_object()


        return Response(
            {"message":"Item massa"}
        )