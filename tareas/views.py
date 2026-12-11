from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import TareaForm
from .models import Tarea


class Inicio(CreateView):
    form_class = TareaForm
    template_name = "inicio.html"
    success_url = reverse_lazy("inicio")

    def get_context_data(self, **kwargs):
        return super().get_context_data(tareas=Tarea.objects.all(), **kwargs)
