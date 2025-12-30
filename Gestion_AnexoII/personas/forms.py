from django import forms
from .models import Personas


class PersonasForm(forms.ModelForm):
    class Meta:
        model = Personas
        fields = [
            'nif_nie_pasaporte',
            'nombre',
            'apellidos',
            'email',
            'telefono'
        ]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
