from django.db import models
from personas.models import Personas
from empresas.models import Empresas


class TutoresEmpresa(models.Model):
    id_tutor_empresa = models.AutoField(primary_key=True)

    # Una empresa puede tener varios tutores en distintos cursos académicos
    id_empresa = models.ForeignKey(
        Empresas,
        on_delete=models.DO_NOTHING,
        db_column='id_empresa',
        blank=True,
        null=True
    )
     # Una persona puede ser tutor en distintos cursos académicos o empresas
    id_persona = models.ForeignKey(
        Personas,
        on_delete=models.DO_NOTHING,
        db_column='id_persona',
        blank=True,
        null=True
    )

    # Curso académico en el que la persona es tutor de la empresa
    curso_academico = models.CharField(max_length=10)


    # Nombre de la tabla en la base de datos
    class Meta:
        db_table = 'tutores_empresa'

    # Devuelve el objeto como texto
    def __str__(self):
        return f"Tutor Empresa - {self.id_persona} ({self.curso_academico})"
