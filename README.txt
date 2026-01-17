Instalar pandas → pip install pandas
Instalar docxtpl → pip install docxtpl
Orden de carga de los CSV y de la inserción mediante formulario:
Tablas de carga directa: No dependen de ninguna otra
1 personas
2 centros_educativos
3 empresas
4 ciclos_formativos
Tablas de carga indirecta: Dependen de las anteriores.
5 alumnos (depende de personas)
6 cargos_centro (depende de centros_educativos y de personas)
7 tutores_empresa (depende de empresas y de personas)
8 modulos_profesionales (depende de ciclos_formativos)
9 resultados_aprendizaje (depende de modulos_profesionales)
Resto de tablas: Se rellenan solo con formularios ya que mezclan muchas relaciones
10 periodos_formacion
11 planificacion_ra

El validador de DNI se implantó al final del proceso de creación del proyecto por lo que, únicamente el DNI 12345678Z, es correcto. El resto son incorrectos.
La carga masiva de datos a través de .CSV no comprueba que los DNI sean válidos.

