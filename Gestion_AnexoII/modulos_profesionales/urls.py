from django.urls import path
# Importa la función path para definir rutas

from .views import gestionar_modulos
# Importa la vista principal de la app

urlpatterns = [
    path('', gestionar_modulos, name='gestionar_modulos'),
    # URL principal de la app
]
