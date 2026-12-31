from django.contrib import admin
from galeria.models import Fotografia

# Register your models here.

class ListandoFotografias(admin.ModelAdmin):
    list_display = ("id", "nome", "legenda", "publicada") #mostra os campos dos itens no admin
    list_display_links = ("id", "nome") #escolhe quais campos serão clicáveis para abrir o item no admin
    search_fields = ("nome",) #adiciona barra de pesquisa no admin
    list_filter = ("categoria",) #adiciona filtro lateral no admin
    list_editable = ("publicada",) #adiciona checkbox para alterar o campo no admin
    list_per_page = 10 #define quantos itens serão exibidos por página no admin

admin.site.register(Fotografia, ListandoFotografias)
