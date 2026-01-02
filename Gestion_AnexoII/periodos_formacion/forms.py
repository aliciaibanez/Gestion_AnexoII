from django import forms
from .models import PeriodosFormacion


class PeriodosFormacionForm(forms.ModelForm):
    class Meta:
        model = PeriodosFormacion
        fields = [
            "id_persona_alumno",
            "id_tutor_empresa",
            "id_tutor_centro",
            "curso_academico",
            "fecha_inicio",
            "fecha_fin",
            "horas_totales",
            "exencion_parcial",
            "regimen",
        ]
