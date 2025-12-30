from django.urls import path
from .views import gestionar_personas

urlpatterns = [
    path('', gestionar_personas, name='gestionar_personas'),
]