from django.db import models
from empresas.models import Empresas
from personas.models import Personas


class TutoresEmpresa(models.Model):
    id_tutor_empresa = models.AutoField(primary_key=True)

    id_empresa = models.ForeignKey(
        Empresas,
        on_delete=models.DO_NOTHING,
        db_column="id_empresa",
        blank=True,
        null=True,
    )

    id_persona = models.ForeignKey(
        Personas,
        on_delete=models.DO_NOTHING,
        db_column="id_persona",
        blank=True,
        null=True,
    )

    curso_academico = models.CharField(max_length=10)

    class Meta:
        db_table = "tutores_empresa"

    def __str__(self):
        return (
            f"Persona: {self.id_persona} | "
            f"Empresa: {self.id_empresa} | "
            f"Curso: {self.curso_academico}"
        )
