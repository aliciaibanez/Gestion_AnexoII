from django.db import models

class CentrosEducativos(models.Model):
    id_centro = models.AutoField(primary_key=True)
    codigo_centro = models.CharField(unique=True, max_length=20)
    denominacion = models.CharField(max_length=255)
    cif = models.CharField(max_length=20, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'centros_educativos'


    # Devuelve el objeto como texto
    def __str__(self):
        return self.denominacion
