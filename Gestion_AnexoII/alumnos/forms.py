from django import forms
from .models import Alumnos


class AlumnosForm(forms.ModelForm):
    class Meta:
        model = Alumnos
        fields = ["id_persona", "nuss"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
