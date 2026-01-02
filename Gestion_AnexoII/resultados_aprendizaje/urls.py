from django.urls import path
from .views import gestionar_resultados_aprendizaje

urlpatterns = [
    path('', gestionar_resultados_aprendizaje, name='gestionar_resultados_aprendizaje'),
]
