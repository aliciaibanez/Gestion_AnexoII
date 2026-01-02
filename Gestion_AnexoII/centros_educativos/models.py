from django.db import models


class CentrosEducativos(models.Model):
    id_centro = models.AutoField(primary_key=True)

    codigo_centro = models.CharField(unique=True, max_length=20)

    denominacion = models.CharField(max_length=255)

    cif = models.CharField(max_length=20, blank=True, null=True)

    email = models.CharField(max_length=150, blank=True, null=True)

    telefono = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        db_table = "centros_educativos"

    def __str__(self):
        return (
            f"Código: {self.codigo_centro} | "
            f"{self.denominacion} | "
            f"CIF: {self.cif} | "
            f"{self.email} | "
            f"{self.telefono}"
        )
