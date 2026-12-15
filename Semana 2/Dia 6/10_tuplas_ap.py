# Calcular el desplazamiento por eje de un robot en un plano.
# Los puntos tienen formato (x, y), en mm y en el mismo marco de referencia.
def calcular_desplazamiento(origen_mm, destino_mm):
    """Devuelve los desplazamientos en X e Y, en milímetros."""
    x_inicial_mm, y_inicial_mm = origen_mm
    x_final_mm, y_final_mm = destino_mm
    return (x_final_mm - x_inicial_mm, y_final_mm - y_inicial_mm)


inicio_mm = (100, 50)
meta_mm = (160, 20)
dx_mm, dy_mm = calcular_desplazamiento(inicio_mm, meta_mm)

print(f"Desplazamiento X: {dx_mm} mm")
print(f"Desplazamiento Y: {dy_mm} mm")