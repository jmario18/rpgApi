from django.contrib import admin
from .models import Personagem, PersonagemArma, PersonagemArmadura, PersonagemItem, PersonagemTalento

# Register your models here.

# criar inlines para depois criar a classe Admin
class PersonagemArmaInline(admin.TabularInline):
    model = PersonagemArma

class PersonagemArmaduraInline(admin.TabularInline):
    model = PersonagemArmadura

class PersonagemItemInline(admin.TabularInline):
    model = PersonagemItem

class PersonagemTalentoInline(admin.TabularInline):
    model = PersonagemTalento

# fazer isso faz com que PersonagemArma, PersonagemTalento, PersonagemItem e PersonagemArmadura seja modificado diretamentedo personagem
@admin.register(Personagem)
class PersonagemAdmin(admin.ModelAdmin):
    inlines = [PersonagemArmaInline, PersonagemArmaduraInline, PersonagemItemInline, PersonagemTalentoInline]

