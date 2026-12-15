# Semana 3 · Datos técnicos y verificación

**La clase 7 se desarrolló en el chat y queda por incorporar a la carpeta del curso. Las clases 8 y 9 están pendientes de desarrollo.**

[[Planeacion-del-curso|Planeación]] · [[Avance-del-curso|Avance general]] · [[Memoria-del-curso|Memoria del curso]] · [[Semana 4/Avance semana 4|Semana 4]]

| Clase | Planeación | Evidencia y brecha | Estado |
| --- | --- | --- | --- |
| 7 | Leer CSV, separar encabezados, convertir datos y tratar errores con `try` y `except`. | La versión revisada de calidad del agua cubre estos puntos y añade creación y modificación de un mismo archivo. En la carpeta están los dos ejemplos iniciales que leen CSV. | Desarrollado en chat · Archivos por incorporar |
| 8 | Crear y seleccionar arreglos de NumPy, operar elemento a elemento y aplicar estadísticos básicos para obtener una magnitud derivada. | Queda por preparar el ejemplo con una serie de observaciones y la práctica de cálculo. | Pendiente |
| 9 | Graficar dos escenarios con Matplotlib y verificar resultados con `assert` y casos límite. | Quedan por preparar la gráfica con ejes, unidades, título y leyenda, las pruebas y el ejercicio de interpretación. | Pendiente |

## Clase 7 revisada

El chat **Desarrollar curso Python** documenta una clase sobre registros de calidad del agua con un solo archivo, `registro_ingenieria.csv`. Se acordó empezar por la escritura desde diccionarios y trabajar sobre el mismo CSV en los ejercicios posteriores.

1. Crear el archivo con encabezados y registros a partir de diccionarios mediante `csv.DictWriter`.
2. Mostrar la escritura a partir de filas en listas mediante `csv.writer` y leer por nombre de columna con `csv.DictReader`.
3. Consultar registros y agregar mediciones en modo de anexado (`"a"`).
4. Actualizar o eliminar registros cargándolos a una lista y reescribiendo el mismo CSV.
5. Convertir datos numéricos y tratar errores de archivo con `try` y `except`. Identificar filas incompletas y valores no numéricos, no finitos o fuera del rango físico. Continuar con las filas válidas.

El material del chat reporta ejemplos desde `01_crear_csv_diccionarios.py` hasta `08_consulta_segura.py` y cierra con `09_integrador_csv.py`. Los scripts de esa versión y el CSV de trabajo quedaron sin localizar en la carpeta del curso. Esta nota conserva la secuencia y el alcance para retomar la clase.

## Ejemplos iniciales guardados

Rutas desde la carpeta `Python para ingenieros`.

- `Códigos/Semana 3/Dia 7/01_Archivos_csv.py` lee filas de `lecturas_tunel.csv`.
- `Códigos/Semana 3/Dia 7/02_archivos_csv_ap.py` toma la primera fila como encabezado y muestra valores de `vibracion.csv`.
- Los dos CSV referenciados quedaron sin localizar en la carpeta del curso. La revisión de estos ejemplos se hizo por lectura de código.
