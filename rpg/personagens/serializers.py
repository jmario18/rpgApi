from rest_framework import serializers
from .models import Personagem, PersonagemArma, PersonagemArmadura, PersonagemItem, PersonagemTalento
from armas.serializers import SerializerArma
from armaduras.serializers import SerializerArmadura
from armas.models import Arma
from armaduras.models import Armadura
from itens.models import Item
from itens.serializers import SerializerItem
from talentos.serializers import SerializerTalento
from classes.serializers import SerializerClasse
from classes.models import Classe

class SerializerPersonagemArma(serializers.ModelSerializer):
    arma = SerializerArma(read_only=True)

    arma_id = serializers.PrimaryKeyRelatedField(
        queryset=Arma.objects.all(),
        source="arma",
        write_only=True
    )

    class Meta:
        model = PersonagemArma
        fields = [
            'id',
            'personagem',
            'arma',
            'arma_id',
            'quantidade',
            'equipado'
        ]

class SerializerPersonagemArmadura(serializers.ModelSerializer):
    armadura = SerializerArmadura(read_only=True)

    armadura_id = serializers.PrimaryKeyRelatedField(
        queryset=Armadura.objects.all(),
        source="armadura",
        write_only=True
    )

    class Meta:
        model = PersonagemArmadura
        fields = [
            'id',
            'personagem',
            'armadura',
            'armadura_id',
            'equipado'
        ]

class SerializerPersonagemItem(serializers.ModelSerializer):
    item = SerializerItem(read_only=True)

    item_id = serializers.PrimaryKeyRelatedField(
        queryset=Item.objects.all(),
        source="item",
        write_only=True
    )

    class Meta:
        model = PersonagemItem
        fields = [
            'id',
            'personagem',
            'item',
            'item_id',
            'equipado',
            'quantidade',
            'sintonizado'
        ]

class SerializerPersonagemTalento(serializers.ModelSerializer):
    talento = SerializerTalento(read_only=True)

    class Meta:
        model = PersonagemTalento
        fields = [
            'id',
            'personagem',
            'talento',
        ]

class SerializerPersonagemClasse(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = [
            'id',
            'nome',
        ]

class SerializerPersonagem(serializers.ModelSerializer):
    armas = SerializerPersonagemArma(many = True, read_only= True)
    armaduras = SerializerPersonagemArmadura(many = True, read_only= True)
    itens = SerializerPersonagemItem(many = True, read_only= True)
    talentos = SerializerPersonagemTalento(many = True, read_only=True)

    class Meta:
        model = Personagem
        fields = [
            'id',
            'nome',
            'level',
            'class1',
            'class2',
            'forca',
            'destreza',
            'constituicao',
            'inteligencia',
            'sabedoria',
            'carisma',
            'armas',
            'armaduras',
            'itens',
            'talentos',
            'atletismo',
            'acrobacia',
            'furtividade',
            'prestidigitacao',
            'arcanismo',
            'historia',
            'investigacao',
            'natureza',
            'religiao',
            'intuicao',
            'lidar_com_animais',
            'medicina',
            'percepcao',
            'sobrevivencia',
            'atuacao',
            'enganacao',
            'intimidacao',
            'persuasao',
            'cobre',
            'prata',
            'electrum',
            'ouro',
            'platina',
            'anotacoes',
            'xp',
            'lv1',
            'lv2',
            'lv3',
            'lv4',
            'lv5',
            'lv6',
            'lv7',
            'lv8',
            'lv9',
            'lv10',
            'lv11',
            'lv12',
            'lv13',
            'lv14',
            'lv15',
            'lv16'
            ]

