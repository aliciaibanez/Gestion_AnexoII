from django.db import models


class Personas(models.Model):
    """
    Modelo que representa a una persona y sus datos.
    Puede ser un alumno, tutor, director, etc.
    Será el modelo de referencia para el resto de modelos del proyecto.
    """

    id_persona = models.AutoField(primary_key=True)  # Clave primaria
    
    nif_nie_pasaporte = models.CharField(
        unique=True, max_length=20
    )  # Campo único para evitar duplicados
    
    nombre = models.CharField(max_length=100)
    
    apellidos = models.CharField(max_length=100)
    
    email = models.CharField(max_length=150, blank=True, null=True)
    
    telefono = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        """
        Configuración adicional del modelo.
        """

        db_table = "personas"  # Nombre de la tabla en la base de datos

    def __str__(self):
        """
        Representación en texto de la persona
        """
        return (
            f"NIF: {self.nif_nie_pasaporte} | "
            f"Nombre: {self.nombre} {self.apellidos} | "
            f"Email: {self.email} | "
            f"Tel: {self.telefono}"
        )  # Devuelve los datos de la persona
