from django.urls import path
from .views import gestionar_ciclos

urlpatterns = [
    path('', gestionar_ciclos, name='gestionar_ciclos'),
]
