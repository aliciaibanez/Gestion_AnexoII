import csv
import io
from django.shortcuts import render, redirect
from django.contrib import messages
from personas.models import Personas
from .models import Alumnos
from .forms import AlumnosForm, CSVUploadForm


def gestionar_alumnos(request):
    form_manual = AlumnosForm()
    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = AlumnosForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Alumno creado correctamente.")
                return redirect("gestionar_alumnos")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8-sig")
                    reader = csv.DictReader(io.StringIO(data))

                    errores = []

                    for linea, fila in enumerate(reader, start=2):
                        nif = fila.get("nif_nie_pasaporte")
                        nuss = fila.get("nuss")

                        try:
                            persona = Personas.objects.get(nif_nie_pasaporte=nif)

                            Alumnos.objects.update_or_create(
                                id_persona=persona, defaults={"nuss": nuss}
                            )

                        except Personas.DoesNotExist:
                            errores.append(
                                f"Línea {linea}: Persona con NIF {nif} no existe"
                            )

                    if errores:
                        messages.warning(
                            request, "CSV cargado con errores: " + " | ".join(errores)
                        )
                    else:
                        messages.success(
                            request, "CSV de alumnos importado correctamente."
                        )

                except Exception as e:
                    messages.error(request, f"Error al procesar el CSV: {e}")

                return redirect("gestionar_alumnos")

    return render(
        request,
        "alumnos/alumnos.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "alumnos": Alumnos.objects.all(),
        },
    )
