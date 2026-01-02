import pandas as pd

import io

from django.shortcuts import render, redirect

from django.contrib import messages

from .forms import ModulosProfesionalesForm, CSVUploadForm

from .models import ModulosProfesionales


def gestionar_modulos(request):
    form_manual = ModulosProfesionalesForm()

    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = ModulosProfesionalesForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()

                messages.success(request, "Módulo guardado correctamente.")

                return redirect("gestionar_modulos")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8")

                    df = pd.read_csv(io.StringIO(data), sep=",")

                    for _, row in df.iterrows():
                        ModulosProfesionales.objects.create(
                            id_ciclo_id=row["id_ciclo"],
                            codigo_modulo=row["codigo_modulo"],
                            nombre_modulo=row["nombre_modulo"],
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_modulos")

    return render(
        request,
        "modulos_profesionales/modulos.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "modulos": ModulosProfesionales.objects.all(),
        },
    )
