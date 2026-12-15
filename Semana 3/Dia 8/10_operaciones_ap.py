# Problema: calcular esfuerzo y deformación ingenieriles de cinco observaciones.
# Probeta rectangular: ancho 20 mm, espesor 2 mm y longitud inicial 100 mm.
# Supuestos: carga axial uniforme, sección inicial constante y pequeñas deformaciones.
import numpy as np

fuerza_n = np.array([0, 2000, 4000, 6000, 8000], dtype=float)
alargamiento_mm = np.array([0, 0.025, 0.050, 0.075, 0.100], dtype=float)
ancho_mm = 20.0
espesor_mm = 2.0
longitud_inicial_mm = 100.0
area_mm2 = ancho_mm * espesor_mm

if fuerza_n.ndim != 1 or fuerza_n.shape != alargamiento_mm.shape:
    raise SystemExit("Las observaciones deben ser dos series de la misma forma.")
if area_mm2 <= 0 or longitud_inicial_mm <= 0:
    raise SystemExit("El área y la longitud inicial deben ser positivas.")

# Esfuerzo = fuerza / área; 1 N/mm² equivale a 1 MPa.
esfuerzo_mpa = fuerza_n / area_mm2
# Deformación = alargamiento / longitud inicial: es una razón sin unidades.
deformacion = alargamiento_mm / longitud_inicial_mm
deformacion_porcentaje = deformacion * 100

print(f"Área inicial: {area_mm2:.1f} mm²")
print("Esfuerzos en MPa:", esfuerzo_mpa)
print("Deformaciones:", deformacion)
print("Deformaciones en %:", deformacion_porcentaje)

# Resultado: esfuerzos 0, 50, 100, 150, 200 MPa; deformación máxima 0.1 %.
# Un arreglo no reconoce unidades: dividir N entre mm² exige etiquetar MPa.
