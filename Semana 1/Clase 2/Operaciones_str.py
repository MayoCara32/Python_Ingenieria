nombre = "Bomba"
codigo = "007"
identificador = nombre + " " + codigo

print(identificador)
print(type(codigo))

# Problema: etiquetar una medición de caudal de la bomba con código 007.
# Conservar el código como texto y mostrar la magnitud con su unidad.
codigo_bomba = "007"
etiqueta = "Bomba " + codigo_bomba + " - Caudal medio"
caudal_l_s = 3.0625

print(etiqueta)
print(caudal_l_s, "L/s")