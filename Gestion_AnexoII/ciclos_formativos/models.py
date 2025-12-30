from django.db import models

class CiclosFormativos(models.Model):
    id_ciclo = models.AutoField(primary_key=True)
    codigo_ciclo = models.CharField(unique=True, max_length=20, blank=True, null=True)
    nombre_ciclo = models.CharField(max_length=255)

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'ciclos_formativos'

    # Devuelve el objeto como texto
    def __str__(self):
        return self.nombre_ciclo
