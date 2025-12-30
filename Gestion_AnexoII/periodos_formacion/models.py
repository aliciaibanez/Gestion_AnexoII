from django.db import models
from alumnos.models import Alumnos
from tutores_empresa.models import TutoresEmpresa
from cargos_centro.models import CargosCentro


class PeriodosFormacion(models.Model):
    # Clave primaria
    id_periodo = models.AutoField(primary_key=True)

    # Un alumno es una persona (uno a uno (tabla alumnos))
    id_persona_alumno = models.ForeignKey(
        Alumnos,
        on_delete=models.DO_NOTHING,
        db_column='id_persona_alumno',
        blank=True,
        null=True
    )

    # Relación con el tutor de empresa (Muchos alumnos, un tutor)
    id_tutor_empresa = models.ForeignKey(
        TutoresEmpresa,
        on_delete=models.DO_NOTHING,
        db_column='id_tutor_empresa',
        blank=True,
        null=True
    )

    # Relación con el tutor del centro (Muchos alumnos, un tutor)
    id_tutor_centro = models.ForeignKey(
        CargosCentro,
        on_delete=models.DO_NOTHING,
        db_column='id_tutor_centro',
        blank=True,
        null=True
    )

    # Curso académico del periodo de formación
    curso_academico = models.CharField(
        max_length=10,
        blank=True,
        null=True
    )

    fecha_inicio = models.DateField(
        blank=True,
        null=True
    )

    fecha_fin = models.DateField(
        blank=True,
        null=True
    )

    horas_totales = models.IntegerField(
        blank=True,
        null=True
    )
    
    exencion_parcial = models.BooleanField(
        default=False
    )

    regimen = models.CharField(
        max_length=3,
        blank=True,
        null=True
    )

    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'periodos_formacion'


    # Devuelve el objeto como texto
    def __str__(self):
        return f"Periodo {self.curso_academico} - {self.id_persona_alumno}"
