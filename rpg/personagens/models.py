from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from armas.models import Arma
from armaduras.models import Armadura
from itens.models import Item
from talentos.models import Talento
from campanhas.models import Campanha
from classes.models import Classe

# Create your models here.

class Personagem(models.Model):
    dono = models.ForeignKey(User, on_delete=models.CASCADE)
    campanha = models.ForeignKey(Campanha, on_delete=models.CASCADE, related_name='personagens', null=True, blank=True)
    nome = models.CharField(max_length=100)
    level = models.PositiveIntegerField(default=1)
    xp = models.PositiveIntegerField(default=0)
    forca =  models.PositiveIntegerField(default=10, blank=True)
    destreza =  models.PositiveIntegerField(default=10, blank=True)
    constituicao =  models.PositiveIntegerField(default=10, blank=True)
    inteligencia =  models.PositiveIntegerField(default=10, blank=True)
    sabedoria =  models.PositiveIntegerField(default=10, blank=True)
    carisma =  models.PositiveIntegerField(default=10, blank=True)
    classe_de_armadura =  models.PositiveIntegerField(default=10, blank=True)
    cobre = models.PositiveBigIntegerField(default=0)
    prata = models.PositiveBigIntegerField(default=0)
    electrum = models.PositiveBigIntegerField(default=0)
    ouro = models.PositiveBigIntegerField(default=0)
    platina = models.PositiveBigIntegerField(default=0)
    atletismo = models.BooleanField(default=False)
    acrobacia = models.BooleanField(default=False)
    furtividade = models.BooleanField(default=False)
    prestidigitacao = models.BooleanField(default=False)
    arcanismo = models.BooleanField(default=False)
    historia = models.BooleanField(default=False)
    investigacao = models.BooleanField(default=False)
    natureza = models.BooleanField(default=False)
    religiao = models.BooleanField(default=False)
    intuicao = models.BooleanField(default=False)
    lidar_com_animais = models.BooleanField(default=False)
    medicina = models.BooleanField(default=False)
    percepcao = models.BooleanField(default=False)
    sobrevivencia = models.BooleanField(default=False)
    atuacao = models.BooleanField(default=False)
    enganacao = models.BooleanField(default=False)
    intimidacao = models.BooleanField(default=False)
    persuasao = models.BooleanField(default=False)
    # Classes app needed
    class1 = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='personagens_prim', null=True, blank=True)
    class2 = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='personagens_sec', null=True, blank=True)

    lv1 = models.PositiveIntegerField(default=0)
    lv2 = models.PositiveIntegerField(default=0)
    lv3 = models.PositiveIntegerField(default=0)
    lv4 = models.PositiveIntegerField(default=0)
    lv5 = models.PositiveIntegerField(default=0)
    lv6 = models.PositiveIntegerField(default=0)
    lv7 = models.PositiveIntegerField(default=0)
    lv8 = models.PositiveIntegerField(default=0)
    lv9 = models.PositiveIntegerField(default=0)
    lv10 = models.PositiveIntegerField(default=0)
    lv11 = models.PositiveIntegerField(default=0)
    lv12 = models.PositiveIntegerField(default=0)
    lv13 = models.PositiveIntegerField(default=0)
    lv14 = models.PositiveIntegerField(default=0)
    lv15 = models.PositiveIntegerField(default=0)
    lv16 = models.PositiveIntegerField(default=0)
    """
    when showing classes information, counting how much of every class have, so it is calculated separately, and showed correctly like Bruxo 2, Guerreiro 3
    """
    backstory = models.CharField(max_length=10000, blank=True)
    anotacoes = models.CharField(max_length=20000, blank=True)

    def __str__(self):
        return self.nome
    
class PersonagemArma(models.Model):

    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE,related_name="armas")
    arma = models.ForeignKey(Arma, on_delete=models.CASCADE, related_name="donos")

    quantidade = models.PositiveIntegerField(default=0)
    equipado = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.personagem} - {self.arma} ({self.quantidade})"
    
class PersonagemArmadura(models.Model):
    
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="armaduras")
    armadura = models.ForeignKey(Armadura, on_delete=models.CASCADE, related_name="donos")

    equipado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.personagem} - {self.armadura}"
    
class PersonagemItem(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="itens")
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="donos")

    sintonizado = models.BooleanField(default=False)
    equipado = models.BooleanField(default=False)
    quantidade = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.personagem} - {self.item}"
    
class PersonagemTalento(models.Model):
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE, related_name="talentos")
    talento = models.ForeignKey(Talento, on_delete=models.CASCADE, related_name="donos")


    def __str__(self):
        return f"{self.personagem} -> {self.talento}"