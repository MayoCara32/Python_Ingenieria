"""Pruebas del Día 7. Ejecutar: python pruebas/verificar_dia7.py

Las pruebas funcionales usan copias temporales: no cambian el CSV de clase.
No se requieren paquetes externos. Este archivo no es parte de la numeración.
"""
import contextlib
import csv
import io
import os
from pathlib import Path
import py_compile
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ORIGEN = Path(__file__).resolve().parents[1]
SCRIPTS = sorted(ORIGEN.glob("[0-9][0-9]_*.py"))
CAMPOS = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
INICIALES = [
    ["M01", "Entrada", "7.2", "45.0", "2.1", "22.5"],
    ["M02", "Sedimentador", "7.0", "18.5", "4.8", "23.0"],
    ["M03", "Filtro", "7.1", "5.2", "6.1", "22.8"],
    ["M04", "Salida", "7.3", "2.8", "7.0", "22.2"],
]
FINALES = [
    INICIALES[0],
    ["M02", "Sedimentador", "7.0", "16.2", "4.8", "23.0"],
    INICIALES[2], INICIALES[3],
    ["M05", "Salida", "ERROR", "2.5", "7.2", "22.1"],
    ["M06", "Salida", "7.4", "", "7.5", "22.0"],
    ["M07", "Salida", "15.2", "1.8", "7.6", "22.1"],
]


