from django.urls import path
from .views import principal

app_name = 'principal'

urlpatterns = [
    path('', principal, name='inicio'),
]