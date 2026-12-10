from quadtree import Quadtree
from fruchterman_reingold import (distancia,repulsion,atraccion,calcular_k,actualizar_posiciones)

def puede_aproximar(cuadrante, punto, theta):
    centro = (cuadrante.cx, cuadrante.cy)
    dx, dy, d = distancia(punto, centro)
    if d == 0:
        return False
    x, y = punto
    if (cuadrante.x <= x <= cuadrante.x + cuadrante.ancho
        and cuadrante.y <= y <= cuadrante.y + cuadrante.alto):
        return False
    s = max(cuadrante.ancho, cuadrante.alto)
    return s / d < theta

def calcular_repulsion_bh(cuadrante, nodo, punto, k, theta):
    if cuadrante.masa == 0:
        return 0.0, 0.0
    if not cuadrante.hijos:
        fx_total = 0.0
        fy_total = 0.0
        for otro, posicion in cuadrante.puntos:
            if nodo == otro:
                continue
            dx, dy, d = distancia(punto, posicion)
            fx, fy = repulsion(dx, dy, d, k)
            fx_total += fx
            fy_total += fy
        return fx_total, fy_total
    if puede_aproximar(cuadrante, punto, theta):
        centro = (cuadrante.cx, cuadrante.cy)
        dx, dy, d = distancia(punto, centro)
        fx, fy = repulsion(dx, dy, d, k)
        return fx * cuadrante.masa, fy * cuadrante.masa
    fx_total = 0.0
    fy_total = 0.0
    for hijo in cuadrante.hijos:
        fx, fy = calcular_repulsion_bh(hijo, nodo, punto, k, theta)
        fx_total += fx
        fy_total += fy
    return fx_total, fy_total

def construir_quadtree(posiciones, ancho, alto):
    raiz = Quadtree(0, 0, ancho, alto)
    for nodo, punto in posiciones.items():
        raiz.insertar(nodo, punto)
    raiz.calcular_masa()
    return raiz

def calcular_fuerzas_bh(posiciones, vecinos, k, theta, ancho, alto):
    raiz = construir_quadtree(posiciones, ancho, alto)
    fuerzas = {}
    for nodo, punto in posiciones.items():
        fx_total, fy_total = calcular_repulsion_bh(raiz, nodo, punto, k, theta)
        for otro in vecinos[nodo]:
            dx, dy, d = distancia(punto, posiciones[otro])
            fx, fy = atraccion(dx, dy, d, k)
            fx_total += fx
            fy_total += fy
        fuerzas[nodo] = (fx_total, fy_total)
    return fuerzas

def barnes_hut(posiciones, vecinos, ancho, alto, M, theta=0.5):
    n = len(posiciones)
    k = calcular_k(ancho, alto, n)
    t_inicial = min(ancho, alto) / 10
    decremento = t_inicial / M
    for i in range(M):
        t = max(0, t_inicial - i * decremento)
        fuerzas = calcular_fuerzas_bh(posiciones, vecinos, k, theta, ancho, alto)
        posiciones = actualizar_posiciones(posiciones, fuerzas, t, ancho, alto)
    return posiciones

if __name__ == "__main__":

    from fruchterman_reingold import calcular_fuerzas

    posiciones = {
        "A": (100, 100),
        "B": (550, 150),
        "C": (200, 450),
        "D": (700, 500)
    }

    vecinos = {
        "A": {"B", "D"},
        "B": {"A", "C"},
        "C": {"B", "D"},
        "D": {"A", "C"}
    }

    ancho = 800
    alto = 600

    k = calcular_k(ancho, alto, len(posiciones))

    fuerzas_fr = calcular_fuerzas(
        posiciones, vecinos, k
    )

    fuerzas_bh = calcular_fuerzas_bh(
        posiciones, vecinos, k, 0.0, ancho, alto
    )

    for nodo in posiciones:

        fx_fr, fy_fr = fuerzas_fr[nodo]
        fx_bh, fy_bh = fuerzas_bh[nodo]

        error = distancia(
            fuerzas_fr[nodo],
            fuerzas_bh[nodo]
        )[2]

        print(f"Nodo: {nodo}")
        print(f"FR: ({fx_fr:.6f}, {fy_fr:.6f})")
        print(f"BH: ({fx_bh:.6f}, {fy_bh:.6f})")
        print(f"Error: {error:.10f}")
        print()