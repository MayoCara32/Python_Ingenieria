# Estimar el costo de recubrir un piso rectangular de 4 m por 3 m.
# El precio es de 180 MXN/m² y se excluyen desperdicio y mano de obra.
def calcular_area(largo_m, ancho_m):
    area = int(largo_m * ancho_m)
    return area


area_m2 = calcular_area(4.0, 3.0)
costo_mxn = area_m2 * 180.0
print("el tipo de dato de area es: ", type(area_m2))
print(f"Área: {area_m2:.2f} m²")
print(f"Costo de material: {costo_mxn:.2f} MXN")