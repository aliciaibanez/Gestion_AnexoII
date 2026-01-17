from django.shortcuts import render

def principal(request):
    return render(request, "principal/pagina_principal.html", {
        "texto_bienvenida": "Bienvenido/a a la aplicación. Seleccione una opción para continuar."
    })
