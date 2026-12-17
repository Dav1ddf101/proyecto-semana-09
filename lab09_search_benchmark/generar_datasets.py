"""Guarda los datasets usados en el benchmark (evidencia)."""
import csv
import os

from datos import generar_dataset, ordenar

CARPETA = os.path.join("lab09_search_benchmark", "resultados", "datasets")


def main():
    os.makedirs(CARPETA, exist_ok=True)
    for n in (10, 100, 1000):
        desordenado = generar_dataset(n)
        ordenado = ordenar(desordenado)
        ruta = os.path.join(CARPETA, f"dataset_n{n}.csv")
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["indice", "desordenado", "ordenado"])
            for i in range(n):
                w.writerow([i, desordenado[i], ordenado[i]])
        print("Guardado:", ruta)
    print("Los tamaños mayores se regeneran con generar_dataset(n), semilla 42.")


if __name__ == "__main__":
    main()
