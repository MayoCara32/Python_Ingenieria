# Problema: seguir el algoritmo para un lote vacío y un lote con diez piezas.
# Ambos disponen de siete minutos. La preparación se activa al iniciar el lote.
def evaluar_lote(piezas, preparacion_min, ciclo_s, disponible_min):
    produccion_s = piezas * ciclo_s
    preparacion_s = 0
    if piezas > 0:
        preparacion_s = preparacion_min * 60
    requerido_s = preparacion_s + produccion_s
    margen_s = disponible_min * 60 - requerido_s
    return requerido_s, margen_s, margen_s >= 0


for piezas in [0, 10]:
    requerido, margen, cabe = evaluar_lote(piezas, 2, 30, 7)
    print(f"{piezas} piezas: requiere {requerido} s, margen {margen:+d} s, cabe: {cabe}.")
# Si el margen es negativo, su magnitud es el tiempo adicional necesario.
