# Proyecto 6 — Fruchterman-Reingold y Barnes-Hut

**Instituto Politécnico Nacional**  
Centro de Investigación en Computación  
Maestría en Ciencias en Ingeniería de Cómputo  
Materia: Diseño y Análisis de Algoritmos  
Alumno: Héctor Ramírez

## Descripción

Implementación de algoritmos de visualización de grafos dirigidos por fuerzas (*force-directed layout*) utilizando Python y Pygame.

Se desarrollaron dos implementaciones:

- Fruchterman-Reingold: cálculo individual de fuerzas de atracción y repulsión.
- Fruchterman-Reingold con Barnes-Hut: optimización del cálculo de repulsión mediante una estructura espacial Quadtree.

Ambas implementaciones fueron desarrolladas utilizando la biblioteca de grafos construida en los proyectos anteriores, sin recurrir a bibliotecas externas para resolver los algoritmos.

## Modelos de generación de grafos

- Malla.
- Erdős-Rényi.
- Gilbert.
- Geográfico.
- Barabási-Albert.
- Dorogovtsev-Mendes.

Para cada modelo se realizaron experimentos con 100 y 500 nodos, utilizando ambos algoritmos.

## Implementación

### Fruchterman-Reingold

El algoritmo calcula las fuerzas de repulsión entre todos los pares de nodos y las fuerzas de atracción entre aquellos conectados mediante una arista.

La distancia ideal se determina mediante:

`k = sqrt(A / n)`

Las fuerzas se calculan mediante:

- Repulsión: `fr = k² / d`
- Atracción: `fa = d² / k`

El desplazamiento de los nodos se controla mediante una temperatura que disminuye linealmente durante las iteraciones.

### Barnes-Hut

Se implementó una estructura Quadtree para subdividir recursivamente el espacio, almacenar los nodos y calcular los centros de masa de cada región.

La aproximación de fuerzas se realiza utilizando el criterio:

`s / d < theta`

Donde:

- `s`: tamaño del cuadrante.
- `d`: distancia al centro de masa.
- `theta`: parámetro de aproximación.

Cuando se cumple el criterio y el cuadrante no contiene al nodo evaluado, la repulsión de los nodos contenidos en dicho cuadrante se aproxima mediante su centro de masa y su masa total.

### Complejidad computacional

| Algoritmo | Complejidad por iteración |
|---|---|
| Fruchterman-Reingold | O(n² + m) |
| Barnes-Hut | O(n log n + m), esperada |

Donde n representa el número de nodos y m el número de aristas.

La complejidad total depende adicionalmente del número de iteraciones realizadas.

## Configuración experimental

| Parámetro | Valor |
|---|---|
| Modelos de grafos | 6 |
| Número de nodos | 100 y 500 |
| Algoritmos | 2 |
| Iteraciones por ejecución | 500 |
| Theta | 0.5 |
| Semilla aleatoria | 42 |
| Resolución | 1920 × 1080 |
| Total de experimentos | 24 |

## Resultados experimentales

Los tiempos corresponden al promedio de cálculo por iteración, expresado en milisegundos.

| Modelo | Nodos | FR (ms) | BH (ms) | Speedup | Reducción |
|---|---:|---:|---:|---:|---:|
| Malla | 100 | 2.9090 | 2.8953 | 1.00x | 0.47% |
| Malla | 500 | 71.2952 | 25.5904 | 2.79x | 64.11% |
| Erdős-Rényi | 100 | 2.9033 | 3.7372 | 0.78x | -28.72% |
| Erdős-Rényi | 500 | 68.8337 | 40.2701 | 1.71x | 41.50% |
| Gilbert | 100 | 2.9876 | 3.4572 | 0.86x | -15.72% |
| Gilbert | 500 | 68.7799 | 39.3049 | 1.75x | 42.85% |
| Geográfico | 100 | 3.0273 | 2.6632 | 1.14x | 12.03% |
| Geográfico | 500 | 72.0278 | 19.5644 | 3.68x | 72.84% |
| Barabási-Albert | 100 | 2.9118 | 3.6953 | 0.79x | -26.91% |
| Barabási-Albert | 500 | 68.4805 | 40.2911 | 1.70x | 41.16% |
| Dorogovtsev-Mendes | 100 | 2.9705 | 3.1427 | 0.95x | -5.80% |
| Dorogovtsev-Mendes | 500 | 70.8399 | 28.3250 | 2.50x | 60.02% |

### Análisis de resultados

Para grafos de 100 nodos, el costo adicional de construir y recorrer el Quadtree limita los beneficios de Barnes-Hut.

Sin embargo, para grafos de 500 nodos, Barnes-Hut presentó mejores tiempos de ejecución en los seis modelos evaluados, alcanzando una reducción global cercana al 54% y un factor de aceleración de aproximadamente 2.17.

El mejor resultado se obtuvo en el modelo geográfico, con una reducción del 72.84% y un factor de aceleración de 3.68.

Los resultados son consistentes con la mejora esperada en la complejidad del cálculo de repulsión, aunque los tamaños evaluados no son suficientes para establecer experimentalmente una complejidad asintótica.

## Instalación

Instalar las dependencias mediante:

`pip install -r requirements.txt`

## Ejecución

### Fruchterman-Reingold

`python visualizar_force.py --modelo malla --nodos 100 --iteraciones 500 --algoritmo fr`

### Barnes-Hut

`python visualizar_force.py --modelo malla --nodos 500 --iteraciones 500 --algoritmo bh --theta 0.5`

### Generación de todos los experimentos

`python lote_force.py`

### Comparación de rendimiento

`python comparar_rendimiento.py`

## Estructura del repositorio

| Archivo | Descripción |
|---|---|
| grafos.py | Biblioteca de grafos |
| generadores_spring.py | Generación de los seis modelos |
| fruchterman_reingold.py | Implementación del algoritmo clásico |
| quadtree.py | Estructura espacial Quadtree |
| barnes_hut.py | Implementación de repulsión aproximada |
| visualizar_force.py | Visualización de ambos algoritmos |
| lote_force.py | Automatización de experimentos |
| comparar_rendimiento.py | Análisis comparativo de tiempos |
| requirements.txt | Dependencias del proyecto |

## Evidencias

- [Capturas de Fruchterman-Reingold](resultados_6/capturas/fr/)
- [Capturas de Barnes-Hut](resultados_6/capturas/bh/)
- [Resultados de rendimiento](resultados_6/tiempos/rendimiento.csv)
- [Comparación de rendimiento](resultados_6/tiempos/comparacion.csv)
- [Capítulos del video](resultados_6/capitulos_youtube.txt)

### Video demostrativo

[Fruchterman-Reingold vs Barnes-Hut — Proyecto 6](https://www.youtube.com/watch?v=9914J7nrPTM)

[![Video demostrativo](https://img.youtube.com/vi/9914J7nrPTM/maxresdefault.jpg)](https://www.youtube.com/watch?v=9914J7nrPTM)

El video presenta la evolución simultánea de ambos algoritmos
para los doce grafos generados, incluyendo los tiempos de
ejecución, el factor de aceleración y el porcentaje de reducción.

## Referencias

- Fruchterman, T. M. J. y Reingold, E. M. (1991). Graph Drawing by Force-directed Placement. Software: Practice and Experience, 21(11), 1129–1164.
- Barnes, J. y Hut, P. (1986). A hierarchical O(N log N) force-calculation algorithm. Nature, 324, 446–449.

