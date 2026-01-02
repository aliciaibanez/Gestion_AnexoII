from django.db import models
from alumnos.models import Alumnos
from tutores_empresa.models import TutoresEmpresa
from cargos_centro.models import CargosCentro


class PeriodosFormacion(models.Model):
    id_periodo = models.AutoField(primary_key=True)

    id_persona_alumno = models.ForeignKey(
        Alumnos,
        on_delete=models.DO_NOTHING,
        db_column="id_persona_alumno",
        blank=True,
        null=True,
    )

    id_tutor_empresa = models.ForeignKey(
        TutoresEmpresa,
        on_delete=models.DO_NOTHING,
        db_column="id_tutor_empresa",
        blank=True,
        null=True,
    )

    id_tutor_centro = models.ForeignKey(
        CargosCentro,
        on_delete=models.DO_NOTHING,
        db_column="id_tutor_centro",
        blank=True,
        null=True,
    )

    curso_academico = models.CharField(max_length=10, blank=True, null=True)

    fecha_inicio = models.DateField(blank=True, null=True)

    fecha_fin = models.DateField(blank=True, null=True)

    horas_totales = models.IntegerField(blank=True, null=True)

    exencion_parcial = models.BooleanField(default=False)

    regimen = models.CharField(max_length=3, blank=True, null=True)

    class Meta:
        db_table = "periodos_formacion"

    def __str__(self):
        return (
            f"Alumno: {self.id_persona_alumno} | "
            f"Tutor Empresa: {self.id_tutor_empresa} | "
            f"Tutor Centro: {self.id_tutor_centro} | "
            f"Curso: {self.curso_academico} | "
            f"Horas: {self.horas_totales} | "
            f"Régimen: {self.regimen}"
        )
