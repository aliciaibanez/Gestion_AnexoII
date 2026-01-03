from django.urls import path
from .views import gestionar_modulos

urlpatterns = [
    path("", gestionar_modulos, name="gestionar_modulos"),
]
