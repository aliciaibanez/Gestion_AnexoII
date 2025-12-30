from django.db import models
from personas.models import Personas

class Alumnos(models.Model):
    # Relación uno a uno con Persona
    id_persona = models.OneToOneField(
        Personas, # Modelo a relacionar
        on_delete=models.DO_NOTHING, # No borrar en cascada
        primary_key=True, # Clave primaria (id_persona SQL)
        db_column='id_persona' # Columna
    )
    nuss = models.CharField(max_length=20, blank=True, null=True) # Puede estar en blanco en el formulario y ser nulo en la BD.


    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'alumnos'
        
    # Devuelve el objeto como texto
    def __str__(self):
        return f"Alumno: {self.id_persona}"
