cantidad_texto = "24"
cantidad = int(cantidad_texto)

print(cantidad)
print(type(cantidad))
print("Truncamiento positivo:", int(3.9))
print("Truncamiento negativo:", int(-3.9))

# Problema: una ficha expresa el diámetro interior como el texto "500.0".
# El valor está en milímetros; obtener el diámetro numérico en metros.
diametro_mm_texto = "500.0"
diametro_mm = float(diametro_mm_texto)
diametro_m = diametro_mm / 1000

print("Diámetro interior:", diametro_m, "m")

numero = 7
numero_texto = str(numero)

print(numero_texto)
print(type(numero_texto))
print(type(numero))

