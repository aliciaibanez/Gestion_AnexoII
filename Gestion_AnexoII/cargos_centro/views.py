import csv
import io

from django.shortcuts import render, redirect
from django.contrib import messages

from personas.models import Personas
from centros_educativos.models import CentrosEducativos
from .models import CargosCentro
from .forms import CargosCentroForm, CSVUploadForm


def gestionar_cargos_centro(request):
    """
    Vista para la gestión de cargos en centros educativos.
    Permite inserción manual y carga masiva por CSV.
    """

    form_manual = CargosCentroForm()
    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = CargosCentroForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Cargo de centro guardado.")
                return redirect("gestionar_cargos_centro")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8-sig")
                    reader = csv.DictReader(io.StringIO(data))

                    errores = []

                    for linea, fila in enumerate(reader, start=2):
                        try:
                            persona = Personas.objects.get(
                                nif_nie_pasaporte=fila["nif_nie_pasaporte"]
                            )
                            centro = CentrosEducativos.objects.get(
                                codigo_centro=fila["codigo_centro"]
                            )

                            CargosCentro.objects.update_or_create(
                                id_persona=persona,
                                id_centro=centro,
                                curso_academico=fila["curso_academico"],
                                defaults={"tipo_cargo": fila["tipo_cargo"]},
                            )

                        except Exception as e:
                            errores.append(f"Línea {linea}: {e}")

                    if errores:
                        messages.warning(
                            request, "CSV cargado con errores: " + " | ".join(errores)
                        )
                    else:
                        messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error al procesar el CSV: {e}")

                return redirect("gestionar_cargos_centro")

    return render(
        request,
        "cargos_centro/cargos_centro.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "cargos": CargosCentro.objects.all(),
        },
    )
