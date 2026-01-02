from django import forms

from .models import Empresas


class EmpresasForm(forms.ModelForm):
    class Meta:
        model = Empresas

        fields = ["cif", "denominacion", "direccion", "poblacion", "email", "telefono"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
