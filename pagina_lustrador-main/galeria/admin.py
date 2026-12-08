
from django.contrib import admin
from .models import Galeria, Foto


class ImageInline(admin.TabularInline):
    model = Foto
    extra = 1

    fields = ["imagen", "tipo", "orden", "image_tag"]
    readonly_fields = ["image_tag"]

    ordering = ["orden"]


@admin.register(Galeria)
class GaleriaAdmin(admin.ModelAdmin):

    inlines = [ImageInline]

    exclude = ["slug"]

    list_display = ["titulo", "fecha"]
    search_fields = ["titulo", "descripcion"]
    ordering = ["-fecha"]
