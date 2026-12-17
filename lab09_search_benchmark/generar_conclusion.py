"""Genera CONCLUSION.md a partir de resultados/benchmark.csv."""
import csv
import math
import os

RUTA_CSV = os.path.join("lab09_search_benchmark", "resultados", "benchmark.csv")
SALIDA = "CONCLUSION.md"


def miles(x):
    return f"{int(round(x)):,}".replace(",", ".")


def main():
    with open(RUTA_CSV, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for r in filas:
        r["n"] = int(r["n"])
        r["comp_secuencial"] = int(r["comp_secuencial"])
        r["comp_binaria"] = int(r["comp_binaria"])
        r["t_secuencial_ns"] = float(r["t_secuencial_ns"])
        r["t_binaria_ns"] = float(r["t_binaria_ns"])
        r["t_ordenar_ns"] = int(r["t_ordenar_ns"])

    tamanos = sorted({r["n"] for r in filas})
    chico, grande = tamanos[0], tamanos[-1]

    def de(n):
        return [r for r in filas if r["n"] == n]

    def peor(n, clave):
        return max(r[clave] for r in de(n))

    def prom(n, clave):
        v = [r[clave] for r in de(n)]
        return sum(v) / len(v)

    t_s = prom(grande, "t_secuencial_ns")
    t_b = prom(grande, "t_binaria_ns")
    t_ord = de(grande)[0]["t_ordenar_ns"]
    ahorro = t_s - t_b
    if ahorro > 0:
        k = math.ceil(t_ord / ahorro)
        txt_k = (f"Con n = {miles(grande)}, ordenar costó {miles(t_ord)} ns y cada búsqueda "
                 f"binaria ahorró en promedio {miles(ahorro)} ns frente a la secuencial. "
                 f"Por eso ordenar compensa a partir de unas {miles(k)} búsquedas (estimación).")
    else:
        txt_k = (f"Con n = {miles(grande)}, la binaria no ahorró tiempo frente a la secuencial "
                 "en estas mediciones, por lo que ordenar no compensó.")

    L = []
    L.append("# Conclusión comparativa: búsqueda secuencial vs binaria\n")
    L.append("Laboratorio 09 · Search Benchmark · Algoritmos, Semana 9\n")
    L.append("## Metodología")
    L.append("- Datasets enteros sin repetición, generados con semilla 42 (reproducibles). "
             "Tamaños evaluados: " + ", ".join(miles(n) for n in tamanos) + ".")
    L.append("- La secuencial busca en el arreglo **desordenado**; la binaria, en el **ordenado**.")
    L.append("- Objetivos: el menor valor (`primero`), la mediana (`medio`), el mayor (`ultimo`) "
             "y uno que no existe (`inexistente`).")
    L.append("- Comparaciones: contador dentro de cada algoritmo. Tiempos: promedio de varias "
             "repeticiones con `time.perf_counter_ns()`.\n")

    L.append("## Tabla de métricas\n")
    L.append("| n | Caso | Objetivo | Comp. secuencial | Comp. binaria | "
             "Tiempo secuencial (ns) | Tiempo binaria (ns) | Ordenar (ns) |")
    L.append("|---:|---|---:|---:|---:|---:|---:|---:|")
    for r in filas:
        L.append(f"| {miles(r['n'])} | {r['caso']} | {r['objetivo']} | "
                 f"{miles(r['comp_secuencial'])} | {miles(r['comp_binaria'])} | "
                 f"{r['t_secuencial_ns']:.1f} | {r['t_binaria_ns']:.1f} | {miles(r['t_ordenar_ns'])} |")
    L.append("")

    L.append("## Resultados")
    L.append(f"- Con n = {miles(chico)}, la secuencial necesitó hasta "
             f"{miles(peor(chico, 'comp_secuencial'))} comparaciones y la binaria hasta "
             f"{miles(peor(chico, 'comp_binaria'))}.")
    L.append(f"- Con n = {miles(grande)}, la secuencial necesitó hasta "
             f"{miles(peor(grande, 'comp_secuencial'))} comparaciones y la binaria hasta "
             f"{miles(peor(grande, 'comp_binaria'))}.")
    L.append(f"- Tiempo promedio con n = {miles(grande)}: secuencial {t_s:.1f} ns y binaria {t_b:.1f} ns.")
    L.append("- La diferencia crece con n: la secuencial lo hace de forma lineal y la binaria apenas varía.\n")

    L.append("## Complejidad")
    L.append("- **Secuencial, O(n):** revisa los elementos uno por uno; en el peor caso (objetivo "
             "inexistente) recorre todos. Mejor caso O(1).")
    L.append("- **Binaria, O(log n):** descarta la mitad del intervalo en cada paso, por lo que el "
             "número de comparaciones crece como log2(n).")
    L.append("- El mejor caso de la binaria no es estar al inicio del arreglo, sino que el objetivo "
             "sea el elemento central de la primera iteración.\n")

    L.append("## Costo de preparar los datos")
    L.append("La binaria exige datos ordenados, y ordenar cuesta O(n log n). " + txt_k + "\n")

    L.append("## Cuándo conviene cada estrategia")
    L.append("- **Una sola búsqueda, o datos que cambian con frecuencia:** secuencial, porque "
             "ordenar no se amortiza.")
    L.append("- **Muchas búsquedas sobre datos casi estáticos:** ordenar una vez y usar binaria.")
    L.append("- **Colecciones pequeñas:** la diferencia es mínima y basta la simplicidad de la secuencial.")
    L.append("- **Clave sin orden total:** la binaria no es aplicable.\n")

    with open(SALIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("Generado", SALIDA)


if __name__ == "__main__":
    main()
