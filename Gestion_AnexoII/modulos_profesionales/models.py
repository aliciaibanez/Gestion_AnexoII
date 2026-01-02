from django.db import models
from ciclos_formativos.models import CiclosFormativos


class ModulosProfesionales(models.Model):
    id_modulo = models.AutoField(primary_key=True)

    id_ciclo = models.ForeignKey(
        CiclosFormativos,
        on_delete=models.DO_NOTHING,
        db_column="id_ciclo",
        blank=True,
        null=True,
    )

    codigo_modulo = models.CharField(max_length=20, blank=True, null=True)

    nombre_modulo = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        """
        Configuración adicional del modelo.
        """

        db_table = "modulos_profesionales"

    def __str__(self):
        return (
            f"Módulo: {self.codigo_modulo} | "
            f"{self.nombre_modulo} | "
            f"Ciclo: {self.id_ciclo}"
        )
