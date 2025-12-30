import pandas as pd
import io

from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import PersonasForm, CSVUploadForm
from .models import Personas


def gestionar_personas(request):

    form_manual = PersonasForm()
    form_csv = CSVUploadForm()

    if request.method == 'POST':

        # OPCIÓN A: Formulario Manual
        if 'btn_manual' in request.POST:
            form_manual = PersonasForm(request.POST)

            if form_manual.is_valid():
                form_manual.save()
                messages.success(request, "Persona guardada.")
                return redirect('gestionar_personas')

        # OPCIÓN B: Carga masiva por CSV
        elif 'btn_csv' in request.POST:
            form_csv = CSVUploadForm(request.POST, request.FILES)

            if form_csv.is_valid():
                archivo = request.FILES['archivo_csv']

                try:
                    data = archivo.read().decode('utf-8')
                    df = pd.read_csv(io.StringIO(data), sep=',')

                    for _, row in df.iterrows():
                        Personas.objects.update_or_create(
                            nif_nie_pasaporte=row['nif_nie_pasaporte'],
                            defaults={
                                'nombre': row['nombre'],
                                'apellidos': row['apellidos'],
                                'email': row.get('email', ''),
                                'telefono': row.get('telefono', '')
                            }
                        )

                    messages.success(request, "CSV importado correctamente.")

                except Exception as e:
                    messages.error(request, f"Error: {e}")

                return redirect('gestionar_personas')

    return render(request, 'personas/personas.html', {
        'form_manual': form_manual,
        'form_csv': form_csv,
        'personas': Personas.objects.all()
    })
