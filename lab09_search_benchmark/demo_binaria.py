"""Demo del Laboratorio 09: búsqueda binaria sobre un arreglo de 10 elementos."""
import csv
import random
import time

from busqueda_binaria import busqueda_binaria

N = 10
SEMILLA = 42            # misma semilla que usará mi compañero
REPETICIONES = 100_000  # para promediar el tiempo


def generar_dataset(n=N, semilla=SEMILLA):
    """Paso 1: dataset reproducible de n enteros distintos entre 1 y 99."""
    random.seed(semilla)
    return random.sample(range(1, 100), n)


def elegir_objetivos(datos_ordenados):
    """Paso 2: primero, medio, último y uno que no existe."""
    inexistente = 0
    while inexistente in datos_ordenados:
        inexistente -= 1
    return {
        "primero": datos_ordenados[0],
        "medio": datos_ordenados[len(datos_ordenados) // 2],
        "ultimo": datos_ordenados[-1],
        "inexistente": inexistente,
    }


def medir_tiempo_ns(datos, objetivo, repeticiones=REPETICIONES):
    """Paso 7: tiempo promedio (nanosegundos) de una búsqueda."""
    inicio = time.perf_counter_ns()
    for _ in range(repeticiones):
        busqueda_binaria(datos, objetivo)
    fin = time.perf_counter_ns()
    return (fin - inicio) / repeticiones


def main():
    datos = generar_dataset()
    print("Dataset original (desordenado):", datos)

    # Paso 4: ordenar (la binaria lo exige). Se mide cuánto cuesta ordenar.
    inicio = time.perf_counter_ns()
    datos_ordenados = sorted(datos)
    t_ordenar = time.perf_counter_ns() - inicio
    print("Dataset ordenado:             ", datos_ordenados)
    print(f"Tiempo de ordenar: {t_ordenar} ns\n")

    objetivos = elegir_objetivos(datos_ordenados)

    # Pasos 5, 6 y 7: buscar, contar comparaciones y medir tiempos
    filas = []
    print(f"{'Caso':<12}{'Objetivo':>9}{'Posicion':>10}{'Comparaciones':>15}{'Tiempo (ns)':>13}")
    print("-" * 59)
    for caso, objetivo in objetivos.items():
        pos, comps = busqueda_binaria(datos_ordenados, objetivo)
        t_ns = medir_tiempo_ns(datos_ordenados, objetivo)
        print(f"{caso:<12}{objetivo:>9}{pos:>10}{comps:>15}{t_ns:>13.1f}")
        filas.append([N, caso, objetivo, pos, comps, round(t_ns, 1), t_ordenar])

    # Guardar evidencia para la tabla de métricas
    ruta = "lab09_search_benchmark/resultados/binaria_n10.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "caso", "objetivo", "posicion", "comparaciones",
                    "tiempo_busqueda_ns", "tiempo_ordenar_ns"])
        w.writerows(filas)
    print(f"\nResultados guardados en {ruta}")


if __name__ == "__main__":
    main()