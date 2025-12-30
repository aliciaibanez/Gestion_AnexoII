from django.db import models

class Personas(models.Model):
    id_persona = models.AutoField(primary_key=True)
    nif_nie_pasaporte = models.CharField(unique=True, max_length=20)
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    email = models.CharField(max_length=150, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'personas'


    # Devuelve el objeto como texto
    def __str__(self):
        return f"{self.nombre} {self.apellidos}"