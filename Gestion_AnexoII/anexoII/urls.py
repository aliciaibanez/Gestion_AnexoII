from django.urls import path
from .views import seleccionar_anexo

urlpatterns = [
    path("", seleccionar_anexo, name="seleccionar_anexo"),
]
