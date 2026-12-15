# Problema: obtener la magnitud de una fuerza a partir de dos componentes.
# Cada posición corresponde a un estado estático de un banco mecánico.
# Las componentes x e y son perpendiculares y se expresan en newtons.
import numpy as np

fuerza_x_n = np.array([300, 0, -500, 600], dtype=float)
fuerza_y_n = np.array([400, 800, 0, 800], dtype=float)

if fuerza_x_n.shape != fuerza_y_n.shape:
    raise SystemExit("Debe existir una componente y por cada componente x.")

magnitud_n = np.sqrt(fuerza_x_n ** 2 + fuerza_y_n ** 2)
componente_x_absoluta_n = np.abs(fuerza_x_n)

print("Magnitud de la fuerza en N:", magnitud_n)
print("Magnitud de la componente x en N:", componente_x_absoluta_n)
# Resultado: 500, 800, 500 y 1000 N. El signo indica dirección de una componente.
# No se suman valores absolutos: la magnitud resulta del teorema de Pitágoras.
# La magnitud por sí sola no informa la dirección ni permite certificar un equipo.
