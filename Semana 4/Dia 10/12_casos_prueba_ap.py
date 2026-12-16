# Problema: comprobar cuándo una orden termina justo al cierre del turno.
# En cada caso se conoce de antemano el tiempo requerido y el margen.
def evaluar_lote(piezas, preparacion_min, ciclo_s, disponible_min):
    preparacion_s = preparacion_min * 60 if piezas > 0 else 0
    requerido_s = preparacion_s + piezas * ciclo_s
    margen_s = disponible_min * 60 - requerido_s
    return requerido_s, margen_s, margen_s >= 0


# Referencias manuales: con una pieza, 1 min de preparación y 2 min disponibles,
# ciclos de 59, 60 y 61 s quedan un segundo antes, justo al cierre y uno después.
casos = [
    ("margen de un segundo", (1, 1, 59, 2), (119, 1, True)),
    ("cierre exacto", (1, 1, 60, 2), (120, 0, True)),
    ("falta un segundo", (1, 1, 61, 2), (121, -1, False)),
    ("estación sin pedido", (0, 5, 30, 0), (0, 0, True)),
]
for nombre, entradas, esperado in casos:
    obtenido = evaluar_lote(*entradas)  # Pasa los cuatro datos en el orden de la ficha.
    assert obtenido == esperado, f"{nombre}: {obtenido} difiere de {esperado}"
    print(nombre, "correcto")
