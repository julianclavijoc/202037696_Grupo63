
# Comparacion de rendimiento computacional

## Escenario 5: Control de servomotores

Se evaluaron dos versiones del algoritmo encargado
de procesar 16.000 lecturas de angulos.

| Indicador | Original | Optimizado |
|---|---:|---:|
| Tiempo de ejecucion | 8.539365 ms | 0.609021 ms |
| Lecturas procesadas | 16000 | 16000 |
| Resultado funcional | Correcto | Correcto |

## Analisis de resultados

El algoritmo optimizado redujo el tiempo de ejecucion
de 8.539365 ms a 0.609021 ms, alcanzando una mejora
del 92.87 %.

Esta optimizacion se obtuvo reemplazando conversiones
innecesarias de numeros a texto y posteriormente a
enteros por una conversion directa mediante int()
y una comprension de listas.

## Conclusion

La optimizacion permitio disminuir las operaciones
realizadas por el procesador y mejorar la eficiencia
del algoritmo, conservando los resultados funcionales.
Ademas, la aplicacion de PEP 8 facilita la lectura
y el mantenimiento del codigo.
