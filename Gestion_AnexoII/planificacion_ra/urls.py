from django.urls import path
from .views import gestionar_planificacion_ra

urlpatterns = [
    path('', gestionar_planificacion_ra, name='gestionar_planificacion_ra'),
]