class PruebasDia7(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory(prefix="dia7_")
        self.addCleanup(self.temporal.cleanup)
        self.raiz = Path(self.temporal.name)
        self.clase = self.raiz / "clase con espacios"
        self.clase.mkdir()
        self.otro_cwd = self.raiz / "otro directorio"
        self.otro_cwd.mkdir()
        self.scripts = {}
        for origen in SCRIPTS:
            destino = self.clase / origen.name
            shutil.copy2(origen, destino)
            self.scripts[int(origen.name[:2])] = destino
        self.csv = self.clase / "registro_ingenieria.csv"

    def ejecutar(self, numero, exito=True):
        entorno = os.environ.copy()
        entorno["PYTHONIOENCODING"] = "utf-8"
        resultado = subprocess.run(
            [sys.executable, "-B", str(self.scripts[numero])],
            cwd=self.otro_cwd, env=entorno, capture_output=True,
            text=True, encoding="utf-8", timeout=20,
        )
        detalle = resultado.stdout + resultado.stderr
        if exito:
            self.assertEqual(resultado.returncode, 0, detalle)
        else:
            self.assertNotEqual(resultado.returncode, 0, detalle)
        return detalle

    def leer(self):
        with self.csv.open(encoding="utf-8", newline="") as archivo:
            filas = list(csv.reader(archivo))
        self.assertEqual(filas[0], CAMPOS)
        self.assertEqual(filas.count(CAMPOS), 1)
        return filas[1:]

    def escribir(self, filas, campos=CAMPOS):
        with self.csv.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(campos)
            escritor.writerows(filas)

    def modulo(self, numero):
        return runpy.run_path(str(self.scripts[numero]), run_name="prueba_importacion")

    def test_01_numeracion_y_compilacion(self):
        self.assertEqual(sorted(self.scripts), list(range(1, 21)))
        for numero, script in self.scripts.items():
            with self.subTest(script=script.name):
                sufijo = "_sintaxis.py" if numero % 2 else "_ap.py"
                self.assertTrue(script.name.endswith(sufijo))
                py_compile.compile(
                    str(script), cfile=str(self.raiz / f"{numero}.pyc"), doraise=True
                )
        py_compile.compile(
            __file__, cfile=str(self.raiz / "pruebas.pyc"), doraise=True
        )

    def test_02_sintaxis_independiente_sin_csv(self):
        esperados = {
            1: "Carpeta, azul", 3: "Carpeta, azul", 5: "Tipo leído: str",
            7: "Filas agregadas: 2", 9: "A02,8", 11: "Filas eliminadas: 1",
            13: "Subtotal: 37.50", 15: "10.0 -> válido",
            17: "Promedio de valores aceptados: 7.25", 19: "Promedio válido: 5.50",
        }
        for numero, esperado in esperados.items():
            with self.subTest(numero=numero):
                self.assertIn(esperado, self.ejecutar(numero))
                self.assertFalse(self.csv.exists())
        self.assertEqual(list(self.raiz.rglob("*.csv")), [])

    def test_03_flujo_completo_y_estados_intermedios(self):
        inicial_bytes = None
        final_secuencial = None
        for numero in range(1, 21):
            with self.subTest(numero=numero):
                antes = self.csv.read_bytes() if self.csv.exists() else None
                salida = self.ejecutar(numero)
                despues = self.csv.read_bytes() if self.csv.exists() else None
                if numero % 2 or numero in (6, 14, 16, 18):
                    self.assertEqual(antes, despues, "El ejemplo alteró el CSV")
                if numero == 2:
                    self.assertEqual(self.leer(), INICIALES)
                    inicial_bytes = despues
                elif numero == 4:
                    self.assertEqual(despues, inicial_bytes)
                elif numero == 6:
                    self.assertIn("5.2 NTU", salida)
                elif numero == 8:
                    self.assertEqual(len(self.leer()), 8)
                    self.assertEqual(self.leer()[:4], INICIALES)
                elif numero == 10:
                    filas = self.leer()
                    self.assertEqual(len(filas), 8)
                    self.assertEqual(filas[1], FINALES[1])
                    self.assertEqual(filas[:1] + filas[2:4], INICIALES[:1] + INICIALES[2:])
                elif numero == 12:
                    self.assertEqual(self.leer(), FINALES)
                    final_secuencial = despues
                elif numero == 14:
                    self.assertIn("42.20 NTU (93.78 %)", salida)
                elif numero in (16, 18):
                    self.assertIn("Muestras válidas: 4. Muestras por revisar: 3.", salida)
                    self.assertIn("M05", salida)
                    self.assertIn("M06", salida)
                    self.assertIn("M07", salida)
                elif numero == 20:
                    self.assertEqual(self.leer(), FINALES)
                    self.assertEqual(despues, final_secuencial)
                    self.assertIn("17.30 NTU", salida)
        self.assertEqual(list(self.raiz.rglob("*.csv")), [self.csv])
        self.assertEqual(list(self.otro_cwd.iterdir()), [])

    def test_04_repeticion_de_operaciones(self):
        self.ejecutar(2)
        self.ejecutar(8)
        antes = self.csv.read_bytes()
        self.assertIn("Muestras agregadas: 0.", self.ejecutar(8))
        self.assertEqual(self.csv.read_bytes(), antes)
        self.ejecutar(10)
        antes = self.csv.read_bytes()
        self.ejecutar(10)
        self.assertEqual(self.csv.read_bytes(), antes)
        self.ejecutar(12)
        antes = self.csv.read_bytes()
        self.assertIn("Muestras eliminadas: 0.", self.ejecutar(12))
        self.assertEqual(self.csv.read_bytes(), antes)
        self.assertEqual(self.leer(), FINALES)

    def test_05_integrador_autonomo_y_repetible(self):
        self.ejecutar(20)
        primero = self.csv.read_bytes()
        self.assertEqual(self.leer(), FINALES)
        self.ejecutar(20)
        self.assertEqual(self.csv.read_bytes(), primero)

    def test_06_rechazo_antes_de_mutar(self):
        casos = [
            ("vacío", b""),
            ("encabezado incorrecto", b"id,valor\nM02,4\n"),
            ("encabezado duplicado", (",".join(CAMPOS[:-1] + ["ph"]) + "\n").encode()),
            ("fila corta", (",".join(CAMPOS) + "\nM02,Salida\n").encode()),
            ("fila larga", (",".join(CAMPOS) + "\nM02,Salida,7,2,3,4,extra\n").encode()),
            ("id vacío", (",".join(CAMPOS) + "\n,Salida,7,2,3,4\n").encode()),
            ("id repetido", (",".join(CAMPOS) + "\nM02,Salida,7,2,3,4\n" * 2).encode()),
            ("comillas sin cerrar", (",".join(CAMPOS) + '\nM02,"sin cierre\n').encode()),
        ]
        for numero in (8, 10, 12):
            for nombre, contenido in casos:
                with self.subTest(numero=numero, caso=nombre):
                    self.csv.write_bytes(contenido)
                    self.ejecutar(numero, exito=False)
                    self.assertEqual(self.csv.read_bytes(), contenido)
        self.escribir([INICIALES[0]])
        antes = self.csv.read_bytes()
        self.assertIn("sin coincidencias", self.ejecutar(10, exito=False))
        self.assertEqual(self.csv.read_bytes(), antes)
        self.assertIn("Muestras eliminadas: 0.", self.ejecutar(12))
        self.assertEqual(self.csv.read_bytes(), antes)

    def test_07_archivo_ausente(self):
        for numero in (6, 8, 10, 12, 14, 16, 18):
            with self.subTest(numero=numero):
                self.assertIn("Falta registro_ingenieria.csv", self.ejecutar(numero, exito=False))
                self.assertFalse(self.csv.exists())

    def test_08_fronteras_y_validacion_de_celdas(self):
        base = dict(zip(CAMPOS, INICIALES[0]))
        for numero in (16, 18, 20):
            validar = self.modulo(numero)["validar_muestra"]
            casos = [
                ({}, "incompleta"),
                ({**base, None: ["extra"]}, "campos adicionales"),
                ({**base, "ph": "ERROR"}, "dato no numérico"),
                ({**base, "ph": "-0.1"}, "fuera del intervalo"),
                ({**base, "ph": "14.1"}, "fuera del intervalo"),
                ({**base, "turbidez_ntu": "-1"}, "valor negativo"),
                ({**base, "oxigeno_mg_l": "-1"}, "valor negativo"),
            ]
            for campo in CAMPOS:
                for dato in ("", "   ", None):
                    casos.append(({**base, campo: dato}, "incompleta"))
                sin_campo = dict(base)
                del sin_campo[campo]
                casos.append((sin_campo, "incompleta"))
            for campo in CAMPOS[2:]:
                for dato in ("nan", "inf", "-inf"):
                    casos.append(({**base, campo: dato}, "valor no finito"))
            for muestra, esperado in casos:
                with self.subTest(numero=numero, muestra=muestra):
                    estado, turbidez = validar(muestra)
                    self.assertIn(esperado, estado)
                    self.assertIsNone(turbidez)
            for ph in ("0", "14", " 7.2 "):
                with self.subTest(numero=numero, frontera=ph):
                    estado, turbidez = validar({
                        **base, "ph": ph, "turbidez_ntu": "0",
                        "oxigeno_mg_l": "0", "temperatura_c": "-5",
                    })
                    self.assertEqual(estado, "válida")
                    self.assertEqual(turbidez, 0.0)

    def test_09_errores_de_archivo_controlados(self):
        casos = [
            (b"", "encabezado"),
            (b"id,valor\nM01,2\n", "encabezado"),
            (b"\xff\xfe\x80", "UTF-8"),
            ((",".join(CAMPOS) + '\nM01,"sin cierre\n').encode(), "Formato CSV"),
        ]
        for contenido, esperado in casos:
            with self.subTest(esperado=esperado):
                self.csv.write_bytes(contenido)
                salida = self.ejecutar(18, exito=False)
                self.assertIn(esperado, salida)
                self.assertNotIn("Traceback", salida)
                self.assertNotIn("Muestras válidas:", salida)
                self.assertEqual(self.csv.read_bytes(), contenido)
        # Simulación explícita; no cambia permisos reales del sistema.
        modulo = self.modulo(18)
        for error, esperado in (
            (PermissionError("simulado"), "permisos"),
            (OSError("simulado"), "No se pudo acceder"),
        ):
            with self.subTest(error=type(error).__name__):
                with patch.object(Path, "open", side_effect=error):
                    with self.assertRaisesRegex(SystemExit, esperado):
                        modulo["main"]()

    def test_10_continuar_tras_filas_invalidas_y_vacios(self):
        filas = [
            INICIALES[0],
            ["M05", "Salida", "ERROR", "2.5", "7.2", "22.1"],
            ["M06", "Salida"],
            ["M09", "Salida", "7", "3", "4", "22", "extra"],
            ["M10", "Salida", "7", "nan", "4", "22"],
            INICIALES[0],
            INICIALES[3],
        ]
        self.escribir(filas)
        antes = self.csv.read_bytes()
        for numero in (16, 18):
            salida = self.ejecutar(numero)
            self.assertIn("Muestras válidas: 2. Muestras por revisar: 5.", salida)
            self.assertIn("identificador repetido", salida)
            self.assertIn("M04", salida)
            self.assertEqual(self.csv.read_bytes(), antes)
        self.escribir([])
        for numero in (16, 18):
            self.assertIn("Muestras válidas: 0. Muestras por revisar: 0.", self.ejecutar(numero))
        self.escribir([FINALES[4]])
        for numero in (16, 18):
            self.assertIn("Muestras válidas: 0. Muestras por revisar: 1.", self.ejecutar(numero))
        resumen = self.modulo(20)["mostrar_resumen"]
        with contextlib.redirect_stdout(io.StringIO()) as salida:
            self.assertEqual(resumen([]), (0, 0, None))
            self.assertEqual(resumen([dict(zip(CAMPOS, FINALES[4]))]), (0, 1, None))
        self.assertIn("no se calcula el promedio", salida.getvalue())
        with contextlib.redirect_stdout(io.StringIO()):
            validas, revisar, promedio = resumen([dict(zip(CAMPOS, fila)) for fila in FINALES])
        self.assertEqual((validas, revisar), (4, 3))
        self.assertAlmostEqual(promedio, 17.3)

    def test_11_comas_acentos_y_ausencia_de_salto_final(self):
        filas = [fila.copy() for fila in INICIALES]
        filas[0][1] = 'Entrada, área "A"'
        self.escribir(filas)
        self.csv.write_bytes(self.csv.read_bytes().rstrip(b"\r\n"))
        self.ejecutar(8)
        self.assertEqual(len(self.leer()), 8)
        self.assertEqual(self.leer()[0], filas[0])
        self.ejecutar(10)
        self.ejecutar(12)
        self.assertEqual(len(self.leer()), 7)
        self.assertEqual(self.leer()[0], filas[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
