import pandas as pd

import io

from django.shortcuts import render, redirect


from django.contrib import messages

from .forms import CentrosEducativosForm, CSVUploadForm

from .models import CentrosEducativos


def gestionar_centros(request):
    form_manual = CentrosEducativosForm()

    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = CentrosEducativosForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Centro educativo guardado.")
                return redirect("gestionar_centros")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8")
                    df = pd.read_csv(io.StringIO(data), sep=",")

                    for _, row in df.iterrows():
                        CentrosEducativos.objects.update_or_create(
                            codigo_centro=row["codigo_centro"],
                            defaults={
                                "denominacion": row["denominacion"],
                                "cif": row.get("cif", ""),
                                "email": row.get("email", ""),
                                "telefono": row.get("telefono", ""),
                            },
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_centros")

    return render(
        request,
        "centros_educativos/centros_educativos.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "centros": CentrosEducativos.objects.all(),
        },
    )
