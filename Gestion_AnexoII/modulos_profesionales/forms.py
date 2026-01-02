from django import forms

from .models import ModulosProfesionales


class ModulosProfesionalesForm(forms.ModelForm):
    class Meta:
        model = ModulosProfesionales

        fields = ["id_ciclo", "codigo_modulo", "nombre_modulo"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
