from django.urls import path
from . import views

app_name = "galeria"

urlpatterns = [
    path("", views.index, name="index" ),
    path("<slug:slug>/", views.trabajo_realizado, name="trabajo_realizado"),
]