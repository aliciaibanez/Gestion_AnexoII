from django import forms
from .models import CargosCentro


class CargosCentroForm(forms.ModelForm):
    class Meta:
        model = CargosCentro
        fields = ["id_centro", "id_persona", "curso_academico", "tipo_cargo"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
