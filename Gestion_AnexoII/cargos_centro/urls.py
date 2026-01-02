from django.urls import path
from .views import gestionar_cargos_centro

urlpatterns = [
    path('', gestionar_cargos_centro, name='gestionar_cargos_centro'),
]
