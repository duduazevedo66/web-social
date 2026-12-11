from django.contrib import admin
from .models import Image


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'image', 'created']
    list_filter = ['created']

    # RESPONSÁVEL POR: registrar o modelo Image no Django Admin e configurar
    # quais colunas aparecem na listagem e quais filtros laterais existem.