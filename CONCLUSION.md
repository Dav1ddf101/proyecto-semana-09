# Conclusión comparativa: búsqueda secuencial vs binaria

## Resultados
Con n = 10 la secuencial necesitó hasta ___ comparaciones y la binaria hasta ___.
Con n = 1.000.000 la secuencial necesitó ___ comparaciones y la binaria ___.

## Complejidad
- Secuencial: O(n). Revisa los elementos uno por uno y, en el peor caso, recorre todos.
- Binaria: O(log n). Descarta la mitad del intervalo en cada paso.
- El mejor caso de la binaria no es "estar al inicio", sino que el objetivo sea el elemento central.

## Costo de preparar los datos
Ordenar tardó ___ ns con n = ___. La binaria exige datos ordenados, así que ese costo
(O(n log n)) debe contarse en el análisis.

## Cuándo usar cada una
- Una sola búsqueda o datos que cambian mucho: secuencial, porque ordenar no compensa.
- Muchas búsquedas sobre datos casi estáticos: ordenar una vez y usar binaria.
- Con pocos elementos la diferencia es mínima y la simplicidad de la secuencial basta.
