# Comparar energía y costo de dos equipos en un turno de 5 horas.
# Potencia constante de 1.2 y 0.9 kW. Tarifa de ejemplo de 2.50 MXN/kWh.
def calcular_energia(potencia_kw, horas):
    """Devuelve la energía consumida en kWh a potencia constante."""
    return potencia_kw * horas


def calcular_costo(energia_kwh, tarifa_mxn_kwh):
    """Devuelve el costo en MXN para una tarifa fija por kWh."""
    return energia_kwh * tarifa_mxn_kwh


horas_turno = 5
tarifa_mxn_kwh = 2.50

energia_a_kwh = calcular_energia(1.2, horas_turno)
energia_b_kwh = calcular_energia(0.9, horas_turno)
costo_a_mxn = calcular_costo(energia_a_kwh, tarifa_mxn_kwh)
costo_b_mxn = calcular_costo(energia_b_kwh, tarifa_mxn_kwh)

print(f"Equipo A: {energia_a_kwh:.2f} kWh, {costo_a_mxn:.2f} MXN")
print(f"Equipo B: {energia_b_kwh:.2f} kWh, {costo_b_mxn:.2f} MXN")
print(f"Diferencia de costo: {costo_a_mxn - costo_b_mxn:.2f} MXN")