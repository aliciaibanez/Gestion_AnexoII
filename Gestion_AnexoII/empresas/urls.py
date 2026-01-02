from django.urls import path
from .views import gestionar_empresas

urlpatterns = [
    path('', gestionar_empresas, name='gestionar_empresas'),
]