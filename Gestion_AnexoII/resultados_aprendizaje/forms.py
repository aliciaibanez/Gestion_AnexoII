from django import forms
from .models import ResultadosAprendizaje


class ResultadosAprendizajeForm(forms.ModelForm):
    class Meta:
        model = ResultadosAprendizaje
        fields = ["id_modulo", "identificador_ra", "descripcion"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
