
# ARTICULO DE SUSTENTACION TECNICA

## Integracion modular y optimizacion de algoritmos
## en Python para aplicaciones de ingenieria electronica

**Autor:** Julian Andres Clavijo Castro

**Curso:** Lenguajes Interpretados

**Codigo:** 202037696

**Grupo:** 63

## 1. Resumen

El presente trabajo integra los desarrollos realizados
durante las actividades del curso Lenguajes Interpretados,
utilizando Python como herramienta para representar,
procesar y consultar informacion de aplicaciones de
ingenieria electronica. Se organizaron tres modulos
correspondientes al control de un banco de baterias,
la consulta de registros de un controlador solar Phocos
MPPT y la optimizacion de un algoritmo de posicionamiento
de servomotores. Ademas, se analizaron los resultados
de rendimiento obtenidos en la Tarea 4, donde se alcanzo
una mejora temporal del 92.87 % mediante la reduccion
de operaciones innecesarias y la aplicacion de buenas
practicas de programacion.

**Palabras clave:** Python, GitHub, PEP 8, optimizacion,
control industrial, servomotores.

## 2. Introduccion

La programacion es una herramienta importante en la
ingenieria electronica, debido a que permite representar
procesos de control, organizar informacion tecnica y
automatizar tareas de procesamiento.

Durante el desarrollo del curso se trabajaron diferentes
escenarios relacionados con sistemas electronicos.
En la Tarea 2 se desarrollo la logica de proteccion de
un banco de baterias de 24 V mediante lecturas simuladas
del sensor INA219. En la Tarea 3 se organizaron los
registros de un controlador solar Phocos MPPT mediante
diccionarios anidados. Finalmente, en la Tarea 4 se
optimizo un algoritmo encargado de procesar angulos
de servomotores en brazos roboticos.

El objetivo de esta actividad final es consolidar estos
desarrollos en un repositorio de GitHub, mejorar la
organizacion del codigo mediante el estandar PEP 8 y
analizar la eficiencia computacional de las soluciones.

## 3. Metodologia

El trabajo se desarrollo mediante la metodologia de
Aprendizaje Basado en Retos (ABR), utilizando Python,
Google Colab y GitHub.

Inicialmente se recuperaron y organizaron los desarrollos
de las actividades anteriores. Posteriormente, se
estructuraron los programas en modulos independientes
para facilitar su comprension, mantenimiento y consulta.

Se utilizaron diccionarios para organizar los registros
del controlador Phocos, estructuras condicionales para
evaluar los estados del banco de baterias y funciones
para procesar las lecturas de los servomotores.

La integracion se realizo mediante un repositorio publico
en GitHub denominado 202037696_Grupo63. Se organizaron
los archivos por carpetas y se registraron los cambios
mediante commits.

Para la optimizacion del algoritmo de servomotores se
reemplazaron conversiones innecesarias de numeros a
cadenas de texto por conversiones directas mediante
int() y comprension de listas.

Finalmente, se compararon los tiempos de ejecucion
registrados en Google Colab para evaluar el rendimiento
de la solucion optimizada.

## 4. Resultados y discusion

La integracion permitio organizar tres desarrollos
independientes en una estructura modular de Python.

En la Tarea 2 se implemento una simulacion de proteccion
para un banco de baterias de 24 V, considerando los
umbrales de tension establecidos en la guia academica.

En la Tarea 3 se estructuraron los registros del
controlador Phocos MPPT utilizando diccionarios
anidados, conservando las direcciones 0x10, 0x11 y 0x15.

En la Tarea 4 se evaluo el procesamiento de 16.000
lecturas de angulos de servomotores. Los resultados
obtenidos fueron los siguientes:

| Indicador | Original | Optimizado |
|---|---:|---:|
| Tiempo de ejecucion | 8.539365 ms | 0.609021 ms |
| Lecturas procesadas | 16.000 | 16.000 |

La reduccion del tiempo de ejecucion fue del 92.87 %.
Esto demuestra que eliminar operaciones innecesarias
puede mejorar significativamente el rendimiento
computacional sin modificar los resultados funcionales
del algoritmo evaluado.

La aplicacion de PEP 8 tambien contribuyo a mejorar
la organizacion, indentacion y legibilidad del codigo.

Es importante aclarar que la medicion de rendimiento
corresponde al algoritmo de servomotores y no a los
otros dos modulos.

## 5. Conclusiones

La integracion de los desarrollos permitio organizar
diferentes soluciones de ingenieria electronica mediante
una estructura modular en Python.

La aplicacion de buenas practicas de programacion
facilito la lectura, comprension y mantenimiento
del codigo.

La optimizacion del algoritmo de servomotores permitio
reducir el tiempo de ejecucion en un 92.87 %, conservando
el procesamiento de las 16.000 lecturas.

GitHub facilito el almacenamiento, organizacion y
seguimiento de los cambios realizados en el proyecto.

## 6. Reflexion bajo el marco DUA

La organizacion modular del software facilita su
comprension mediante nombres descriptivos, funciones
independientes y estructuras de datos organizadas.
Ademas, el uso de parametros y registros identificables
permite adaptar los valores de funcionamiento segun
las necesidades de cada aplicacion. Esto favorece que
personas con diferentes niveles de experiencia puedan
comprender y utilizar las soluciones desarrolladas,
promoviendo la accesibilidad y flexibilidad en los
procesos de ingenieria.
