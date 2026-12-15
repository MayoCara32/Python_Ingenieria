# Problema: ensamblar 24 equipos que requieren 2 soportes cada uno.
# Calcular la cantidad total de soportes, sin considerar repuestos.
cantidad_equipos = 24
soportes_por_equipo = 2
soportes_totales = cantidad_equipos * soportes_por_equipo

print("Soportes necesarios:", soportes_totales)

longitud_m = 12.5
espesor_m = 2.5e-3

print("Longitud:", longitud_m, "m")
print("Espesor:", espesor_m, "m")
print(type(longitud_m))

# Problema: calcular el caudal medio al recolectar 24.5 L en 8.0 s.
# Usar las unidades indicadas y un tiempo positivo.
volumen_l = 24.5
tiempo_s = 8.0
caudal_l_s = volumen_l / tiempo_s

print("Caudal medio:", caudal_l_s, "L/s")