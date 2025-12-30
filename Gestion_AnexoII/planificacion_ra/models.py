from django.db import models
from periodos_formacion.models import PeriodosFormacion
from resultados_aprendizaje.models import ResultadosAprendizaje


class PlanificacionRa(models.Model):
    # Clave primaria
    id_planificacion = models.AutoField(primary_key=True)

    # Relación con el periodo de formación (Un periodo, muchos RA)
    id_periodo = models.ForeignKey(
        PeriodosFormacion,
        on_delete=models.DO_NOTHING,
        db_column='id_periodo',
        blank=True,
        null=True
    )

    # Relación con el RA (Un RA, muchos periodos)
    id_ra = models.ForeignKey(
        ResultadosAprendizaje,
        on_delete=models.DO_NOTHING,
        db_column='id_ra',
        blank=True,
        null=True
    )

    se_desarrolla_en_centro = models.BooleanField(
        default=False
    )

    se_desarrolla_en_empresa = models.BooleanField(
        default=False
    )

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'planificacion_ra'
        # Evita asignar el mismo RA dos veces al mismo periodo
        unique_together = (('id_periodo', 'id_ra'),)

    # Devuelve el objeto como texto
    def __str__(self):
        return f"{self.id_ra} - {self.id_periodo}"
