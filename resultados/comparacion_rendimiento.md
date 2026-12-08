
# Comparacion de rendimiento computacional

## Escenario 5: Control de servomotores

Se compararon dos versiones del algoritmo encargado
de procesar 16.000 lecturas de angulos.

| Indicador | Original | Optimizado |
|---|---:|---:|
| Tiempo de ejecucion | 6.893762 ms | 0.576295 ms |
| Lecturas procesadas | 16000 | 16000 |

**Mejora obtenida: 91.64 %**

## Metodologia de medicion

Se utilizaron cinco repeticiones de diez ejecuciones
para cada version del algoritmo. Se selecciono el
menor tiempo promedio registrado.

La version original utiliza conversion de numero
a texto, posteriormente a decimal y finalmente
a entero.

La version optimizada realiza directamente la
conversion mediante int().

## Verificacion funcional

Se comprobo que ambas versiones generan exactamente
los mismos resultados para las 16.000 lecturas.

## Conclusion

La optimizacion redujo considerablemente el tiempo
de procesamiento, alcanzando una mejora del 91.64 %.
Esto demuestra la importancia de eliminar operaciones
innecesarias y aplicar buenas practicas de programacion.
