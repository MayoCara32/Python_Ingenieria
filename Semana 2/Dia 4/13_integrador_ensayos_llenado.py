# Problema: resumir cinco ensayos de caudal y estimar un llenado de 120 L.
# Aceptación didáctica: 2.8 a 3.2 L/s, incluidos ambos límites.
# Los datos válidos fuera de rango también participan en los resúmenes.
# El llenado supone caudal global constante y ausencia de fugas.
# Introducir números finitos, con punto decimal y sin unidades.
cantidad_ensayos = 5
limite_inferior_l_s = 2.8
limite_superior_l_s = 3.2
volumen_objetivo_l = 120.0
paso_tiempo_s = 1.0
maximo_pasos = 50

validos = 0
invalidos = 0
aceptables = 0
fuera_de_rango = 0
volumen_total_l = 0.0
tiempo_total_s = 0.0
suma_caudales_l_s = 0.0

configuracion_valida = (
    cantidad_ensayos > 0
    and 0 < limite_inferior_l_s <= limite_superior_l_s
    and volumen_objetivo_l > 0
    and paso_tiempo_s > 0
    and maximo_pasos > 0
)

if not configuracion_valida:
    print("Configuración inválida")
else:
    for numero_ensayo in range(1, cantidad_ensayos + 1):
        print(f"Ensayo {numero_ensayo}")
        volumen_l = float(input("Volumen recolectado en L: "))
        tiempo_s = float(input("Tiempo de medición en s: "))

        if volumen_l > 0 and tiempo_s > 0:
            caudal_l_s = volumen_l / tiempo_s
            validos += 1
            volumen_total_l += volumen_l
            tiempo_total_s += tiempo_s
            suma_caudales_l_s += caudal_l_s

            if limite_inferior_l_s <= caudal_l_s <= limite_superior_l_s:
                aceptables += 1
                print("Caudal aceptable")
            else:
                fuera_de_rango += 1
                print("Caudal fuera de rango")

            print(f"Caudal calculado: {caudal_l_s:.4f} L/s")
        else:
            invalidos += 1
            print("Ensayo inválido: volumen y tiempo deben ser positivos")

    print(f"Válidos: {validos}; inválidos: {invalidos}")
    print(f"Aceptables: {aceptables}; fuera de rango: {fuera_de_rango}")

    if validos == 0:
        print("Sin ensayos válidos: no se calcula promedio ni llenado")
    else:
        caudal_promedio_l_s = suma_caudales_l_s / validos
        caudal_global_l_s = volumen_total_l / tiempo_total_s

        print(f"Volumen total medido: {volumen_total_l:.2f} L")
        print(f"Tiempo total medido: {tiempo_total_s:.2f} s")
        print(f"Promedio de caudales: {caudal_promedio_l_s:.4f} L/s")
        print(f"Caudal global: {caudal_global_l_s:.4f} L/s")

        volumen_simulado_l = 0.0
        tiempo_simulado_s = 0.0
        pasos = 0

        while (
            volumen_simulado_l < volumen_objetivo_l
            and pasos < maximo_pasos
        ):
            incremento_l = caudal_global_l_s * paso_tiempo_s
            duracion_paso_s = paso_tiempo_s

            if volumen_simulado_l + incremento_l >= volumen_objetivo_l:
                incremento_l = volumen_objetivo_l - volumen_simulado_l
                duracion_paso_s = incremento_l / caudal_global_l_s
                volumen_simulado_l = volumen_objetivo_l
            else:
                volumen_simulado_l += incremento_l

            tiempo_simulado_s += duracion_paso_s
            pasos += 1

        print(f"Volumen simulado: {volumen_simulado_l:.2f} L")
        print(f"Tiempo simulado: {tiempo_simulado_s:.4f} s")
        print(f"Pasos ejecutados: {pasos}")

        if volumen_simulado_l >= volumen_objetivo_l:
            print("Objetivo de llenado alcanzado")
        else:
            print("Objetivo no alcanzado al agotar los pasos")