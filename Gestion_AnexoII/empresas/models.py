from django.db import models


class Empresas(models.Model):
    id_empresa = models.AutoField(primary_key=True)

    cif = models.CharField(unique=True, max_length=20)

    denominacion = models.CharField(max_length=255)

    direccion = models.CharField(max_length=255, blank=True, null=True)

    poblacion = models.CharField(max_length=100, blank=True, null=True)

    email = models.CharField(max_length=150, blank=True, null=True)

    telefono = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        db_table = "empresas"

    def __str__(self):
        return (
            f"CIF: {self.cif} | "
            f"{self.denominacion} | "
            f"{self.direccion} | "
            f"{self.poblacion} | "
            f"{self.email} | "
            f"{self.telefono}"
        )
