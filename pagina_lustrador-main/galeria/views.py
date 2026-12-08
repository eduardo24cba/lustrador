
from django.shortcuts import render, get_object_or_404
from .models import Galeria

def index(request):
    trabajos = Galeria.objects.prefetch_related("fotos").all()[:6]

    for trabajo in trabajos:
        fotos = list(trabajo.fotos.all().order_by("orden", "id"))

        # Preferimos una fotografía del resultado final
        trabajo.foto_portada = next(
            (foto for foto in fotos if foto.tipo == "despues"),
            fotos[0] if fotos else None
        )

    return render(request, "galeria/index.html", {
        "trabajos": trabajos
    })


def trabajo_realizado(request, slug):
    trabajo = get_object_or_404(
        Galeria.objects.prefetch_related("fotos"),
        slug=slug
    )

    fotos = list(trabajo.fotos.all().order_by("orden", "id"))

    fotos_despues = [foto for foto in fotos if foto.tipo == "despues"]

    # La principal será una foto del resultado final.
    # Si no existe, usamos la primera foto disponible.
    foto_principal = fotos_despues[0] if fotos_despues else (
        fotos[0] if fotos else None
    )

    return render(request, "galeria/trabajo_realizado.html", {
        "trabajo": trabajo,
        "fotos": fotos,
        "foto_principal": foto_principal,
    })
