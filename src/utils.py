import random
import math

def generar_ciudades(n, semilla=42):
    random.seed(semilla)
    return [(random.randint(0, 100), random.randint(0, 100)) for _ in range(n)]

def distancia(ciudad1, ciudad2):
    x1, y1 = ciudad1
    x2, y2 = ciudad2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def costo_total(ruta, ciudades):
    total = 0
    n = len(ruta)
    for i in range(n):
        total += distancia(ciudades[ruta[i]], ciudades[ruta[(i + 1) % n]])
    return total