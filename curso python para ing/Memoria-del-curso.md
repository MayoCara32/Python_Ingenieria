# Memoria del curso Python para ingenieros

Consulta esta nota junto con la [[Planeacion-del-curso|planeación]] y el [[Avance-del-curso|avance]]. Aquí se reúnen los acuerdos de los chats del proyecto que sirven para preparar las siguientes sesiones de Escudería Fénix.

## Referencia del proyecto Python

- La mayoría de los estudiantes comienza desde cero en programación y tiene conocimientos matemáticos avanzados. Se usa Visual Studio Code.
- El curso es en línea y se distribuye en cuatro semanas, con sesiones de 90 minutos los martes, miércoles y jueves. La evaluación se reparte en **70 % prácticas y 30 % proyecto integrador**.
- El instructor prepara el código antes de cada clase, explica visualmente el problema y el procedimiento y ejecuta el programa durante la sesión. Cada tema nuevo se apoya en los que los estudiantes ya conocen.
- Cada clase contempla un reto diario. El curso cierra con un proyecto aplicado a un problema de ingeniería.

### Bibliografía de apoyo

Títulos registrados en el chat como fuentes para explicar los temas y complementar el temario.

| Obra | Autor o edición compartidos |
| --- | --- |
| *Applied Numerical Methods with Python for Engineers and Scientists* | Steven C. Chapra |
| *Numerical Methods in Engineering with Python* | Jaan Kiusalaas |
| *Python for Scientists* | 3.ª edición |
| *Effective Computation in Physics* | Anthony Scopatz y Kathryn D. Huff |
| *Python con Aplicaciones a las Matemáticas, Ingeniería y Finanzas* | Autor y edición por confirmar |

## Desarrollar curso Python

Antes de preparar una clase, consultar el temario, el avance de la semana y los temas ya vistos. Usar fuentes fiables y sustentar las decisiones técnicas en los datos disponibles.

1. Desarrollar los conceptos de cada tema.
2. Incluir un código de sintaxis y explicarlo. Añadir un código aplicado a ingeniería con comentarios en los pasos relevantes.
3. Cerrar con un ejemplo integrador que combine los temas de la sesión.
4. Resumir lo aprendido y cómo se conecta con la siguiente clase.

El código debe ser ejecutable, legible y fácil de ampliar, con comentarios breves donde aportan información y sin emojis.

| Clase | Decisión del chat | Dónde retomar |
| --- | --- | --- |
| 1–4 | Usar cálculos y decisiones sobre caudal y llenado para dar continuidad a los primeros ejercicios. | [[Semana 1/Avance semana 1\|Semana 1]] y [[Semana 2/Avance semana 2\|Semana 2]] |
| 5 | Incluir `break` y `continue` en los ciclos. La guía conserva un integrador de ensayos de llenado. | [[Semana 2/Avance semana 2\|Semana 2]] |
| 6 | Incluir tuplas y conjuntos junto con funciones. Desde esta sesión, variar las aplicaciones de ingeniería entre clases. El integrador compara estaciones de manufactura. | [[Semana 2/Avance semana 2\|Semana 2]] |
| 7 | Usar el mismo CSV durante toda la clase. Empezar con la creación a partir de diccionarios y seguir con listas, lectura, consulta y modificación. El caso desarrollado usa datos de calidad del agua. | [[Semana 3/Avance semana 3\|Semana 3]] |

## Generar retos diarios

Entregar un reto por día en un solo bloque listo para copiar a Google Classroom. Abrir con un **planteamiento breve** del problema y continuar con los **recursos permitidos y las restricciones**. Pedir únicamente herramientas que los alumnos ya vieron. Indicar el archivo o la evidencia que se solicita cuando corresponda.

| Día | Reto recuperado | Habilidad que refuerza |
| --- | --- | --- |
| 1 | Calcular el caudal de una bomba que entrega 18 L en 6 s, el tiempo para llenar 150 L y el volumen entregado en 20 s. | Variables, comentarios, operaciones básicas y `print()`. Entradas fijas y comprobación manual. |
| 2 | Estimar el costo energético de operar una bomba y explicar cómo cambia al duplicar las horas de uso. | `input()`, conversiones, operaciones en secuencia y formato de resultados. |
| 3 | Decidir si una bomba puede encenderse según nivel, temperatura y suministro eléctrico. Validar la entrada y explicar la causa de un bloqueo. | Comparaciones, lógica y condicionales. Límites de operación de nivel menor a 90 % y temperatura menor a 70 °C. |
| 4 | Monitorear cinco lecturas con `for` y simular el llenado de un depósito con `while` y límite de pasos. | `range()`, contadores, acumuladores, promedio y criterios de parada. |
| 5 | Registrar hasta diez temperaturas, omitir valores fuera de rango y detener la captura ante una señal de parada o una lectura crítica. Resumir las lecturas válidas. | Listas, diccionarios, `len()`, `sum()`, `min()`, `max()`, `break` y `continue`. |
| 6 | Comparar dos bancos de prueba para una resistencia. Revisar corriente, potencia y materiales disponibles. | Funciones con parámetros y `return`, tuplas para las fuentes y conjuntos para los materiales. |

## Definir formato visual

Preparar **dos imágenes horizontales por día** para Google Classroom. Usar formato **16:9**, resolución de referencia **1920 × 1080 px** y el **día y tema** visibles en cada pieza. Revisar ortografía, legibilidad y consistencia tipográfica antes de entregar.

1. **Problema y procedimiento.** Presentar el contexto de ingeniería, los datos, la incógnita, las fórmulas con unidades y los pasos de resolución.
2. **Conceptos y sintaxis.** Explicar los conceptos de la sesión y mostrar la sintaxis que se utiliza en el programa, con ejemplos breves del mismo contexto.

La paleta acordada combina azul oscuro `#14213D`, verde azulado `#17A2A4`, blanco `#FFFFFF` y naranja `#FCA311`.

El día 1 tiene dos piezas registradas. La primera plantea el llenado de 120 L a partir de una medición de 24 L en 8 s. La segunda repasa instrucciones, comentarios, variables y `print()`. En el historial disponible figuran solicitudes para los días 2 a 6. La disponibilidad de las imágenes finales de esos días y su publicación en Classroom quedan por verificar.

## Fuentes del proyecto

- **Referencia del proyecto Python** — nivel de entrada, metodología, evaluación y bibliografía.
- **Desarrollar curso Python** — formato de desarrollo, cambios de las clases 5 a 7 y materiales preparados.
- **Generar retos diarios** — requisitos de Classroom y enunciados de los retos 1 a 6.
- **Definir formato visual** — formato, estructura y paleta de las piezas, y registro del día 1.
- **Propuesta de curso.docx** y **progreso_curso.md** — base del temario y seguimiento de materiales. El [[Avance-del-curso|avance general]] enlaza la revisión por semana.
