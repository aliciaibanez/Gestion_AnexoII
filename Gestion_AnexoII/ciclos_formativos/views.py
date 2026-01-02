import pandas as pd
import io

from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import CiclosFormativosForm, CSVUploadForm
from .models import CiclosFormativos


def gestionar_ciclos(request):
    """
    Vista para la gestión de ciclos formativos.
    Permite inserción manual, carga por CSV y listado de ciclos.
    """

    form_manual = CiclosFormativosForm()
    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = CiclosFormativosForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Ciclo formativo guardado.")
                return redirect("gestionar_ciclos")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8")
                    df = pd.read_csv(io.StringIO(data), sep=",")
                    df.columns = df.columns.str.strip()

                    for _, row in df.iterrows():
                        CiclosFormativos.objects.update_or_create(
                            codigo_ciclo=row.get("codigo_ciclo"),
                            defaults={"nombre_ciclo": row["nombre_ciclo"]},
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_ciclos")

    return render(
        request,
        "ciclos_formativos/ciclos_formativos.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "ciclos": CiclosFormativos.objects.all(),
        },
    )
