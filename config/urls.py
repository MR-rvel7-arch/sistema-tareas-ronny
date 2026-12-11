from django.urls import path

from tareas.views import Inicio

urlpatterns = [path("", Inicio.as_view(), name="inicio")]
