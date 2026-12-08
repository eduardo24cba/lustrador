
import uuid

from django.db import models
from django.utils.html import format_html
from django.utils.text import slugify
from django.urls import reverse


class Galeria(models.Model):
    titulo = models.CharField(
        max_length=50,
        blank=False,
        null=False,
        unique=True
    )

    descripcion = models.TextField(
        max_length=400,
        blank=False,
        null=False
    )

    fecha = models.DateTimeField(auto_now_add=True)

    slug = models.SlugField(
        max_length=100,
        unique=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            identificador = uuid.uuid4().hex[:8]
            self.slug = f"{slugify(self.titulo)}-{identificador}"

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse(
            "galeria:trabajo_realizado",
            kwargs={"slug": self.slug}
        )

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Trabajo realizado"
        verbose_name_plural = "Trabajos realizados"


class Foto(models.Model):

    class Tipo(models.TextChoices):
        ANTES = "antes", "Antes"
        DESPUES = "despues", "Después"
        DETALLE = "detalle", "Detalle"

    galeria = models.ForeignKey(
        Galeria,
        on_delete=models.CASCADE,
        related_name="fotos"
    )

    imagen = models.ImageField(upload_to="imagenes/")

    tipo = models.CharField(
        max_length=10,
        choices=Tipo.choices,
        default=Tipo.DETALLE
    )

    orden = models.PositiveIntegerField(default=0)

    def image_tag(self):
        if self.imagen:
            return format_html(
                '<img src="{}" width="100" height="100" '
                'style="object-fit:cover; border-radius:8px;">',
                self.imagen.url
            )
        return "Sin imagen"

    image_tag.short_description = "Vista previa"

    class Meta:
        ordering = ["orden", "id"]
        verbose_name = "Fotografía"
        verbose_name_plural = "Fotografías"

    def __str__(self):
        return f"{self.galeria.titulo} - {self.get_tipo_display()}"
