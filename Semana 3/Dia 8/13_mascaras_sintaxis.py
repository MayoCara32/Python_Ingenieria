# Tema: comparar, combinar condiciones y seleccionar con una máscara booleana.
import numpy as np

valores = np.array([-2, 0, 3, 6, 10, np.nan, np.inf], dtype=float)
finitos = np.isfinite(valores)
en_intervalo = (valores >= 0) & (valores <= 6)
mascara = finitos & en_intervalo

print("Valores finitos:", finitos)
print("Máscara final:", mascara)
seleccion = valores[mascara]
print("Valores seleccionados:", seleccion)
print("Cantidad aceptada:", np.count_nonzero(mascara))
print("Alguno aceptado:", np.any(mascara))
print("Todos aceptados:", np.all(mascara))
print("Valores excluidos:", valores[~mascara])

# & significa Y por elemento, | significa O y ~ invierte una máscara.
# Cada comparación necesita paréntesis. and/or no combinan arreglos por elemento.
# if mascara es ambiguo con varios elementos: usa any, all o un conteo.
# La máscara debe corresponder a la forma del arreglo que se selecciona.
# La selección por máscara crea una copia; los datos originales se conservan.
# Atención: valores[mascara] = 0 sí modificaría el original por asignación.
# Prueba: usa límites 3 y 10 y verifica que ambos extremos queden incluidos.
