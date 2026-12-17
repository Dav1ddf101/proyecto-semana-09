"""Pasos 06 y 07: cuenta comparaciones y mide tiempos de ambas busquedas."""
import csv
import os
import time

from datos import generar_dataset, ordenar, elegir_objetivos
from busqueda_secuencial import busqueda_secuencial
from busqueda_binaria import busqueda_binaria

TAMANOS = [10, 100, 1000, 10000, 100000, 1000000]


def medir_ns(funcion, datos, objetivo, repeticiones):
    """Tiempo promedio de una busqueda en nanosegundos."""
    inicio = time.perf_counter_ns()
    for _ in range(repeticiones):
        funcion(datos, objetivo)
    return (time.perf_counter_ns() - inicio) / repeticiones


def main():
    filas = []
    print(f"{'n':>8} {'caso':<12}{'comp_seq':>10}{'comp_bin':>10}"
          f"{'t_seq(ns)':>14}{'t_bin(ns)':>12}{'t_ordenar(ns)':>15}")
    print("-" * 81)

    for n in TAMANOS:
        datos = generar_dataset(n)                 # desordenado
        inicio = time.perf_counter_ns()
        ordenados = ordenar(datos)                 # costo de preparar los datos
        t_ordenar = time.perf_counter_ns() - inicio
        reps = max(5, 200000 // n)

        for caso, objetivo in elegir_objetivos(ordenados).items():
            pos_s, comp_s = busqueda_secuencial(datos, objetivo)
            pos_b, comp_b = busqueda_binaria(ordenados, objetivo)
            assert (pos_s == -1) == (pos_b == -1), "Las busquedas no coinciden"

            t_s = medir_ns(busqueda_secuencial, datos, objetivo, reps)
            t_b = medir_ns(busqueda_binaria, ordenados, objetivo, reps)

            print(f"{n:>8} {caso:<12}{comp_s:>10}{comp_b:>10}"
                  f"{t_s:>14.1f}{t_b:>12.1f}{t_ordenar:>15}")
            filas.append([n, caso, objetivo, comp_s, comp_b,
                          round(t_s, 1), round(t_b, 1), t_ordenar])

    carpeta = os.path.join("lab09_search_benchmark", "resultados")
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, "benchmark.csv")
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "caso", "objetivo", "comp_secuencial", "comp_binaria",
                    "t_secuencial_ns", "t_binaria_ns", "t_ordenar_ns"])
        w.writerows(filas)
    print(f"\nTabla guardada en {ruta}")


if __name__ == "__main__":
    main()
