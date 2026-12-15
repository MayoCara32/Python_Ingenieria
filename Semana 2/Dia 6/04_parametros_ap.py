# Comparar la corriente de dos resistencias óhmicas conectadas,
# por separado, a una fuente ideal de 12 V. Las resistencias son positivas.
def mostrar_corriente(voltaje_v, resistencia_ohm):
    corriente_a = voltaje_v / resistencia_ohm
    print(f"Corriente: {corriente_a:.3f} A")


variable = mostrar_corriente(12.0, 120.0)
mostrar_corriente(resistencia_ohm=240.0, voltaje_v=12.0)