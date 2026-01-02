from django import forms

from .models import CiclosFormativos


class CiclosFormativosForm(forms.ModelForm):
    class Meta:
        model = CiclosFormativos

        fields = ["codigo_ciclo", "nombre_ciclo"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
