from django.urls import path
from .views import gestionar_alumnos

urlpatterns = [
    path('', gestionar_alumnos, name='gestionar_alumnos'),
]
