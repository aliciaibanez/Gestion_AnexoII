from django.db import models
from personas.models import Personas


class Alumnos(models.Model):
    id_persona = models.OneToOneField(
        Personas, on_delete=models.DO_NOTHING, primary_key=True, db_column="id_persona"
    )

    nuss = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        db_table = "alumnos"

    def __str__(self):
        return f"Alumno: {self.id_persona} | " f"NUSS: {self.nuss}"
