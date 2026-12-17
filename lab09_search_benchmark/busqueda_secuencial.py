"""Paso 03: busqueda secuencial iterativa (no requiere datos ordenados)."""


def busqueda_secuencial(datos, objetivo):
    """Devuelve (posicion, comparaciones). Posicion = -1 si no existe.

    Complejidad: mejor caso O(1), promedio y peor caso O(n).
    """
    comparaciones = 0
    for i in range(len(datos)):
        comparaciones += 1
        if datos[i] == objetivo:
            return i, comparaciones
    return -1, comparaciones
