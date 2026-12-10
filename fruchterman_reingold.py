import math
def distancia(a, b):
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    d = math.sqrt(dx**2 + dy**2)
    return dx, dy, d
def direccion(dx, dy, d):
    if d == 0:
        return 0, 0
    x = dx / d
    y = dy / d
    return x, y
def calcular_k(ancho, alto, n):
    area = ancho * alto
    k = math.sqrt(area / n)
    return k

def repulsion(dx, dy, d, k):
    if d == 0:
        return 0.0, 0.0
    fr = k**2 / d
    x, y = direccion(dx, dy, d)
    fx = fr * x
    fy = fr * y
    return fx, fy

def atraccion(dx, dy, d, k):
    if d == 0:
        return 0.0, 0.0
    fa = d**2 / k
    x, y = direccion(-dx, -dy, d)
    fx = fa * x
    fy = fa * y
    return fx, fy
def calcular_fuerzas(posiciones, vecinos, k):
    fuerzas = {}
    for nodo in posiciones:
        fx_total = 0.0
        fy_total = 0.0
        for otro in posiciones:
            if nodo == otro:
                continue
            dx, dy, d = distancia(posiciones[nodo], posiciones[otro])
            fx, fy = repulsion(dx, dy, d, k)
            fx_total += fx
            fy_total += fy
        for otro in vecinos[nodo]:
            dx, dy, d = distancia(posiciones[nodo], posiciones[otro])
            fx, fy = atraccion(dx, dy, d, k)
            fx_total += fx
            fy_total += fy
        fuerzas[nodo] = (fx_total, fy_total)
    return fuerzas

def actualizar_posiciones(posiciones, fuerzas, t, ancho, alto):
    nuevas_posiciones = {}
    for nodo in posiciones:
        x, y = posiciones[nodo]
        fx, fy = fuerzas[nodo]
        magnitud = math.sqrt(fx**2 + fy**2)
        if magnitud > 0:
            desplazamiento = min(magnitud, t)
            nuevo_x = x + (fx / magnitud) * desplazamiento
            nuevo_y = y + (fy / magnitud) * desplazamiento
        else:
            nuevo_x = x
            nuevo_y = y
        nuevo_x = min(ancho, max(0, nuevo_x))
        nuevo_y = min(alto, max(0, nuevo_y))
        nuevas_posiciones[nodo] = (nuevo_x, nuevo_y)
    return nuevas_posiciones

def fruchterman_reingold(posiciones, vecinos, ancho, alto, M):
    n = len(posiciones)
    k = calcular_k(ancho, alto, n)
    t_inicial = min(ancho, alto) / 10
    decremento = t_inicial / M
    for i in range(M):
        t = max(0, t_inicial - i * decremento)
        fuerzas = calcular_fuerzas(posiciones, vecinos, k)
        posiciones = actualizar_posiciones(posiciones, fuerzas, t, ancho, alto)
    return posiciones

if __name__ == "__main__":

    posiciones = {
        "A": (100, 100),
        "B": (120, 100),
        "C": (120, 120),
        "D": (100, 120)
    }

    vecinos = {
        "A": {"B", "D"},
        "B": {"A", "C"},
        "C": {"B", "D"},
        "D": {"A", "C"}
    }

    resultado = fruchterman_reingold(
        posiciones, vecinos, 800, 600, 100
    )
    print("Posiciones iniciales:")
    print(posiciones)
    print("\nPosiciones finales:")
    print(resultado)