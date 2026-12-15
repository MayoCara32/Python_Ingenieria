import math

# Problema: llenar 3 depósitos cilíndricos con una bomba de 24.5 L en 8.0 s.
# Cada depósito tiene diámetro interior de 500.0 mm y altura útil de 800.0 mm.
# Suponer depósitos vacíos, caudal constante, sin fugas ni tiempos de conexión.
# Los datos son didácticos, positivos y válidos para las conversiones.
codigo_sistema = "DEP-007"
cantidad_texto = "3"
diametro_mm_texto = "500.0"
altura_mm_texto = "800.0"
volumen_prueba_l = 24.5
tiempo_prueba_s = 8.0

cantidad_depositos = int(cantidad_texto)
diametro_m = float(diametro_mm_texto) / 1000
altura_m = float(altura_mm_texto) / 1000
etiqueta = "Sistema " + codigo_sistema + " - Lote " + str(cantidad_depositos)

radio_m = diametro_m / 2
area_base_m2 = math.pi * radio_m ** 2
volumen_deposito_m3 = area_base_m2 * altura_m
volumen_deposito_l = volumen_deposito_m3 * 1000
caudal_l_s = volumen_prueba_l / tiempo_prueba_s
tiempo_por_deposito_s = volumen_deposito_l / caudal_l_s
volumen_total_l = cantidad_depositos * volumen_deposito_l
tiempo_total_s = cantidad_depositos * tiempo_por_deposito_s
diametro_verificado_m = 2 * math.sqrt(area_base_m2 / math.pi)

print(etiqueta)
print(f"Cantidad de depósitos: {cantidad_depositos}")
print(f"Diámetro interior: {diametro_m} m")
print(f"Altura útil: {altura_m:.3f} m")
print(f"Volumen por depósito: {volumen_deposito_l:.2f} L")
print(f"Caudal estimado: {caudal_l_s:.1f} L/s")
print(f"Tiempo por depósito: {tiempo_por_deposito_s:.2f} s")
print(f"Volumen total: {volumen_total_l:.2f} L")
print(f"Tiempo total: {tiempo_total_s:.2f} s")
print(f"Diámetro recuperado: {diametro_verificado_m:.3f} m")