from django.db import models
from periodos_formacion.models import PeriodosFormacion
from resultados_aprendizaje.models import ResultadosAprendizaje


class PlanificacionRa(models.Model):
    id_planificacion = models.AutoField(primary_key=True)

    id_periodo = models.ForeignKey(
        PeriodosFormacion,
        on_delete=models.DO_NOTHING,
        db_column="id_periodo",
        blank=True,
        null=True,
    )

    id_ra = models.ForeignKey(
        ResultadosAprendizaje,
        on_delete=models.DO_NOTHING,
        db_column="id_ra",
        blank=True,
        null=True,
    )

    se_desarrolla_en_centro = models.BooleanField(default=False)

    se_desarrolla_en_empresa = models.BooleanField(default=False)

    class Meta:
        db_table = "planificacion_ra"

        unique_together = (("id_periodo", "id_ra"),)

    def __str__(self):
        return (
            f"Periodo: {self.id_periodo} | "
            f"RA: {self.id_ra} | "
            f"Centro: {self.se_desarrolla_en_centro} | "
            f"Empresa: {self.se_desarrolla_en_empresa}"
        )
