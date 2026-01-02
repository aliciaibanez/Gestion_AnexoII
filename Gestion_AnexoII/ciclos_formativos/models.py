from django.db import models


class CiclosFormativos(models.Model):
    id_ciclo = models.AutoField(primary_key=True)

    codigo_ciclo = models.CharField(unique=True, max_length=20, blank=True, null=True)

    nombre_ciclo = models.CharField(max_length=255)

    class Meta:
        db_table = "ciclos_formativos"

    def __str__(self):
        if self.codigo_ciclo:
            return f"{self.codigo_ciclo} - {self.nombre_ciclo}"
        return self.nombre_ciclo
