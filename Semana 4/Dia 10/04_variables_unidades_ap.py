# Problema: presupuestar un lote de 11 piezas con una ventana de 8 minutos.
# La hoja del supervisor da la preparación en minutos y el ciclo en segundos.
piezas = 11
preparacion_min = 2
ciclo_s = 30
disponible_min = 8

# Se prepara la estación una vez y luego se repite el ciclo por cada pieza.
preparacion_s = preparacion_min * 60
produccion_s = piezas * ciclo_s
requerido_s = preparacion_s + produccion_s
margen_s = disponible_min * 60 - requerido_s

print(f"Preparación: {preparacion_s} s. Producción: {produccion_s} s.")
print(f"Total: {requerido_s} s ({requerido_s / 60:.2f} min).")
print(f"Margen: {margen_s:+d} s.")
# Resultado esperado: 450 s de trabajo y 30 s de margen.
