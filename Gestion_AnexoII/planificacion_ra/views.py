from django.shortcuts import render, redirect
from django.contrib import messages

from .models import PlanificacionRa
from .forms import PlanificacionRaForm


def gestionar_planificacion_ra(request):
    form = PlanificacionRaForm()

    if request.method == "POST":
        form = PlanificacionRaForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Planificación guardada correctamente.")
            return redirect("gestionar_planificacion_ra")

    return render(
        request,
        "planificacion_ra/planificacion.html",
        {"form": form, "planificaciones": PlanificacionRa.objects.all()},
    )
