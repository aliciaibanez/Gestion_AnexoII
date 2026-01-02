"""
Vista encargada de generar el Anexo II (Plan de Formación)
a partir de una plantilla DOCX usando docxtpl.

Se apoya en:
- Personas
- Alumnos
- PeriodosFormacion
- CentrosEducativos
- CargosCentro
- Empresas
- TutoresEmpresa
- PlanificacionRA
- ResultadosAprendizaje
"""

from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import os

from docxtpl import DocxTemplate

from alumnos.models import Alumnos
from periodos_formacion.models import PeriodosFormacion
from planificacion_ra.models import PlanificacionRa


def seleccionar_anexo(request):
    """
    Permite seleccionar un alumno y su periodo de formación
    y genera el documento Anexo II rellenando la plantilla DOCX.
    """

    # Listados para el formulario de selección
    alumnos = Alumnos.objects.all()
    periodos = PeriodosFormacion.objects.all()

    if request.method == 'POST':

        # =========================
        # 1. DATOS SELECCIONADOS
        # =========================
        alumno_id = request.POST.get('alumno')
        periodo_id = request.POST.get('periodo')

        periodo = PeriodosFormacion.objects.get(id_periodo=periodo_id)
        alumno_rel = periodo.id_persona_alumno       # Tabla alumnos
        alumno = alumno_rel.id_persona                # Tabla personas

        tutor_centro = periodo.id_tutor_centro
        centro = tutor_centro.id_centro

        tutor_empresa = periodo.id_tutor_empresa
        empresa = tutor_empresa.id_empresa

        persona_tutor_empresa = tutor_empresa.id_persona
        persona_tutor_centro = tutor_centro.id_persona

        # =========================
        # 2. PLANIFICACIÓN DE RA
        # =========================
        planificaciones = PlanificacionRa.objects.filter(
            id_periodo=periodo
        ).select_related(
            'id_ra',
            'id_ra__id_modulo'
        )

        planificacion = {}

        for p in planificaciones:
            modulo = p.id_ra.id_modulo

            if modulo.id_modulo not in planificacion:
                planificacion[modulo.id_modulo] = {
                    'modulo': modulo.nombre_modulo,
                    'codigo': modulo.codigo_modulo,
                    'ras': []
                }

            planificacion[modulo.id_modulo]['ras'].append({
                'id': p.id_ra.identificador_ra,
                'desc': p.id_ra.descripcion,
                'centro': bool(p.se_desarrolla_en_centro),
                'empresa': bool(p.se_desarrolla_en_empresa)
            })

        planificacion_lista = list(planificacion.values())

        # =========================
        # 3. CARGA DE LA PLANTILLA
        # =========================
        ruta_plantilla = os.path.join(
            settings.MEDIA_ROOT,
            'plantillas',
            'plantilla_anexoII.docx'
        )

        doc = DocxTemplate(ruta_plantilla)

        # =========================
        # 4. CONTEXTO DEL DOCUMENTO
        # =========================
        context = {

            # -------- CURSO / RÉGIMEN --------
            'curso_academico': periodo.curso_academico,
            'régimen': periodo.regimen,

            # -------- CICLO FORMATIVO --------
            'nombre_ciclo': periodo.id_tutor_centro.id_centro.denominacion,
            'codigo_ciclo': periodo.id_tutor_centro.id_centro.codigo_centro,

            # -------- CENTRO EDUCATIVO --------
            'ctr_denominacion': centro.denominacion,
            'ctr_codigo_centro': centro.codigo_centro,
            'ctr_cif': centro.cif,
            'ctr_email': centro.email,
            'ctr_tel': centro.telefono,

            # -------- DIRECTOR DEL CENTRO --------
            'nom_dir_ctr': persona_tutor_centro.nombre,
            'ape_dir_ctr': persona_tutor_centro.apellidos,
            'dni_dir_ctr': persona_tutor_centro.nif_nie_pasaporte,
            'email_dir_crt': persona_tutor_centro.email,
            'tel_dir_ctr': persona_tutor_centro.telefono,

            # -------- TUTOR DEL CENTRO --------
            'nom_tut_ctr': persona_tutor_centro.nombre,
            'ape_tut_ctr': persona_tutor_centro.apellidos,
            'email_tut_ctr': persona_tutor_centro.email,

            # -------- ALUMNO --------
            'nom_alumno': alumno.nombre,
            'ape_alumno': alumno.apellidos,
            'nif_alumno': alumno.nif_nie_pasaporte,
            'email_alumno': alumno.email,
            'tel_alumno': alumno.telefono,
            'nuss_alumno': alumno_rel.nuss,

            # -------- EXENCIÓN --------
            'exencion_parcial': bool(periodo.exencion_parcial),
            'horas_exencion': periodo.horas_totales if periodo.exencion_parcial else '',

            # -------- EMPRESA --------
            'nom_empresa': empresa.denominacion,
            'cif_empresa': empresa.cif,
            'dir_empresa': empresa.direccion,
            'poblacion_empresa': empresa.poblacion,
            'email_empresa': empresa.email,
            'telefono_empresa': empresa.telefono,

            # -------- TUTOR EMPRESA --------
            'nom_comp_tutor_empresa': f"{persona_tutor_empresa.nombre} {persona_tutor_empresa.apellidos}",
            'email_tutor_empresa': persona_tutor_empresa.email,
            'dni_tutor_empresa': persona_tutor_empresa.nif_nie_pasaporte,

            # -------- PERIODO --------
            'fecha_inicio': periodo.fecha_inicio,
            'fecha_fin': periodo.fecha_fin,
            'horas': periodo.horas_totales,
            'horas_totales': periodo.horas_totales,
            'horario': '',
            'medidas_apoyo': '',

            # -------- PLANIFICACIÓN RA --------
            'planificacion': planificacion_lista,
        }

        # =========================
        # 5. RENDER Y DESCARGA
        # =========================
        doc.render(context)

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        response['Content-Disposition'] = 'attachment; filename=AnexoII.docx'

        doc.save(response)
        return response

    # =========================
    # GET: FORMULARIO SELECCIÓN
    # =========================
    return render(request, 'anexoII/seleccionar.html', {
        'alumnos': alumnos,
        'periodos': periodos
    })
