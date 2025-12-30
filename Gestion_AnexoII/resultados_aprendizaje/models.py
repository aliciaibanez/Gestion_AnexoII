from django.db import models
from modulos_profesionales.models import ModulosProfesionales

class ResultadosAprendizaje(models.Model):
    id_ra = models.AutoField(primary_key=True)

    # Relación muchos a uno con ModulosProfesionales (Un módulo, varios RA)
    id_modulo = models.ForeignKey(
        ModulosProfesionales, # Modelo relacionado
        on_delete=models.DO_NOTHING,   
        db_column='id_modulo', # Nombre de la columna en la BD
        blank=True,
        null=True
    )
    
    identificador_ra = models.CharField(
        max_length=10,
        blank=True,
        null=True
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'resultados_aprendizaje'

    # Devuelve el objeto como texto
    def __str__(self):
        return f"{self.identificador_ra} - {self.descripcion[:50]}"
