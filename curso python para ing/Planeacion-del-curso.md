# Planeación del curso Python para ingenieros

Adaptación a Markdown de [Propuesta de curso.docx](https://chatgpt.com/library?file_id=libfile_3ca03c3dbbcc8191a1ce523bbb64f55d&account_id=personal), elaborada por Marcos Guillermo Castrejón Ramírez para Escudería Fénix, UPIITA, Instituto Politécnico Nacional. El [[Avance-del-curso|seguimiento del curso]] reúne el estado de los materiales. La [[Memoria-del-curso|memoria]] recoge los acuerdos posteriores de los chats del proyecto.

## Presentación

| Concepto | Descripción |
| --- | --- |
| Nombre | Python para ingenieros |
| Duración declarada | 1 mes, 20 horas |
| Nivel | Certificación |
| Modalidad | En línea |
| Público | Estudiantes de distintas ramas de ingeniería que comienzan a programar |
| Sesiones | 12 clases en cuatro semanas, de martes a jueves, de 1:00 a 2:30 p. m. |
| Fecha de inicio | Por definir en la propuesta |

Cada sesión combina explicación breve, práctica guiada en un contexto de ingeniería y revisión de resultados. El curso avanza desde la formulación de problemas y los fundamentos de Python hasta el manejo de datos, la verificación y la comunicación con tablas o gráficas. El proyecto final consiste en resolver un problema acotado y explicar los resultados, los supuestos y las limitaciones.

> [!note] Duración por confirmar
> La ficha de la propuesta indica 20 horas. Las 12 sesiones de 90 minutos suman 18 horas. La propuesta no asigna las dos horas restantes.

## Justificación

La propuesta vincula el uso de Python con cálculos, análisis de datos y decisiones de ingeniería. Cita una consulta del IMCO donde el 82 % de los empleadores prevé acelerar la automatización de tareas y el 93 % espera que aumente la importancia de las habilidades en IA y datos. Estas cifras corresponden a expectativas de los empleadores consultados.

El curso prioriza definir entradas y unidades, formular algoritmos, trabajar con datos, detectar errores y explicar resultados. La propuesta relaciona estas habilidades con los resultados formativos de ABET relativos a resolver problemas, realizar experimentos, interpretar datos y usar herramientas modernas. La secuencia toma como referencia el temario inicial PCEP y materiales introductorios de Python, con una introducción a NumPy y Matplotlib.

## Objetivo general

Desarrollar en los estudiantes la capacidad de emplear Python como herramienta para analizar y resolver problemas de ingeniería, mediante el pensamiento computacional, la programación y la interpretación crítica de resultados en contextos de distintas especialidades.

## Contenido temático

1. **Fundamentos de Python y formulación de problemas.** Entradas, salidas, variables, unidades y supuestos. Entorno, estructura de un programa, instrucciones, comentarios y `print()`. Tipos básicos, operadores, precedencia, conversión y módulo `math`. Comparaciones, lógica booleana y estructuras `if`, `elif` y `else`.
2. **Algoritmos y organización del código.** Iteración con `for` y `while`, contadores, acumuladores y criterios de parada. Creación, acceso y recorrido de listas y diccionarios, con operaciones de resumen. Funciones, parámetros, valores de retorno, reutilización, documentación breve y descomposición de soluciones.
3. **Tratamiento y comunicación de datos.** Lectura de CSV, encabezados y conversión numérica. Validación de entradas y manejo básico de excepciones. Arreglos de NumPy y operaciones elemento a elemento. Gráficas con Matplotlib con variables, ejes, unidades, título y leyenda. Pruebas con valores de referencia y `assert`.
4. **Aplicación a problemas de ingeniería.** Alcance, requisitos, variables y fuente de datos. Modelo computacional sencillo y supuestos. Integración, depuración y comprobación. Interpretación y comunicación de resultados y límites del modelo.

## Programa por sesión

### Semana 1 · Del problema técnico al programa

Fundamentos de programación y decisiones. [[Semana 1/Avance semana 1|Ver avance de la semana]].

| Clase | Temas | Actividad y evidencia prevista |
| --- | --- | --- |
| 1 · Martes | Problema, entradas, salidas y entorno de trabajo. Instrucciones, comentarios, variables y `print()`. | Descomponer un cálculo de consumo o caudal e identificar magnitudes y unidades. |
| 2 · Miércoles | `int`, `float` y `str`. Operadores, precedencia, conversiones, importación de `math`, formato y precisión básica. | Programar un cálculo con unidades y contrastarlo con un resultado manual. |
| 3 · Jueves | Comparaciones, expresiones lógicas, `if`, `elif` y `else`, rangos válidos y decisiones según especificaciones. | Clasificar mediciones como aceptables o fuera de límite y probar casos frontera. |

### Semana 2 · Algoritmos reutilizables y datos

Iteración, colecciones y funciones. [[Semana 2/Avance semana 2|Ver avance de la semana]].

| Clase | Temas | Actividad y evidencia prevista |
| --- | --- | --- |
| 4 · Martes | `for`, `while`, `range()`, acumuladores, contadores y criterios de parada. | Calcular un total o promedio con mediciones sucesivas. |
| 5 · Miércoles | Listas, índices y recorridos, diccionarios para etiquetar magnitudes, y `sum()`, `min()`, `max()` y `len()`. | Organizar datos de sensores o producción y obtener indicadores simples. |
| 6 · Jueves | Definición de funciones, parámetros, `return`, documentación breve y descomposición en pasos. | Convertir un cálculo repetido en funciones para comparar dos escenarios. |

### Semana 3 · Datos técnicos y verificación

Archivos, arreglos y comunicación de resultados. [[Semana 3/Avance semana 3|Ver avance de la semana]].

| Clase | Temas | Actividad y evidencia prevista |
| --- | --- | --- |
| 7 · Martes | Lectura de CSV con la biblioteca estándar, encabezados, conversión numérica y tratamiento de errores con `try` y `except`. | Leer una tabla pequeña de mediciones y detectar registros incompletos o inválidos. |
| 8 · Miércoles | Creación y selección de arreglos de NumPy, operaciones elemento a elemento y estadísticos básicos. | Calcular una magnitud derivada para una serie de observaciones. |
| 9 · Jueves | Gráficas con Matplotlib, ejes, unidades, título y leyenda. Pruebas con `assert` y casos límite. | Graficar dos escenarios, verificar resultados y redactar una conclusión sustentada. |

### Semana 4 · Proyecto integrador de ingeniería

Diseño, implementación y presentación. [[Semana 4/Avance semana 4|Ver avance de la semana]].

| Clase | Temas | Actividad y evidencia prevista |
| --- | --- | --- |
| 10 · Martes | Problema acotado, variables, unidades, supuestos, fuente de datos, entradas, salidas y casos de prueba. | Entregar un esquema del algoritmo y una primera versión del programa. |
| 11 · Miércoles | Integración de funciones, datos y visualización, depuración y comparación con cálculo manual o referencia. | Entregar una versión funcional con resultados verificables. |
| 12 · Jueves | Presentación de la solución, resultados y límites del modelo, revisión del código y retroalimentación. | Entregar código, datos de ejemplo y una síntesis técnica de una página. |

## Requerimientos técnicos

- Visual Studio Code, en cualquier versión según la propuesta.
- Python 3 como intérprete.
- Git para el control de versiones.
- Cuenta institucional de GitHub.

## Modelo financiero propuesto

Cuota de recuperación de **$200 MXN por participante**, con un mínimo propuesto de **30 estudiantes matriculados sin beca**. La propuesta plantea promocionar el curso para alcanzar la matrícula requerida.

| Distribución | Destinatario | Uso previsto |
| --- | --- | --- |
| 30 % | IEEE | Recuperación de recursos invertidos y recaudación para eventos de la rama estudiantil. |
| 70 % | Profesor | Horas de clase, desarrollo de material y asesoría a estudiantes. |

## Programa de becas

Se proponen **25 becas de cobertura total**. La distribución es de 10 para la comunidad general, 5 para la comunidad IEEE y 10 para la comunidad de Escudería Fénix.

- Cumplir con el 100 % de asistencia y con las tareas propuestas en clase.
- Obtener calificación aprobatoria en todas las tareas.
- Obtener calificación aprobatoria en el proyecto final.

## Evaluación registrada para el curso

El registro de desarrollo del curso establece **70 % prácticas y 30 % proyecto**. Esta ponderación figura en `progreso_curso.md`.
