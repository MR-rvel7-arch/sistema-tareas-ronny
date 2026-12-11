from django import forms

from .models import Tarea


class TareaForm(forms.ModelForm):
    titulo = forms.CharField(
        label="Título",
        min_length=3,
        max_length=100,
        help_text="Entre 3 y 100 caracteres.",
    )

    class Meta:
        model = Tarea
        fields = ["titulo", "descripcion"]
        widgets = {"descripcion": forms.Textarea(attrs={"rows": 3})}
        help_texts = {"descripcion": "Opcional. Máximo 500 caracteres."}
