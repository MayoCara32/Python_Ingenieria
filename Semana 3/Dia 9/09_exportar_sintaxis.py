# Tema: guardar una figura en formato raster y vectorial.
from pathlib import Path
import matplotlib.pyplot as plt

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o", label="Serie genérica")
eje.set_xlabel("Variable x [-]")
eje.set_ylabel("Variable y [-]")
eje.set_title("Figura exportada")
eje.legend()

# La ruta se calcula junto al script, independientemente del directorio de trabajo.
carpeta = Path(__file__).resolve().parent / "resultados"
carpeta.mkdir(exist_ok=True)
ruta_png = carpeta / "09_ejemplo.png"
ruta_svg = carpeta / "09_ejemplo.svg"
figura.savefig(ruta_png, dpi=160, bbox_inches="tight")
figura.savefig(ruta_svg, bbox_inches="tight")

# PNG almacena píxeles; SVG conserva trazos vectoriales de este tipo de gráfica.
# dpi controla la resolución raster; figsize establece el tamaño de la figura.
# Guarda ANTES de show: al cerrar una ventana puede perderse la figura activa.
# Usamos figura.savefig para indicar explícitamente cuál queremos exportar.
plt.show()
plt.close(figura)
print("Guardados:", ruta_png.name, "y", ruta_svg.name)
# Al repetir se reemplazan únicamente estas salidas con el mismo nombre.
