import pandas as pd

df = pd.read_csv("resultados_6/tiempos/rendimiento.csv")

df = df[df["iteraciones"] == 500]

comparacion = df.pivot_table(
    index=["modelo", "nodos"],
    columns="algoritmo",
    values="tiempo_promedio_ms"
).reset_index()

comparacion["speedup"] = (
    comparacion["fr"] / comparacion["bh"]
)

comparacion["reduccion_pct"] = (
    1 - comparacion["bh"] / comparacion["fr"]
) * 100

comparacion = comparacion.round(4)

print(comparacion.to_string(index=False))

comparacion.to_csv(
    "resultados_6/tiempos/comparacion.csv",
    index=False
)