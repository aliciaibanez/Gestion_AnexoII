from django import forms
from .models import Personas


"""
Formulario de referencia para la estructura del resto de formularios del proyecto
"""

class PersonasForm(forms.ModelForm):
    """
    Formulario para la inserción manual de personas.
    Basado en el modelo Personas.
    """

    class Meta:
        model = Personas
        fields = ["nif_nie_pasaporte", "nombre", "apellidos", "email", "telefono"]
        # Campos del formulario que se mostrarán


class CSVUploadForm(forms.Form):
    """
    Formulario para la inserción de personas mediante un archivo CSV.
    No está asociado a ningún modelo.
    """

    archivo_csv = forms.FileField(label="Selecciona un archivo CSV")
