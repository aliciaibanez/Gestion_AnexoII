# Importamos la excepción IntegrityError de Django.
# Se usa para capturar errores de integridad de la base de datos
# (por ejemplo, intentar borrar una persona que está relacionada con otras tablas).
from django.db import IntegrityError

# Librerías necesarias para la lectura y procesamiento de archivos CSV
import pandas as pd
import io

# Funciones auxiliares de Django para vistas
from django.shortcuts import render, redirect, get_object_or_404

# Sistema de mensajes para mostrar avisos al usuario
from django.contrib import messages

# Formularios de la app
from .forms import PersonasForm, CSVUploadForm

# Modelo Personas
from .models import Personas


def gestionar_personas(request):
    """
    Vista principal de gestión de personas.

    Permite:
    - Insertar una persona manualmente mediante formulario.
    - Insertar múltiples personas mediante un archivo CSV.
    - Mostrar el listado de personas registradas.
    """

    # Formularios vacíos por defecto
    form_manual = PersonasForm()
    form_csv = CSVUploadForm()

    # Si se envía el formulario
    if request.method == "POST":
        # --- INSERCIÓN MANUAL ---
        # Se comprueba si se ha pulsado el botón de alta manual
        if "btn_manual" in request.POST:
            form_manual = PersonasForm(request.POST)

            # Validación del formulario
            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Persona guardada.")
                return redirect("gestionar_personas")

        # --- INSERCIÓN MEDIANTE CSV ---
        # Se comprueba si se ha pulsado el botón de carga CSV
        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    # Lectura del archivo CSV como texto
                    data = archivo.read().decode("utf-8")

                    # Conversión del CSV a un DataFrame de pandas
                    df = pd.read_csv(io.StringIO(data), sep=",")

                    # Recorremos cada fila del CSV
                    for _, row in df.iterrows():
                        # Se crea o actualiza la persona según su NIF/NIE/Pasaporte
                        Personas.objects.update_or_create(
                            nif_nie_pasaporte=row["nif_nie_pasaporte"],
                            defaults={
                                "nombre": row["nombre"],
                                "apellidos": row["apellidos"],
                                "email": row.get("email", ""),
                                "telefono": row.get("telefono", ""),
                            },
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    # Captura de cualquier error durante la carga del CSV
                    messages.error(request, f"Error: {e}")

                # Recarga de la página tras procesar el CSV
                return redirect("gestionar_personas")

    # Renderizado de la plantilla con los formularios y el listado de personas
    return render(
        request,
        "personas/personas.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "personas": Personas.objects.all(),
        },
    )


def eliminar_persona(request, id):
    """
    Vista para eliminar una persona concreta.

    - Muestra una pantalla de confirmación (GET).
    - Elimina la persona si se confirma (POST).
    - Controla errores de integridad si la persona está relacionada
      con otros modelos (alumnos, cargos, etc.).
    """

    # Se obtiene la persona por su clave primaria
    persona = get_object_or_404(Personas, pk=id)

    # Si se confirma la eliminación
    if request.method == "POST":
        try:
            # Intento de borrado
            persona.delete()
            messages.success(request, "Persona eliminada correctamente.")

        except IntegrityError:
            # Si la persona está relacionada con otros registros,
            # la base de datos impide el borrado
            messages.error(
                request,
                "No se puede eliminar la persona porque está asociada a un alumno u otros datos.",
            )

        # Tras intentar borrar (o fallar), se vuelve al listado
        return redirect("gestionar_personas")

    # Si es una petición GET, se muestra la página de confirmación
    return render(request, "personas/confirmar_eliminar.html", {"persona": persona})


def editar_persona(request, id):
    """
    Vista para editar una persona existente.
    Muestra el formulario con los datos actuales y guarda los cambios.
    """

    persona = get_object_or_404(Personas, pk=id)

    if request.method == "POST":
        form = PersonasForm(request.POST, instance=persona)
        if form.is_valid():
            form.save()
            messages.success(request, "Persona actualizada correctamente.")
            return redirect("gestionar_personas")
    else:
        # Formulario precargado con los datos actuales
        form = PersonasForm(instance=persona)

    return render(
        request,
        "personas/editar_persona.html",
        {
            "form": form,
            "persona": persona,
        },
    )
