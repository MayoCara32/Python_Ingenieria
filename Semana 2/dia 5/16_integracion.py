# Problema: resumir ensayos de caudal y estimar la entrega de 120 L.
# La acción fin termina la lectura y los valores no positivos se omiten.
# Se conservan todos los ensayos válidos, aunque estén fuera de rango.
# Datos finitos y claves conocidas; caudal constante y ausencia de fugas.
configuracion = {
    "limite_inferior_l_s": 2.8,
    "limite_superior_l_s": 3.2,
    "volumen_objetivo_l": 120.0,
    "paso_tiempo_s": 1.0,
    "maximo_pasos": 50,
}
registros = [
    {"accion": "medir", "volumen_l": 22.4, "tiempo_s": 8.0},
    {"accion": "medir", "volumen_l": 24.5, "tiempo_s": 8.0},
    {"accion": "medir", "volumen_l": 25.6, "tiempo_s": 8.0},
    {"accion": "medir", "volumen_l": 0.0, "tiempo_s": 8.0},
    {"accion": "medir", "volumen_l": 22.0, "tiempo_s": 8.0},
    {"accion": "medir", "volumen_l": 26.0, "tiempo_s": 8.0},
    {"accion": "fin"},
    {"accion": "medir", "volumen_l": 999.0, "tiempo_s": 1.0},
]

volumenes_validos_l = []
tiempos_validos_s = []
caudales_validos_l_s = []
invalidos = 0
aceptables = 0

for registro in registros:
    if registro["accion"] == "fin":
        print("Se encontró la marca de fin")
        break

    volumen_l = registro["volumen_l"]
    tiempo_s = registro["tiempo_s"]

    if volumen_l <= 0 or tiempo_s <= 0:
        invalidos += 1
        continue

    caudal_l_s = volumen_l / tiempo_s
    volumenes_validos_l.append(volumen_l)
    tiempos_validos_s.append(tiempo_s)
    caudales_validos_l_s.append(caudal_l_s)

    if (
        configuracion["limite_inferior_l_s"]
        <= caudal_l_s
        <= configuracion["limite_superior_l_s"]
    ):
        aceptables += 1

print("Ensayos numéricamente inválidos:", invalidos)

if len(caudales_validos_l_s) == 0:
    print("Sin ensayos válidos: no se calculan indicadores ni llenado")
else:
    resumen = {
        "validos": len(caudales_validos_l_s),
        "aceptables": aceptables,
        "volumen_total_l": sum(volumenes_validos_l),
        "tiempo_total_s": sum(tiempos_validos_s),
        "caudal_minimo_l_s": min(caudales_validos_l_s),
        "caudal_maximo_l_s": max(caudales_validos_l_s),
    }
    resumen["fuera_de_rango"] = resumen["validos"] - aceptables
    resumen["caudal_promedio_l_s"] = (
        sum(caudales_validos_l_s) / resumen["validos"]
    )
    resumen["caudal_global_l_s"] = (
        resumen["volumen_total_l"] / resumen["tiempo_total_s"]
    )

    print(f"Ensayos válidos: {resumen['validos']}")
    print(f"Aceptables: {resumen['aceptables']}")
    print(f"Fuera de rango: {resumen['fuera_de_rango']}")
    print(f"Volumen total: {resumen['volumen_total_l']:.2f} L")
    print(f"Caudal mínimo: {resumen['caudal_minimo_l_s']:.4f} L/s")
    print(f"Caudal máximo: {resumen['caudal_maximo_l_s']:.4f} L/s")
    print(f"Caudal promedio: {resumen['caudal_promedio_l_s']:.4f} L/s")
    print(f"Caudal global: {resumen['caudal_global_l_s']:.4f} L/s")

    volumen_simulado_l = 0.0
    tiempo_simulado_s = 0.0
    pasos = 0

    while pasos < configuracion["maximo_pasos"]:
        if volumen_simulado_l >= configuracion["volumen_objetivo_l"]:
            break

        duracion_paso_s = configuracion["paso_tiempo_s"]
        incremento_l = resumen["caudal_global_l_s"] * duracion_paso_s
        volumen_restante_l = (
            configuracion["volumen_objetivo_l"] - volumen_simulado_l
        )

        if incremento_l >= volumen_restante_l:
            duracion_paso_s = (
                volumen_restante_l / resumen["caudal_global_l_s"]
            )
            volumen_simulado_l = configuracion["volumen_objetivo_l"]
        else:
            volumen_simulado_l += incremento_l

        tiempo_simulado_s += duracion_paso_s
        pasos += 1

    print(f"Volumen simulado: {volumen_simulado_l:.2f} L")
    print(f"Tiempo simulado: {tiempo_simulado_s:.4f} s")
    print(f"Pasos ejecutados: {pasos}")

    if volumen_simulado_l >= configuracion["volumen_objetivo_l"]:
        print("Objetivo alcanzado")
    else:
        print("Objetivo no alcanzado al agotar los pasos")