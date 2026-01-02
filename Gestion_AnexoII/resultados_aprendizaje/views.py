import csv
import io

from django.shortcuts import render, redirect
from django.contrib import messages
import pandas as pd

from modulos_profesionales.models import ModulosProfesionales
from .models import ResultadosAprendizaje
from .forms import ResultadosAprendizajeForm, CSVUploadForm


def gestionar_resultados_aprendizaje(request):
    form_manual = ResultadosAprendizajeForm()
    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = ResultadosAprendizajeForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Resultado de Aprendizaje guardado.")
                return redirect("gestionar_resultados_aprendizaje")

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
                            modulo = ModulosProfesionales.objects.get(
                                codigo_modulo=fila["codigo_modulo"]
                            )

                            ResultadosAprendizaje.objects.update_or_create(
                                id_modulo=modulo,
                                identificador_ra=fila["identificador_ra"],
                                defaults={"descripcion": fila.get("descripcion", "")},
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

                return redirect("gestionar_resultados_aprendizaje")

    return render(
        request,
        "resultados_aprendizaje/resultados.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "resultados": ResultadosAprendizaje.objects.all(),
        },
    )
