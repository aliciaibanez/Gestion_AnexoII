import pandas as pd
import io

from django.shortcuts import render, redirect

from django.contrib import messages

from .forms import EmpresasForm, CSVUploadForm

from .models import Empresas


def gestionar_empresas(request):
    form_manual = EmpresasForm()

    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = EmpresasForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()

                messages.success(request, "Empresa guardada.")

                return redirect("gestionar_empresas")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8")

                    df = pd.read_csv(io.StringIO(data), sep=",")

                    for _, row in df.iterrows():
                        Empresas.objects.update_or_create(
                            cif=row["cif"],
                            defaults={
                                "denominacion": row["denominacion"],
                                "direccion": row.get("direccion", ""),
                                "poblacion": row.get("poblacion", ""),
                                "email": row.get("email", ""),
                                "telefono": row.get("telefono", ""),
                            },
                        )

                    messages.success(
                        request, "CSV de empresas importado correctamente."
                    )

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_empresas")

    return render(
        request,
        "empresas/empresas.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "empresas": Empresas.objects.all(),
        },
    )
