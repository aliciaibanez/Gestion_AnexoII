from django import forms

from .models import CentrosEducativos


class CentrosEducativosForm(forms.ModelForm):
    class Meta:
        model = CentrosEducativos

        fields = ["codigo_centro", "denominacion", "cif", "email", "telefono"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
