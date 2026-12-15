# Convertir a metros dos dimensiones de un plano dadas en milímetros.
def convertir_mm_a_m(longitud_mm):
    """Convierte una longitud en milímetros a metros."""
    return longitud_mm / 1000


largo_m = convertir_mm_a_m(1250)
ancho_m = convertir_mm_a_m(850)

print(f"Largo: {largo_m:.2f} m")
print(f"Ancho: {ancho_m:.2f} m")