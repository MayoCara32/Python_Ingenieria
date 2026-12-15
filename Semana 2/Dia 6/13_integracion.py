# Elegir una estación para un lote de 20 piezas.
# Cada estación se prepara una vez y tiene un ciclo constante por pieza.
# Primero se exige el herramental completo y luego se compara el tiempo.
def calcular_tiempo_lote(piezas, preparacion_min, ciclo_min_pieza):
    """Devuelve el tiempo nominal del lote en minutos."""
    return preparacion_min + piezas * ciclo_min_pieza


def detectar_faltantes(requeridas, disponibles):
    """Devuelve el conjunto de herramientas requeridas que faltan."""
    return requeridas - disponibles


def evaluar_estacion(piezas, tiempos, requeridas, disponibles):
    """Devuelve una tupla con el tiempo en minutos y los faltantes."""
    preparacion_min, ciclo_min_pieza = tiempos
    tiempo_min = calcular_tiempo_lote(
        piezas, preparacion_min, ciclo_min_pieza
    )
    faltantes = detectar_faltantes(requeridas, disponibles)
    return (tiempo_min, faltantes)


piezas = 20
herramientas_requeridas = {"broca", "fresa", "avellanador"}
estaciones = [
    ("A", (12.0, 2.5), {"broca", "fresa", "avellanador"}),
    ("B", (8.0, 2.0), {"broca", "fresa"}),
    ("C", (8.0, 2.5), {"broca", "fresa", "avellanador"})
]

estacion_elegida = ""
mejor_tiempo_min = 0.0

for nombre, tiempos, inventario in estaciones:
    tiempo_min, faltantes = evaluar_estacion(
        piezas, tiempos, herramientas_requeridas, inventario
    )
    print(f"Estación {nombre}: {tiempo_min:.1f} min estimados")

    if len(faltantes) > 0:
        print("  Faltantes:", sorted(faltantes))
    else:
        print("  Herramental completo")
        if estacion_elegida == "" or tiempo_min < mejor_tiempo_min:
            estacion_elegida = nombre
            mejor_tiempo_min = tiempo_min

if estacion_elegida == "":
    print("Ninguna estación dispone del herramental requerido.")
else:
    print(f"Estación elegida: {estacion_elegida} ({mejor_tiempo_min:.1f} min)")