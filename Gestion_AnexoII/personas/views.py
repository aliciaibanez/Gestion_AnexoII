import pandas as pd
import io

from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import PersonasForm, CSVUploadForm
from .models import Personas

"""'''
Vista de referencia para el resto de vistas del proyecto
"""


def gestionar_personas(request):
    """
    Vista para gestionar personas.
    Permite:
    - Inserción manual mediante formulario
    - Inserción mediante archivo CSV de varias personas
    - Muestra la lista de las personas registradas
    """

    form_manual = PersonasForm()  # Formulario para inserción manual
    form_csv = CSVUploadForm()  # Formulario para subir el archivo CSV

    if request.method == "POST":
        # OPCIÓN A: Inserción directa mediante formulario
        if "btn_manual" in request.POST:
            form_manual = PersonasForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Persona guardada.")
                return redirect("gestionar_personas")

        # OPCIÓN B: Inserción mediante CSV
        elif "btn_csv" in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES["archivo_csv"]

                try:
                    # Se lee el archivo CSV y se convierte a texto
                    data = archivo.read().decode("utf-8")

                    # Pandas lee el CSV y lo convierte en una tabla (DataFrame)
                    df = pd.read_csv(io.StringIO(data), sep=",")

                    # Itera por cada fila del DataFrame y crea/actualiza la persona
                    for _, row in df.iterrows():
                        Personas.objects.update_or_create(
                            nif_nie_pasaporte=row["nif_nie_pasaporte"],
                            defaults={
                                "nombre": row["nombre"],
                                "apellidos": row["apellidos"],
                                "email": row.get("email", ""),
                                "telefono": row.get("telefono", ""),
                            },
                        )

                    messages.success(
                        request, "CSV importado correctamente."
                    )  # Mensaje OK

                except Exception as e:
                    # Si hay un error, muestra el mensaje
                    messages.error(request, f"Error: {e}")

                return redirect("gestionar_personas")  # Recarga la página tras el CSV

    # Muestra la plantilla con los formularios y la lista de personas
    return render(
        request,
        "personas/personas.html",
        {
            "form_manual": form_manual,
            "form_csv": form_csv,
            "personas": Personas.objects.all(),
        },
    )
