import subprocess
import sys

modelos = ["malla","erdos_renyi","gilbert","geografico","barabasi_albert","dorogovtsev_mendes"]
tamanos = [100, 500]
algoritmos = ["fr", "bh"]
iteraciones = 500
total = len(modelos) * len(tamanos) * len(algoritmos)
contador = 0
for algoritmo in algoritmos:
    for modelo in modelos:
        for n in tamanos:
            contador += 1
            print(f"\nGrafo {contador}/{total}")
            print(f"Algoritmo: {algoritmo}")
            print(f"Modelo: {modelo}")
            print(f"Nodos: {n}")
            subprocess.run([
                sys.executable,
                "visualizar_force.py",
                "--modelo", modelo,
                "--nodos", str(n),
                "--iteraciones", str(iteraciones),
                "--algoritmo", algoritmo,
                "--theta", "0.5",
                "--lote"
            ], check=True)
print("\nTodas las ejecuciones han terminado.")