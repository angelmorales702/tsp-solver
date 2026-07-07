from utils import generar_ciudades, distancia, costo_total

def two_opt(ruta, ciudades):
    mejor_ruta = ruta[:]
    mejor_costo = costo_total(mejor_ruta, ciudades)
    mejorado = True

    while mejorado:
        mejorado = False
        for i in range(1, len(mejor_ruta) - 1):
            for j in range(i + 1, len(mejor_ruta)):
                nueva_ruta = mejor_ruta[:i] + mejor_ruta[i:j+1][::-1] + mejor_ruta[j+1:]
                nuevo_costo = costo_total(nueva_ruta, ciudades)
                if nuevo_costo < mejor_costo:
                    mejor_ruta = nueva_ruta
                    mejor_costo = nuevo_costo
                    mejorado = True

    return mejor_ruta, mejor_costo


if __name__ == "__main__":
    ciudades = generar_ciudades(10)
    ruta_inicial = list(range(len(ciudades)))
    costo_inicial = costo_total(ruta_inicial, ciudades)

    print(f"Costo inicial: {costo_inicial:.2f}")

    mejor_ruta, mejor_costo = two_opt(ruta_inicial, ciudades)

    print(f"Mejor costo:   {mejor_costo:.2f}")
    print(f"Mejor ruta:    {mejor_ruta}")