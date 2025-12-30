from django.db import models
from ciclos_formativos.models import CiclosFormativos


class ModulosProfesionales(models.Model):
    id_modulo = models.AutoField(primary_key=True) # Clave primaria
    
    # Relación muchos a uno con CiclosFormativos (Un ciclo, varios módulos)
    id_ciclo = models.ForeignKey(
        CiclosFormativos, # Relación
        on_delete=models.DO_NOTHING,
        db_column='id_ciclo',
        blank=True,
        null=True
    )

    codigo_modulo = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    nombre_modulo = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )


    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'modulos_profesionales'


    # Devuelve el objeto como texto
    def __str__(self):
        return f"{self.codigo_modulo} - {self.nombre_modulo}"
