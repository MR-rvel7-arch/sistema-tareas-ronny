from django.db import models


class Tarea(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Título")
    descripcion = models.CharField(max_length=500, blank=True, verbose_name="Descripción")
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creada", "-pk"]
