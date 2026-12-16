# Problema: decidir si un lote cabe en el tiempo disponible de una estación.
# El responsable necesita saber también cuánto tiempo sobra o falta.
requisitos = {
    "decisión": "Aceptar el lote si el tiempo requerido es menor o igual al disponible.",
    "entradas": "Piezas, preparación por lote, ciclo por pieza y tiempo disponible.",
    "salidas": "Tiempo requerido, margen con signo y decisión.",
    "supuestos": "Una estación, piezas en serie, ciclo constante y sin interrupciones.",
    "lote vacío": "Con cero piezas no se prepara la estación.",
    "alcance": "Evaluar cada lote por separado contra su propio tiempo disponible.",
}
for nombre, requisito in requisitos.items():
    print(f"{nombre}: {requisito}")

# Referencia acordada con el responsable: 10 piezas de 30 s y 2 min de
# preparación consumen 7 min. Con 7 min disponibles, el lote debe aceptarse.
