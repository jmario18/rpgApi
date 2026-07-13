from rest_framework import serializers
from .models import Classe

class SerializerClasse(serializers.ModelSerializer):
    class Meta:
        model = Classe
        fields = ['id', 'nome', 'proficiencias', 'name_lv1', 'lv1', 'name_lv2', 'lv2', 'name_lv3', 'lv3', 'name_lv4', 'lv4', 'name_lv5', 'lv5', 'name_lv6', 'lv6', 'name_lv7', 'lv7', 'name_lv8', 'lv8', 'name_lv9', 'lv9', 'name_lv10', 'lv10', 'name_lv11', 'lv11', 'name_lv12', 'lv12', 'name_lv13', 'lv13', 'name_lv14', 'lv14', 'name_lv15', 'lv15', 'name_lv16', 'lv16', 'name_lv17', 'lv17', 'name_lv18', 'lv18', 'name_lv19', 'lv19', 'name_lv20', 'lv20',]