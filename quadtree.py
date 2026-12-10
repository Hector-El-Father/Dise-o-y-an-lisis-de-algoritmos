class Quadtree:
    def __init__(self, x, y, ancho, alto):
        self.x = x
        self.y = y
        self.ancho = ancho
        self.alto = alto
        self.puntos = []
        self.hijos = []
        self.masa = 0
        self.cx = 0.0
        self.cy = 0.0
    def subdividir(self):
        mitad_ancho = self.ancho / 2
        mitad_alto = self.alto / 2
        NO = Quadtree(
            self.x,
            self.y,
            mitad_ancho,
            mitad_alto
        )
        NE = Quadtree(
            self.x + mitad_ancho,
            self.y,
            mitad_ancho,
            mitad_alto
        )
        SO = Quadtree(
            self.x,
            self.y + mitad_alto,
            mitad_ancho,
            mitad_alto
        )
        SE = Quadtree(
            self.x + mitad_ancho,
            self.y + mitad_alto,
            mitad_ancho,
            mitad_alto
        )
        self.hijos = [NO, NE, SO, SE]
    def obtener_cuadrante(self, punto):
        x, y = punto
        xm = self.x + self.ancho / 2
        ym = self.y + self.alto / 2
        if x < xm and y < ym:
            return 0
        elif x >= xm and y < ym:
            return 1
        elif x < xm and y >= ym:
            return 2
        else:
            return 3
    def insertar(self, nodo, punto):
        if not self.hijos and not self.puntos:
            self.puntos.append((nodo, punto))
            return
        if not self.hijos and min(self.ancho, self.alto) <= 0.001:
            self.puntos.append((nodo, punto))
            return
        if not self.hijos:
            self.subdividir()
            puntos_anteriores = self.puntos
            self.puntos = []
            for nodo_anterior, punto_anterior in puntos_anteriores:
                indice = self.obtener_cuadrante(punto_anterior)
                self.hijos[indice].insertar(nodo_anterior, punto_anterior)
        indice = self.obtener_cuadrante(punto)
        self.hijos[indice].insertar(nodo, punto)
    def calcular_masa(self):
        self.masa = 0
        self.cx = 0.0
        self.cy = 0.0
        if self.hijos:
            for hijo in self.hijos:
                hijo.calcular_masa()
                self.masa += hijo.masa
                self.cx += hijo.cx * hijo.masa
                self.cy += hijo.cy * hijo.masa
        else:
            for nodo, punto in self.puntos:
                x, y = punto
                self.masa += 1
                self.cx += x
                self.cy += y
        if self.masa > 0:
            self.cx /= self.masa
            self.cy /= self.masa

if __name__ == "__main__":

    raiz = Quadtree(0, 0, 800, 600)

    posiciones = {
        "A": (100, 100),
        "B": (550, 150),
        "C": (200, 450),
        "D": (700, 500)
    }

    for nodo, punto in posiciones.items():
        raiz.insertar(nodo, punto)

    print("Puntos en la raiz:", raiz.puntos)

    for i, hijo in enumerate(raiz.hijos):
        print("Cuadrante:", i, hijo.puntos)
    raiz.calcular_masa()
    print("Masa total:", raiz.masa)
    print("Centro de masa:", raiz.cx, raiz.cy)
    for i, hijo in enumerate(raiz.hijos):
        print(
            "Cuadrante:", i,
            "Masa:", hijo.masa,
            "Centro:", (hijo.cx, hijo.cy)
        )

