from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import PeriodosFormacionForm
from .models import PeriodosFormacion


def gestionar_periodos(request):
    form = PeriodosFormacionForm()

    if request.method == "POST":
        form = PeriodosFormacionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Periodo de formación creado.")
            return redirect("gestionar_periodos")

    return render(
        request,
        "periodos_formacion/periodos.html",
        {"form": form, "periodos": PeriodosFormacion.objects.all()},
    )
