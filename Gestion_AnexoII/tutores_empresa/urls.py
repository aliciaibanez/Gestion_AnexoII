from django.urls import path
from .views import gestionar_tutores_empresa

urlpatterns = [
    path("", gestionar_tutores_empresa, name="gestionar_tutores_empresa"),
]
