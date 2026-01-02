from django.urls import path
from .views import gestionar_centros

urlpatterns = [
    path('', gestionar_centros, name='gestionar_centros'),
]