from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Campanha(models.Model):
    nome = models.CharField(max_length=100)
    mestre = models.ForeignKey(User, on_delete=models.CASCADE, related_name='campanhas_mestradas')
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Membro_Campanha(models.Model):
    ROLE_CHOICES = (
        ('mestre', 'Mestre'),
        ('jogador', 'Jogador')
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='membros_campanha')
    campanha = models.ForeignKey(Campanha,on_delete=models.CASCADE, related_name="membros")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    class Meta:
        unique_together = ('user', 'campanha')