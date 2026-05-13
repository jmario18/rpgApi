from rest_framework import serializers
from .models import Classe

class SerializerClasse(serializers.ModelSerializer):
    model = Classe
    fields = ['id', 'nome', 'proficiencias', 'name_lvl1', 'lvl1', 'name_lvl2', 'lvl2', 'name_lvl3', 'lvl3', 'name_lvl4', 'lvl4', 'name_lvl5', 'lvl5', 'name_lvl6', 'lvl6', 'name_lvl7', 'lvl7', 'name_lvl8', 'lvl8', 'name_lvl9', 'lvl9', 'name_lvl10', 'lvl10', 'name_lvl11', 'lvl11', 'name_lvl12', 'lvl12', 'name_lvl13', 'lvl13', 'name_lvl14', 'lvl14', 'name_lvl15', 'lvl15', 'name_lvl16', 'lvl16', 'name_lvl17', 'lvl17', 'name_lvl18', 'lvl18', 'name_lvl19', 'lvl19', 'name_lvl20', 'lvl20',]