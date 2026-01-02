from django.urls import path
# Importa la función path para definir rutas

from .views import gestionar_tutores_empresa
# Importa la vista principal de la app

urlpatterns = [
    path('', gestionar_tutores_empresa, name='gestionar_tutores_empresa'),
]
