from django.db import models
from personas.models import Personas
from centros_educativos.models import CentrosEducativos


class CargosCentro(models.Model):
    id_cargo = models.AutoField(primary_key=True)

    id_centro = models.ForeignKey(
        CentrosEducativos,
        on_delete=models.DO_NOTHING,
        db_column="id_centro",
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

    tipo_cargo = models.CharField(max_length=12)

    class Meta:
        db_table = "cargos_centro"

    def __str__(self):
        """
        Representación en texto del cargo.
        """

        return (
            f"{self.tipo_cargo} | "
            f"Persona: {self.id_persona} | "
            f"Centro: {self.id_centro} | "
            f"Curso: {self.curso_academico}"
        )
