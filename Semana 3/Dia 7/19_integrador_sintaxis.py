# Integrador de sintaxis: ciclo completo de una tabla genérica en memoria.
# Reúne funciones, parámetros y return (Día 6) con las operaciones CSV del Día 7.
# No contiene un problema de ingeniería ni modifica registro_ingenieria.csv.
import csv
import math
from io import StringIO

CAMPOS = ["codigo", "valor"]


def guardar(archivo, registros):
    # Recibir el archivo como parámetro permite reutilizarlo sin crear otro.
    archivo.seek(0)
    archivo.truncate(0)
    escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
    escritor.writeheader()
    escritor.writerows(registros)


def leer(archivo):
    archivo.seek(0)
    return list(csv.DictReader(archivo, strict=True))


with StringIO(newline="") as archivo:
    # 1. Crear desde diccionarios.
    iniciales = [{"codigo": "A01", "valor": 3}, {"codigo": "A02", "valor": 5}]
    guardar(archivo, iniciales)

    # 2. Alternativa desde listas: reemplazar con la MISMA tabla, no anexarla.
    archivo.seek(0)
    archivo.truncate(0)
    escritor = csv.writer(archivo)
    escritor.writerow(CAMPOS)
    escritor.writerows([["A01", 3], ["A02", 5]])

    # 3. Leer y acceder por nombre.
    registros = leer(archivo)
    print("Primer código:", registros[0]["codigo"])

    # 4. Agregar. La tabla ya tiene encabezado.
    archivo.seek(0, 2)
    csv.writer(archivo).writerows([["A03", "ERROR"], ["A04", 3]])

    # 5. Actualizar y persistir antes de la operación siguiente.
    registros = leer(archivo)
    for registro in registros:
        if registro["codigo"] == "A02":
            registro["valor"] = "8"
    guardar(archivo, registros)

    # 6. Eliminar por criterio y guardar las filas restantes.
    restantes = []
    for registro in leer(archivo):
        if registro["codigo"] != "A04":
            restantes.append(registro)
    guardar(archivo, restantes)

    # 7-9. Convertir, validar y continuar cuando una celda no es numérica.
    valores = []
    for registro in leer(archivo):
        try:
            numero = float(registro["valor"])
        except ValueError:
            print(registro["codigo"], "requiere revisión")
            continue
        if not math.isfinite(numero) or numero < 0:
            print(registro["codigo"], "fuera del dominio permitido")
            continue
        valores.append(numero)

    if valores:
        print(f"Promedio válido: {sum(valores) / len(valores):.2f}")
    else:
        print("Sin valores válidos; no se calcula un promedio.")

    print("Tabla final:")
    print(archivo.getvalue())

# Resultado: A01=3, A02=8, A03=ERROR; promedio válido 5.50.
# La captura inválida se conserva: excluir del cálculo no significa eliminar.
