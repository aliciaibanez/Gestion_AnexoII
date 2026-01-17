from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('principal.urls')),
    path('admin/', admin.site.urls),
    path('personas/', include('personas.urls')),
    path('empresas/', include('empresas.urls')),
    path('centros/', include('centros_educativos.urls')),
    path('ciclos/', include('ciclos_formativos.urls')),
    path('modulos/', include('modulos_profesionales.urls')),
    path('resultados/', include('resultados_aprendizaje.urls')),
    path('tutores/', include('tutores_empresa.urls')),
    path('periodos/', include('periodos_formacion.urls')),
    path('alumnos/', include('alumnos.urls')),
    path('cargos-centro/', include('cargos_centro.urls')),
    path('planificacion/', include('planificacion_ra.urls')),
    path('anexoII/', include('anexoII.urls')),
]