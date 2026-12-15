"""Verificación del Día 9: python pruebas/verificar_dia9.py
Las lecciones se ejecutan en copias temporales con renderizado Agg.
No requiere ventanas ni modifica las salidas de la carpeta de clase.
"""
import contextlib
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
import warnings
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ORIGEN = Path(__file__).resolve().parents[1]
SCRIPTS = sorted(ORIGEN.glob("[0-9][0-9]_*.py"))


class PruebasDia9(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporal = tempfile.TemporaryDirectory(prefix="dia9_")
        cls.addClassCleanup(cls.temporal.cleanup)
        cls.raiz = Path(cls.temporal.name)
        cls.clase = cls.raiz / "clase con espacios"
        cls.clase.mkdir()
        cls.scripts = {}
        cls.modulos = {}
        cls.salidas = {}
        cls.figuras = {}
        for origen in SCRIPTS:
            numero = int(origen.name[:2])
            script = cls.clase / origen.name
            shutil.copy2(origen, script)
            cls.scripts[numero] = script
            figuras = []

            def mostrar():
                for identificador in plt.get_fignums():
                    figura = plt.figure(identificador)
                    figura.canvas.draw()
                    figuras.append(figura)

            with warnings.catch_warnings(), np.errstate(all="raise"):
                warnings.simplefilter("error")
                with patch.object(plt, "show", side_effect=mostrar):
                    with contextlib.redirect_stdout(io.StringIO()) as salida:
                        cls.modulos[numero] = runpy.run_path(str(script), run_name="__main__")
            cls.salidas[numero] = salida.getvalue()
            cls.figuras[numero] = figuras
            if plt.get_fignums():
                raise RuntimeError(f"Figuras sin cerrar en {script.name}")

    def test_01_numeracion_y_compilacion(self):
        self.assertEqual(list(self.scripts), list(range(1, 19)))
        for numero, script in self.scripts.items():
            with self.subTest(script=script.name):
                sufijo = "_sintaxis.py" if numero % 2 else "_ap.py"
                self.assertTrue(script.name.endswith(sufijo))
                py_compile.compile(
                    str(script), cfile=str(self.raiz / f"{numero}.pyc"), doraise=True
                )
        py_compile.compile(__file__, cfile=str(self.raiz / "pruebas.pyc"), doraise=True)

    def test_02_ejecucion_y_figuras_renderizadas(self):
        self.assertEqual(len(self.modulos), 18)
        con_grafica = list(range(1, 11)) + [17, 18]
        for numero in range(1, 19):
            with self.subTest(numero=numero):
                self.assertEqual(len(self.figuras[numero]), int(numero in con_grafica))
        self.assertEqual(plt.get_fignums(), [])

    def test_03_titulos_unidades_y_leyendas(self):
        for numero, figuras in self.figuras.items():
            for figura in figuras:
                with self.subTest(numero=numero):
                    for eje in figura.axes:
                        self.assertTrue(eje.get_title())
                        self.assertTrue(eje.get_xlabel().endswith("]"))
                        self.assertTrue(eje.get_ylabel().endswith("]"))
                        self.assertIsNotNone(eje.get_legend())
                        self.assertGreater(len(eje.get_legend().get_texts()), 0)
                    if numero % 2 == 0:
                        self.assertIn("Voltaje [V]", figura.axes[0].get_xlabel())

    def test_04_datos_graficados_con_referencia(self):
        figura = self.figuras[4][0]
        lineas = figura.axes[0].lines
        np.testing.assert_allclose(lineas[0].get_ydata(), [0, 0.25, 0.5, 0.75, 1])
        np.testing.assert_allclose(lineas[1].get_ydata(), [0, 0.125, 0.25, 0.375, 0.5])
        self.assertNotEqual(lineas[0].get_linestyle(), lineas[1].get_linestyle())
        figura = self.figuras[18][0]
        self.assertEqual(len(figura.axes), 2)
        corriente, potencia = figura.axes
        self.assertEqual(len(corriente.lines), 2)
        self.assertEqual(len(potencia.lines), 3)
        self.assertAlmostEqual(corriente.lines[0].get_ydata()[-1], 1)
        self.assertAlmostEqual(corriente.lines[1].get_ydata()[-1], 0.5)
        self.assertAlmostEqual(potencia.lines[0].get_ydata()[-1], 12)
        self.assertAlmostEqual(potencia.lines[1].get_ydata()[-1], 6)
        np.testing.assert_allclose(potencia.lines[2].get_ydata(), [6, 6])
        self.assertIn("Umbral didáctico", potencia.lines[2].get_label())

    def test_05_modelo_y_puntos_simulados(self):
        modulo = self.modulos[6]
        np.testing.assert_allclose(modulo["diferencia_w"], [0, 0.05, -0.1, 0.05, -0.1], atol=1e-12)
        eje = self.figuras[6][0].axes[0]
        self.assertEqual(len(eje.lines), 1)
        self.assertEqual(len(eje.collections), 1)
        self.assertIn("simuladas", eje.collections[0].get_label())
        np.testing.assert_allclose(
            eje.collections[0].get_offsets()[:, 1], [0, 0.80, 2.90, 6.80, 11.90]
        )

    def test_06_exportaciones_png_y_svg(self):
        resultados = self.clase / "resultados"
        self.assertEqual(len(list(resultados.glob("*.png"))), 4)
        self.assertEqual(len(list(resultados.glob("*.svg"))), 3)
        for archivo in resultados.glob("*.png"):
            with self.subTest(archivo=archivo.name), Image.open(archivo) as imagen:
                self.assertGreaterEqual(imagen.width, 1000)
                self.assertGreaterEqual(imagen.height, 600)
                gris = imagen.convert("L")
                minimo, maximo = gris.getextrema()
                self.assertLess(minimo, 100)
                self.assertGreater(maximo, 240)
        for archivo in resultados.glob("*.svg"):
            with self.subTest(archivo=archivo.name):
                raiz = ET.parse(archivo).getroot()
                self.assertEqual(raiz.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertGreater(len(list(raiz.iter("{http://www.w3.org/2000/svg}path"))), 10)

    def test_07_calculo_escalar_y_vectorial(self):
        calcular = self.modulos[12]["calcular_resistencia"]
        self.assertEqual(calcular(12, 12), (1, 12))
        self.assertEqual(calcular(12, 24), (0.5, 6))
        self.assertEqual(calcular(0, 24), (0, 0))
        np.testing.assert_allclose(self.modulos[14]["potencia_w"], [0, 0.75, 3, 6.75, 12])
        analizar = self.modulos[18]["calcular_escenario"]
        voltajes = np.array([0, 2, 4, 6], dtype=float)
        original = voltajes.copy()
        resultado = analizar(voltajes, 8)
        np.testing.assert_allclose(resultado["corriente_a"], [0, 0.25, 0.5, 0.75])
        np.testing.assert_allclose(resultado["potencia_w"], [0, 0.5, 2, 4.5])
        np.testing.assert_array_equal(voltajes, original)
        self.modulos[18]["comprobar_referencias"]()

    def test_08_fronteras_y_rechazos_de_umbral(self):
        for numero in (16, 18):
            funcion = self.modulos[numero]["cumple_umbral"]
            np.testing.assert_array_equal(funcion([0, 5.9, 6, 6.1], 6), [True, True, True, False])
            for datos in ([], [-1], [np.nan], [np.inf], [[1, 2]]):
                with self.subTest(numero=numero, datos=datos):
                    with self.assertRaises(ValueError):
                        funcion(datos, 6)
            for limite in (0, -1, np.nan, np.inf):
                with self.subTest(numero=numero, limite=limite):
                    with self.assertRaises(ValueError):
                        funcion([1, 2], limite)

    def test_09_entradas_invalidas_del_modelo(self):
        calcular = self.modulos[18]["calcular_escenario"]
        for voltajes in ([], [-1], [np.nan], [np.inf], [[1, 2]], 1, [3, 2, 1]):
            with self.subTest(voltajes=voltajes):
                with self.assertRaises(ValueError):
                    calcular(voltajes, 12)
        for resistencia in (0, -1, np.nan, np.inf):
            with self.subTest(resistencia=resistencia):
                with self.assertRaises(ValueError):
                    calcular([0, 12], resistencia)
                with self.assertRaises(ValueError):
                    self.modulos[12]["calcular_resistencia"](12, resistencia)
        for voltaje in (-1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                self.modulos[12]["calcular_resistencia"](voltaje, 12)
        self.assertEqual(calcular([0], 12)["potencia_w"][0], 0)

    def test_10_assert_detecta_regresion(self):
        # Alteración deliberada SOLO de una copia temporal para verificar que
        # las referencias descubren un error real y no se limitan a imprimir OK.
        contenido = self.scripts[14].read_text(encoding="utf-8")
        alterado = contenido.replace(
            "potencia_w = voltaje_v * corriente_a",
            "potencia_w = voltaje_v * corriente_a + 0.1",
        )
        ruta = self.raiz / "14_alterado.py"
        ruta.write_text(alterado, encoding="utf-8")
        with self.assertRaises(AssertionError):
            runpy.run_path(str(ruta), run_name="__main__")
        self.assertIn("Fallo intencional", self.salidas[11])
        self.assertFalse(self.modulos[13]["resultado"] == 0.3)

    def test_11_validacion_activa_con_optimizacion(self):
        # -O elimina assert, pero no debe eliminar los controles de entrada.
        script = str(self.scripts[18])
        codigo = (
            "import runpy\n"
            f"m = runpy.run_path({script!r})\n"
            "try:\n"
            "    m['calcular_escenario']([12], 0)\n"
            "except ValueError:\n"
            "    print('VALIDACION_ACTIVA')\n"
            "else:\n"
            "    raise SystemExit('Se acepto resistencia cero')\n"
        )
        entorno = os.environ.copy()
        entorno["MPLBACKEND"] = "Agg"
        salida = subprocess.run(
            [sys.executable, "-B", "-O", "-c", codigo], cwd=self.raiz,
            capture_output=True, text=True, timeout=30, env=entorno,
        )
        self.assertEqual(salida.returncode, 0, salida.stderr)
        self.assertIn("VALIDACION_ACTIVA", salida.stdout)

    def test_12_conclusion_y_referencia_cero(self):
        texto = (self.clase / "resultados/18_conclusion.txt").read_text(encoding="utf-8")
        self.assertIn("12.00 W", texto)
        self.assertIn("6.00 W", texto)
        self.assertIn("50.00 %", texto)
        self.assertIn("A cumple: False; B cumple: True", texto)
        self.assertIn("Supuestos:", texto)
        modulo = self.modulos[18]
        cero_a = modulo["calcular_escenario"]([0], 12)
        cero_b = modulo["calcular_escenario"]([0], 24)
        with np.errstate(all="raise"):
            texto_cero = modulo["redactar_conclusion"]([0], cero_a, cero_b, 6)
        self.assertIn("potencia de referencia es cero", texto_cero)


if __name__ == "__main__":
    unittest.main(verbosity=2)
