# Problema: organizar un ensayo mediante magnitudes identificadas por nombre.
# Calcular el caudal de 24.5 L recolectados en 8 s y conservar el resultado.
ensayo = {"volumen_l": 24.5, "tiempo_s": 8.0}
ensayo["caudal_l_s"] = ensayo["volumen_l"] / ensayo["tiempo_s"]

print(f"Volumen: {ensayo['volumen_l']:.1f} L")
print(f"Tiempo: {ensayo['tiempo_s']:.1f} s")
print(f"Caudal: {ensayo['caudal_l_s']:.4f} L/s")