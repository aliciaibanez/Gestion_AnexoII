import pandas as pd

import io

from django.shortcuts import render, redirect

from django.contrib import messages

from .forms import TutoresEmpresaForm, CSVUploadForm

from .models import TutoresEmpresa


def gestionar_tutores_empresa(request):
    form_manual = TutoresEmpresaForm()

    form_csv = CSVUploadForm()

    if request.method == "POST":
        if "btn_manual" in request.POST:
            form_manual = TutoresEmpresaForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Tutor de empresa guardado.")
                return redirect("gestionar_tutores_empresa")

        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    data = archivo.read().decode("utf-8")
                    df = pd.read_csv(io.StringIO(data), sep=",")

                    for _, row in df.iterrows():
                        TutoresEmpresa.objects.create(
                            id_empresa_id=row["id_empresa"],
                            id_persona_id=row["id_persona"],
                            curso_academico=row["curso_academico"],
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_tutores_empresa")

    return render(
        request,
        "tutores_empresa/tutores.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "tutores": TutoresEmpresa.objects.all(),
        },
    )
