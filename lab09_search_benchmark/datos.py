"""Pasos 01, 02 y 04: dataset, objetivos y ordenamiento."""
import random

SEMILLA = 42


def generar_dataset(n=10, semilla=SEMILLA):
    """Paso 01: n enteros distintos y desordenados (reproducible)."""
    random.seed(semilla)
    return random.sample(range(1, 10 * n + 1), n)


def ordenar(datos):
    """Paso 04: devuelve una copia ordenada (la binaria lo exige)."""
    return sorted(datos)


def elegir_objetivos(datos_ordenados):
    """Paso 02: primero, medio, ultimo e inexistente (0 nunca esta)."""
    return {
        "primero": datos_ordenados[0],
        "medio": datos_ordenados[len(datos_ordenados) // 2],
        "ultimo": datos_ordenados[-1],
        "inexistente": 0,
    }
