from django import forms
from .models import PlanificacionRa


class PlanificacionRaForm(forms.ModelForm):
    class Meta:
        model = PlanificacionRa
        fields = [
            "id_periodo",
            "id_ra",
            "se_desarrolla_en_centro",
            "se_desarrolla_en_empresa",
        ]
