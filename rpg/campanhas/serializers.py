from rest_framework import serializers
from .models import Campanha

class CampanhaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campanha
        fields = "__all__"
        read_only_fields = ["mestre"]
