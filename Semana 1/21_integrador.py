import math

# Problema: revisar el caudal y tiempo de llenado de tres depósitos.
# Cada depósito tiene diámetro interior de 500 mm y altura útil de 800 mm.
# Se exige caudal de 2.8 a 3.2 L/s y tiempo por depósito no mayor de 55 s.
# Los límites son didácticos. Caudal constante, sin fugas ni conexiones.
# Las cadenas son convertibles y los números son finitos.
codigo_sistema = "DEP-007"
cantidad_texto = "3"
diametro_mm_texto = "500.0"
altura_mm_texto = "800.0"
volumen_prueba_l = 24.5
tiempo_prueba_s = 6.0
limite_inferior_l_s = 2.8
limite_superior_l_s = 3.2
tiempo_maximo_s = 55.0

cantidad_depositos = int(cantidad_texto)
diametro_m = float(diametro_mm_texto) / 1000
altura_m = float(altura_mm_texto) / 1000

datos_validos = (
    cantidad_depositos > 0
    and diametro_m > 0
    and altura_m > 0
    and volumen_prueba_l > 0
    and tiempo_prueba_s > 0
)
limites_validos = (
    0 < limite_inferior_l_s <= limite_superior_l_s
    and tiempo_maximo_s > 0
)

print(f"Revisión del sistema {codigo_sistema}")

if not datos_validos:
    resultado = "Datos inválidos"
    print("Cantidad, dimensiones, volumen y tiempo deben ser positivos")
elif not limites_validos:
    resultado = "Límites inválidos"
    print("Revisar el intervalo de caudal y el tiempo máximo")
else:
    area_m2 = math.pi * (diametro_m / 2) ** 2
    volumen_deposito_l = area_m2 * altura_m * 1000
    caudal_l_s = volumen_prueba_l / tiempo_prueba_s
    tiempo_por_deposito_s = volumen_deposito_l / caudal_l_s
    volumen_total_l = cantidad_depositos * volumen_deposito_l
    tiempo_total_s = cantidad_depositos * tiempo_por_deposito_s

    if caudal_l_s < limite_inferior_l_s:
        clasificacion_caudal = "Caudal bajo"
    elif caudal_l_s > limite_superior_l_s:
        clasificacion_caudal = "Caudal alto"
    else:
        clasificacion_caudal = "Aceptable"

    fuera_de_rango = (
        caudal_l_s < limite_inferior_l_s
        or caudal_l_s > limite_superior_l_s
    )
    cumple_caudal = not fuera_de_rango
    cumple_tiempo = tiempo_por_deposito_s <= tiempo_maximo_s

    if cumple_caudal and cumple_tiempo:
        resultado = "Cumple los criterios del ejercicio"
    else:
        resultado = "Requiere revisión"

    print(f"Caudal medio: {caudal_l_s:.4f} L/s")
    print(f"Clasificación del caudal: {clasificacion_caudal}")
    print(f"Volumen por depósito: {volumen_deposito_l:.2f} L")
    print(f"Tiempo por depósito: {tiempo_por_deposito_s:.2f} s")
    print(f"Cumple tiempo máximo de {tiempo_maximo_s:.1f} s: {cumple_tiempo}")
    print(f"Volumen total: {volumen_total_l:.2f} L")
    print(f"Tiempo total: {tiempo_total_s:.2f} s")

print(f"Resultado: {resultado}")