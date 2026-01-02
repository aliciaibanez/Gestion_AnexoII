from django import forms

from .models import TutoresEmpresa


class TutoresEmpresaForm(forms.ModelForm):
    class Meta:
        model = TutoresEmpresa

        fields = ["id_empresa", "id_persona", "curso_academico"]


class CSVUploadForm(forms.Form):
    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
