from django.db import models
from personas.models import Personas
from centros_educativos.models import CentrosEducativos


class CargosCentro(models.Model):
    id_cargo = models.AutoField(primary_key=True) # Clave primaria de la tabla

    # Relación muchos a uno con Centros Educativos
    id_centro = models.ForeignKey(
        CentrosEducativos, # Modelo relacionado
        on_delete=models.DO_NOTHING, # No se borra en cascada
        db_column='id_centro', # Nombre de la columna 
        blank=True, # Puede no tener valor en el formulario
        null=True #Puede ser nulo en la BD
    )

    # Relación muchos a uno con Personas. Mismo procedimiento
    id_persona = models.ForeignKey(
        Personas,
        on_delete=models.DO_NOTHING,
        db_column='id_persona',
        blank=True,
        null=True
    )

    curso_academico = models.CharField(max_length=10) # Curso académico del cargo
    tipo_cargo = models.CharField(max_length=12) # Tipo de cargo

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'cargos_centro'

    # Devuelve el objeto como texto
    def __str__(self):
        return f"{self.tipo_cargo} - {self.id_persona} ({self.curso_academico})"
