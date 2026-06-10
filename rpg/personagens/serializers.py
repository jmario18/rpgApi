from rest_framework import serializers
from .models import Personagem, PersonagemArma, PersonagemArmadura, PersonagemItem, PersonagemTalento
from armas.serializers import SerializerArma
from armaduras.serializers import SerializerArmadura
from itens.serializers import SerializerItem
from talentos.serializers import SerializerTalento
from classes.serializers import SerializerClasse
from classes.models import Classe

class SerializerPersonagemArma(serializers.ModelSerializer):
    arma = SerializerArma(read_only=True)

    class Meta:
        model = PersonagemArma
        fields = [
            'id',
            'arma',
            'quantidade',
            'equipado'
        ]

class SerializerPersonagemArmadura(serializers.ModelSerializer):
    armadura = SerializerArmadura(read_only=True)

    class Meta:
        model = PersonagemArmadura
        fields = [
            'id',
            'armadura',
            'equipado'
        ]

class SerializerPersonagemItem(serializers.ModelSerializer):
    item = SerializerItem(read_only=True)

    class Meta:
        model = PersonagemItem
        fields = [
            'id',
            'item',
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
    class1 = SerializerPersonagemClasse(read_only=True)
    class2 = SerializerPersonagemClasse(read_only=True)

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
            ]

