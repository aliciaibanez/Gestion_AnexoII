from django.db import models
from .validators import validar_dni


class Personas(models.Model):
    """
    Modelo que representa a una persona y sus datos.
    Puede ser un alumno, tutor, director, etc.
    Será el modelo de referencia para el resto de modelos del proyecto.
    """

    id_persona = models.AutoField(primary_key=True)

    nif_nie_pasaporte = models.CharField(
        max_length=9,
        unique=True,
        validators=[validar_dni]
    )

    nombre = models.CharField(max_length=100)

    apellidos = models.CharField(max_length=100)

    email = models.EmailField(blank=True, null=True)

    telefono = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        db_table = "personas"

    def __str__(self):
        return (
            f"NIF: {self.nif_nie_pasaporte} | "
            f"Nombre: {self.nombre} {self.apellidos} | "
            f"Email: {self.email or '-'} | "
            f"Tel: {self.telefono or '-'}"
        )
