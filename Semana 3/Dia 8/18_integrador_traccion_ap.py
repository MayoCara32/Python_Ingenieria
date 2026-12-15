# Integrador: analizar una serie de observaciones de un ensayo de tracción.
# Datos sintéticos de una probeta rectangular bajo carga axial uniforme.
# Se emplean sección y longitud INICIALES; pequeñas deformaciones y comportamiento
# elástico lineal se suponen para interpretar el cociente esfuerzo/deformación.
# No es un ensayo normalizado ni una evaluación de seguridad de una pieza real.
import numpy as np


def analizar_ensayo(fuerza_n, alargamiento_mm, ancho_mm, espesor_mm, longitud_mm):
    """Selecciona parejas válidas y devuelve magnitudes derivadas y su resumen."""
    # Las copias preservan las entradas si después se ajusta el procesamiento.
    fuerzas = np.array(fuerza_n, dtype=float, copy=True)
    alargamientos = np.array(alargamiento_mm, dtype=float, copy=True)
    if fuerzas.ndim != 1 or alargamientos.ndim != 1:
        raise ValueError("La fuerza y el alargamiento deben ser series de un eje.")
    if fuerzas.shape != alargamientos.shape:
        raise ValueError("La fuerza y el alargamiento deben tener la misma forma.")

    geometria = np.array([ancho_mm, espesor_mm, longitud_mm], dtype=float)
    if not np.all(np.isfinite(geometria)) or not np.all(geometria > 0):
        raise ValueError("Las dimensiones de la probeta deben ser positivas y finitas.")
    area_mm2 = ancho_mm * espesor_mm
    if not np.isfinite(area_mm2) or area_mm2 <= 0:
        raise ValueError("El área calculada debe ser positiva y finita.")

    ids = np.arange(1, fuerzas.size + 1)
    validas = (
        np.isfinite(fuerzas)
        & np.isfinite(alargamientos)
        & (fuerzas >= 0)
        & (alargamientos >= 0)
    )
    # Se usa la misma selección en las dos magnitudes para conservar cada pareja.
    fuerzas_validas = fuerzas[validas]
    alargamientos_validos = alargamientos[validas]
    esfuerzo_mpa = fuerzas_validas / area_mm2
    deformacion = alargamientos_validos / longitud_mm

    # El punto 0/0 se conserva en el ensayo, pero no permite estimar el módulo.
    # Se seleccionan los denominadores positivos ANTES de efectuar la división.
    para_modulo = (esfuerzo_mpa > 0) & (deformacion > 0)
    modulo_gpa = esfuerzo_mpa[para_modulo] / deformacion[para_modulo] / 1000

    resumen = None
    if esfuerzo_mpa.size > 0:
        resumen = {
            "media_mpa": np.mean(esfuerzo_mpa),
            "mediana_mpa": np.median(esfuerzo_mpa),
            "minimo_mpa": np.min(esfuerzo_mpa),
            "maximo_mpa": np.max(esfuerzo_mpa),
            "desviacion_mpa": np.std(esfuerzo_mpa, ddof=0),
        }

    return {
        "area_mm2": area_mm2,
        "mascara_validas": validas,
        "ids_validos": ids[validas],
        "ids_revision": ids[~validas],
        "esfuerzo_mpa": esfuerzo_mpa,
        "deformacion": deformacion,
        "ids_modulo": ids[validas][para_modulo],
        "modulo_gpa": modulo_gpa,
        "resumen": resumen,
    }


def main():
    fuerza_n = np.array([0, 2000, 4000, 6000, 8000, np.nan, -500, 7000], dtype=float)
    alargamiento_mm = np.array([0, 0.025, 0.050, 0.075, 0.100, 0.120, 0.005, np.inf])
    resultado = analizar_ensayo(
        fuerza_n, alargamiento_mm,
        ancho_mm=20.0, espesor_mm=2.0, longitud_mm=100.0,
    )

    print(f"Área inicial: {resultado['area_mm2']:.1f} mm²")
    print("Observaciones recibidas:", fuerza_n.size)
    print("Observaciones válidas:", resultado["ids_validos"].size)
    print("Observaciones por revisar:", resultado["ids_revision"].size)
    print("Identificadores por revisar:", resultado["ids_revision"])
    print("ID | esfuerzo [MPa] | deformación [-]")

    for indice in range(resultado["ids_validos"].size):
        identificador = resultado["ids_validos"][indice]
        esfuerzo = resultado["esfuerzo_mpa"][indice]
        deformacion = resultado["deformacion"][indice]
        print(f"{identificador:2d} | {esfuerzo:14.2f} | {deformacion:.6f}")

    resumen = resultado["resumen"]
    if resumen is None:
        print("Sin observaciones válidas; no se calculan estadísticos.")
        return

    print(f"Esfuerzo medio: {resumen['media_mpa']:.2f} MPa")
    print(f"Mediana: {resumen['mediana_mpa']:.2f} MPa")
    print(f"Esfuerzo mínimo: {resumen['minimo_mpa']:.2f} MPa")
    print(f"Esfuerzo máximo: {resumen['maximo_mpa']:.2f} MPa")
    print(f"Desviación del conjunto: {resumen['desviacion_mpa']:.4f} MPa")

    # Umbral exclusivamente didáctico para practicar una segunda selección.
    # Igualarlo también selecciona el registro; no representa un límite de falla.
    umbral_mpa = 150.0
    alcanzan_umbral = resultado["esfuerzo_mpa"] >= umbral_mpa
    print("IDs con esfuerzo >= 150 MPa:", resultado["ids_validos"][alcanzan_umbral])

    if resultado["modulo_gpa"].size > 0:
        print("IDs utilizados para el módulo:", resultado["ids_modulo"])
        print("Módulos aparentes por observación en GPa:", resultado["modulo_gpa"])
        print(f"Módulo aparente medio: {np.mean(resultado['modulo_gpa']):.2f} GPa")
    else:
        print("Sin parejas positivas para estimar el módulo aparente.")

    # Estos estadísticos describen niveles de una rampa de carga, no la
    # variabilidad entre probetas. El ejemplo 16 sí usa ensayos independientes.
    print("La media y desviación describen esta rampa de carga.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError) as error:
        raise SystemExit(f"No se pudo analizar el ensayo: {error}")

# Comprobación manual: área=40 mm²; 8000/40=200 MPa; 0.100/100=0.001.
# Módulo aparente: 200/0.001=200000 MPa=200 GPa (solo en el tramo supuesto lineal).
# Resultado: 5 observaciones válidas, 3 por revisar, media=100 MPa, máximo=200 MPa.
# Los arreglos originales se conservan; no se leen ni modifican archivos CSV.
