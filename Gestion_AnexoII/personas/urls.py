from django.urls import path
from .views import gestionar_personas, eliminar_persona, editar_persona

urlpatterns = [
    path('', gestionar_personas, name='gestionar_personas'),
    path('eliminar/<int:id>/', eliminar_persona, name='eliminar_persona'),
    path('editar/<int:id>/', editar_persona, name='editar_persona'),
]
