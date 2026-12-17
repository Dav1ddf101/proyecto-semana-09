# Conclusión comparativa: búsqueda secuencial vs binaria

Laboratorio 09 · Search Benchmark · Algoritmos, Semana 9

## Metodología
- Datasets enteros sin repetición, generados con semilla 42 (reproducibles). Tamaños evaluados: 10, 100, 1.000, 10.000, 100.000, 1.000.000.
- La secuencial busca en el arreglo **desordenado**; la binaria, en el **ordenado**.
- Objetivos: el menor valor (`primero`), la mediana (`medio`), el mayor (`ultimo`) y uno que no existe (`inexistente`).
- Comparaciones: contador dentro de cada algoritmo. Tiempos: promedio de varias repeticiones con `time.perf_counter_ns()`.

## Tabla de métricas

| n | Caso | Objetivo | Comp. secuencial | Comp. binaria | Tiempo secuencial (ns) | Tiempo binaria (ns) | Ordenar (ns) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 10 | primero | 4 | 3 | 3 | 156.5 | 217.9 | 1.500 |
| 10 | medio | 32 | 6 | 3 | 229.5 | 207.8 | 1.500 |
| 10 | ultimo | 95 | 4 | 4 | 177.3 | 284.1 | 1.500 |
| 10 | inexistente | 0 | 10 | 3 | 323.0 | 245.1 | 1.500 |
| 100 | primero | 7 | 39 | 6 | 1079.9 | 495.6 | 6.500 |
| 100 | medio | 465 | 92 | 6 | 2372.3 | 389.6 | 6.500 |
| 100 | ultimo | 991 | 51 | 7 | 1353.9 | 437.2 | 6.500 |
| 100 | inexistente | 0 | 100 | 6 | 2513.2 | 444.9 | 6.500 |
| 1.000 | primero | 7 | 469 | 9 | 12210.5 | 591.0 | 66.300 |
| 1.000 | medio | 4979 | 470 | 9 | 14067.0 | 673.5 | 66.300 |
| 1.000 | ultimo | 10000 | 688 | 10 | 19702.5 | 730.0 | 66.300 |
| 1.000 | inexistente | 0 | 1.000 | 9 | 28798.0 | 634.0 | 66.300 |
| 10.000 | primero | 13 | 6.450 | 13 | 178555.0 | 945.0 | 784.500 |
| 10.000 | medio | 50957 | 8.150 | 13 | 263545.0 | 1010.0 | 784.500 |
| 10.000 | ultimo | 99998 | 4.873 | 14 | 141230.0 | 1070.0 | 784.500 |
| 10.000 | inexistente | 0 | 10.000 | 13 | 277185.0 | 990.0 | 784.500 |
| 100.000 | primero | 10 | 24.624 | 16 | 779680.0 | 1560.0 | 13.270.300 |
| 100.000 | medio | 499684 | 72.387 | 16 | 2957640.0 | 1660.0 | 13.270.300 |
| 100.000 | ultimo | 999990 | 44.952 | 17 | 1728700.0 | 1640.0 | 13.270.300 |
| 100.000 | inexistente | 0 | 100.000 | 16 | 3362080.0 | 1800.0 | 13.270.300 |
| 1.000.000 | primero | 13 | 530.075 | 19 | 15186900.0 | 2720.0 | 156.551.200 |
| 1.000.000 | medio | 4999473 | 863.682 | 19 | 28928900.0 | 2880.0 | 156.551.200 |
| 1.000.000 | ultimo | 9999997 | 451.745 | 20 | 13074420.0 | 2600.0 | 156.551.200 |
| 1.000.000 | inexistente | 0 | 1.000.000 | 19 | 31268480.0 | 2840.0 | 156.551.200 |

## Resultados
- Con n = 10, la secuencial necesitó hasta 10 comparaciones y la binaria hasta 4.
- Con n = 1.000.000, la secuencial necesitó hasta 1.000.000 comparaciones y la binaria hasta 20.
- Tiempo promedio con n = 1.000.000: secuencial 22114675.0 ns y binaria 2760.0 ns.
- La diferencia crece con n: la secuencial lo hace de forma lineal y la binaria apenas varía.

## Complejidad
- **Secuencial, O(n):** revisa los elementos uno por uno; en el peor caso (objetivo inexistente) recorre todos. Mejor caso O(1).
- **Binaria, O(log n):** descarta la mitad del intervalo en cada paso, por lo que el número de comparaciones crece como log2(n).
- El mejor caso de la binaria no es estar al inicio del arreglo, sino que el objetivo sea el elemento central de la primera iteración.

## Costo de preparar los datos
La binaria exige datos ordenados, y ordenar cuesta O(n log n). Con n = 1.000.000, ordenar costó 156.551.200 ns y cada búsqueda binaria ahorró en promedio 22.111.915 ns frente a la secuencial. Por eso ordenar compensa a partir de unas 8 búsquedas (estimación).

## Cuándo conviene cada estrategia
- **Una sola búsqueda, o datos que cambian con frecuencia:** secuencial, porque ordenar no se amortiza.
- **Muchas búsquedas sobre datos casi estáticos:** ordenar una vez y usar binaria.
- **Colecciones pequeñas:** la diferencia es mínima y basta la simplicidad de la secuencial.
- **Clave sin orden total:** la binaria no es aplicable.
