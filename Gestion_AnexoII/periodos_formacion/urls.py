from django.urls import path
from .views import gestionar_periodos

urlpatterns = [
    path('', gestionar_periodos, name='gestionar_periodos'),
]
