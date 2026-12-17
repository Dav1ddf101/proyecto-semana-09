"""Búsqueda binaria iterativa (Laboratorio 09).

Precondición: la lista debe estar ORDENADA de menor a mayor.
No se usan funciones de búsqueda del lenguaje (index, in, bisect).
"""


def busqueda_binaria(datos, objetivo):
    """Busca `objetivo` en `datos` (ordenado ascendente).

    Devuelve una tupla (posicion, comparaciones):
      - posicion: índice donde está el objetivo, o -1 si no existe.
      - comparaciones: veces que se examinó el elemento central.
        Cada iteración cuenta como una comparación.

    Complejidad: mejor caso O(1), promedio y peor caso O(log n).
    """
    izq = 0
    der = len(datos) - 1
    comparaciones = 0

    while izq <= der:
        m = (izq + der) // 2          # elemento central
        comparaciones += 1

        if datos[m] == objetivo:
            return m, comparaciones
        if datos[m] < objetivo:
            izq = m + 1               # descarta la mitad izquierda
        else:
            der = m - 1               # descarta la mitad derecha

    return -1, comparaciones
