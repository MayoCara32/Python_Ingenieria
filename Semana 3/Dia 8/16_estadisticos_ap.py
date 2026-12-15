# Problema: resumir el esfuerzo máximo observado en cinco ensayos independientes.
# Se usa la misma sección inicial de 40 mm² y el mismo procedimiento de ensayo.
# La dispersión describe estas observaciones; no certifica resistencia del material.
import numpy as np

fuerza_maxima_n = np.array([7900, 8000, 8100, 8000, 8000], dtype=float)
area_mm2 = 40.0
esfuerzo_maximo_mpa = fuerza_maxima_n / area_mm2

if esfuerzo_maximo_mpa.size == 0 or not np.all(np.isfinite(esfuerzo_maximo_mpa)):
    raise SystemExit("Se necesitan esfuerzos finitos para obtener el resumen.")

media_mpa = np.mean(esfuerzo_maximo_mpa)
mediana_mpa = np.median(esfuerzo_maximo_mpa)
minimo_mpa = np.min(esfuerzo_maximo_mpa)
maximo_mpa = np.max(esfuerzo_maximo_mpa)
amplitud_mpa = np.ptp(esfuerzo_maximo_mpa)
desviacion_mpa = np.std(esfuerzo_maximo_mpa, ddof=0)

print("Esfuerzos máximos observados en MPa:", esfuerzo_maximo_mpa)
print(f"Media: {media_mpa:.2f} MPa; mediana: {mediana_mpa:.2f} MPa")
print(f"Mínimo: {minimo_mpa:.2f} MPa; máximo: {maximo_mpa:.2f} MPa")
print(f"Amplitud: {amplitud_mpa:.2f} MPa")
print(f"Desviación del conjunto (N): {desviacion_mpa:.4f} MPa")

if esfuerzo_maximo_mpa.size >= 2:
    desviacion_muestral_mpa = np.std(esfuerzo_maximo_mpa, ddof=1)
    print(f"Desviación muestral (N-1): {desviacion_muestral_mpa:.4f} MPa")
else:
    print("Se necesitan dos observaciones para la desviación muestral.")

# Resultado: media y mediana 200 MPa, mínimo 197.5, máximo 202.5, amplitud 5.
# Desviaciones: 1.5811 MPa (N) y 1.7678 MPa (N-1).
# No se promedian fuerzas y alargamientos juntos: tienen unidades distintas.
