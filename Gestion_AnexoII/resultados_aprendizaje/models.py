from django.db import models
from modulos_profesionales.models import ModulosProfesionales


class ResultadosAprendizaje(models.Model):
    id_ra = models.AutoField(primary_key=True)

    id_modulo = models.ForeignKey(
        ModulosProfesionales,
        on_delete=models.DO_NOTHING,
        db_column="id_modulo",
        blank=True,
        null=True,
    )

    identificador_ra = models.CharField(max_length=10, blank=True, null=True)

    descripcion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "resultados_aprendizaje"

    def __str__(self):
        return (
            f"RA: {self.identificador_ra} | "
            f"Módulo: {self.id_modulo} | "
            f"{self.descripcion}"
        )
