"""Pruebas reproducibles: python pruebas/verificar_dia8.py
Requiere NumPy. No modifica los códigos ni los CSV del curso.
"""
import contextlib
import io
import math
from pathlib import Path
import py_compile
import runpy
import statistics
import tempfile
import unittest
import warnings

import numpy as np

ORIGEN = Path(__file__).resolve().parents[1]
SCRIPTS = sorted(ORIGEN.glob("[0-9][0-9]_*.py"))


class PruebasDia8(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modulos = {}
        cls.salidas = {}
        # Ejecuta todos los archivos de lección, incluido main del integrador.
        # Cualquier advertencia o error aritmético de NumPy hace fallar la prueba.
        with warnings.catch_warnings(), np.errstate(all="raise"):
            warnings.simplefilter("error")
            for script in SCRIPTS:
                numero = int(script.name[:2])
                with contextlib.redirect_stdout(io.StringIO()) as salida:
                    cls.modulos[numero] = runpy.run_path(str(script), run_name="__main__")
                cls.salidas[numero] = salida.getvalue()

    def analizar(self, fuerzas, alargamientos, **geometria):
        parametros = {"ancho_mm": 20.0, "espesor_mm": 2.0, "longitud_mm": 100.0}
        parametros.update(geometria)
        with np.errstate(all="raise"), warnings.catch_warnings():
            warnings.simplefilter("error")
            return self.modulos[18]["analizar_ensayo"](fuerzas, alargamientos, **parametros)

    def test_01_compilacion_y_pares(self):
        self.assertEqual([int(p.name[:2]) for p in SCRIPTS], list(range(1, 19)))
        with tempfile.TemporaryDirectory(prefix="dia8_compilar_") as temporal:
            for script in SCRIPTS + [Path(__file__)]:
                with self.subTest(script=script.name):
                    py_compile.compile(
                        str(script), cfile=str(Path(temporal) / (script.stem + ".pyc")),
                        doraise=True,
                    )
            for numero, script in enumerate(SCRIPTS, start=1):
                sufijo = "_sintaxis.py" if numero % 2 else "_ap.py"
                self.assertTrue(script.name.endswith(sufijo))

    def test_02_ejecucion_de_todos_los_ejemplos(self):
        self.assertEqual(len(self.modulos), 18)
        for numero in range(1, 19):
            with self.subTest(numero=numero):
                self.assertTrue(self.salidas[numero].strip())
        self.assertIn("Observaciones válidas: 5", self.salidas[18])
        self.assertIn("Observaciones por revisar: 3", self.salidas[18])
        self.assertIn("Módulo aparente medio: 200.00 GPa", self.salidas[18])

    def test_03_creacion_secuencias_y_seleccion(self):
        self.assertEqual(self.modulos[1]["decimales"].dtype.kind, "f")
        self.assertEqual(self.modulos[1]["tabla"].shape, (2, 3))
        self.assertEqual(self.modulos[1]["tabla"].size, 6)
        self.assertEqual(self.modulos[2]["fuerza_n"].shape, (5,))
        self.assertEqual(self.modulos[2]["alargamiento_mm"][1], 0.025)
        np.testing.assert_array_equal(self.modulos[3]["indices"], [0, 2, 4])
        np.testing.assert_allclose(self.modulos[3]["puntos"], [0, 0.25, 0.5, 0.75, 1])
        np.testing.assert_array_equal(self.modulos[4]["tiempo_s"], [0, 10, 20, 30, 40])
        np.testing.assert_array_equal(
            self.modulos[4]["fuerza_objetivo_n"], [0, 2000, 4000, 6000, 8000]
        )
        self.assertIn("Del índice 1 al 3: [20. 30. 40.]", self.salidas[5])
        np.testing.assert_allclose(
            self.modulos[6]["tramo_central"],
            [[2000, 0.025], [4000, 0.050], [6000, 0.075]],
        )

    def test_04_vistas_y_copias(self):
        modulo = self.modulos[7]
        np.testing.assert_array_equal(modulo["original"], [11, 99, 30, 40])
        np.testing.assert_array_equal(modulo["copia"], [-5, 30])
        self.assertTrue(np.shares_memory(modulo["original"], modulo["vista"]))
        self.assertFalse(np.shares_memory(modulo["original"], modulo["copia"]))
        modulo = self.modulos[8]
        np.testing.assert_allclose(
            modulo["lectura_cruda_mm"], [0.010, 0.035, 0.060, 0.085, 0.110]
        )
        np.testing.assert_allclose(
            modulo["alargamiento_corregido_mm"], [0, 0.025, 0.050, 0.075, 0.100],
            atol=1e-14,
        )
        self.assertFalse(np.shares_memory(
            modulo["lectura_cruda_mm"], modulo["alargamiento_corregido_mm"]
        ))
        self.assertFalse(np.shares_memory(
            self.modulos[13]["valores"], self.modulos[13]["seleccion"]
        ))

    def test_05_calculos_de_las_aplicaciones(self):
        self.assertIn("Producto por posición: [ 2.  8. 18.]", self.salidas[9])
        self.assertIn("Cociente por posición: [2. 2. 2.]", self.salidas[9])
        np.testing.assert_allclose(
            self.modulos[10]["esfuerzo_mpa"], [0, 50, 100, 150, 200]
        )
        np.testing.assert_allclose(
            self.modulos[10]["deformacion"], [0, 0.00025, 0.0005, 0.00075, 0.001]
        )
        np.testing.assert_allclose(
            self.modulos[10]["deformacion_porcentaje"], [0, 0.025, 0.05, 0.075, 0.1]
        )
        self.assertIn("Raíces: [0. 1. 2. 3.]", self.salidas[11])
        np.testing.assert_allclose(self.modulos[12]["magnitud_n"], [500, 800, 500, 1000])
        np.testing.assert_allclose(
            self.modulos[12]["componente_x_absoluta_n"], [300, 0, 500, 600]
        )

    def test_06_mascaras_y_correspondencia(self):
        np.testing.assert_array_equal(self.modulos[13]["seleccion"], [0, 3, 6])
        np.testing.assert_array_equal(self.modulos[14]["ids_validos"], [1, 2, 3, 4, 5])
        np.testing.assert_allclose(
            self.modulos[14]["alargamientos_validos_mm"], [0, 0.025, 0.050, 0.075, 0.1]
        )
        resultado = self.analizar(
            [1000, np.nan, 3000, 4000, -1],
            [0.01, 0.02, np.inf, 0.04, 0.05],
        )
        np.testing.assert_array_equal(resultado["ids_validos"], [1, 4])
        np.testing.assert_array_equal(resultado["ids_revision"], [2, 3, 5])
        np.testing.assert_allclose(resultado["esfuerzo_mpa"], [25, 100])
        np.testing.assert_allclose(resultado["deformacion"], [0.0001, 0.0004])

    def test_07_estadisticos_con_referencia_independiente(self):
        esperados = [197.5, 200, 202.5, 200, 200]
        modulo = self.modulos[16]
        self.assertAlmostEqual(modulo["media_mpa"], statistics.mean(esperados))
        self.assertAlmostEqual(modulo["mediana_mpa"], statistics.median(esperados))
        self.assertEqual(modulo["minimo_mpa"], min(esperados))
        self.assertEqual(modulo["maximo_mpa"], max(esperados))
        self.assertEqual(modulo["amplitud_mpa"], 5)
        self.assertAlmostEqual(modulo["desviacion_mpa"], statistics.pstdev(esperados))
        self.assertAlmostEqual(
            modulo["desviacion_muestral_mpa"], statistics.stdev(esperados)
        )
        self.assertIn("Media de cada columna: [ 4. 20.]", self.salidas[15])
        self.assertIn("Media de cada fila: [ 6. 12. 18.]", self.salidas[15])
        np.testing.assert_array_equal(self.modulos[17]["transformados"], [3, 5, 7])
        self.assertEqual(self.modulos[17]["resumen"]["media"], 5)
        self.assertIsNone(self.modulos[17]["resumir"](np.array([])))

    def test_08_integrador_y_preservacion_de_entradas(self):
        fuerzas = np.array([0, 2000, 4000, 6000, 8000, np.nan, -500, 7000])
        alargamientos = np.array([0, 0.025, 0.050, 0.075, 0.100, 0.120, 0.005, np.inf])
        antes_f = fuerzas.copy()
        antes_a = alargamientos.copy()
        resultado = self.analizar(fuerzas, alargamientos)
        np.testing.assert_array_equal(fuerzas, antes_f)
        np.testing.assert_array_equal(alargamientos, antes_a)
        self.assertEqual(resultado["area_mm2"], 40)
        np.testing.assert_array_equal(resultado["ids_validos"], [1, 2, 3, 4, 5])
        np.testing.assert_array_equal(resultado["ids_revision"], [6, 7, 8])
        np.testing.assert_allclose(resultado["esfuerzo_mpa"], [0, 50, 100, 150, 200])
        np.testing.assert_allclose(resultado["modulo_gpa"], [200, 200, 200, 200])
        np.testing.assert_array_equal(resultado["ids_modulo"], [2, 3, 4, 5])
        self.assertAlmostEqual(resultado["resumen"]["media_mpa"], 100)
        self.assertAlmostEqual(resultado["resumen"]["desviacion_mpa"], math.sqrt(5000))
        # Se comprueba la inclusión de la frontera 150 MPa, no solo de 200.
        ids_umbral = resultado["ids_validos"][resultado["esfuerzo_mpa"] >= 150]
        np.testing.assert_array_equal(ids_umbral, [4, 5])
        segundo = self.analizar(fuerzas, alargamientos)
        np.testing.assert_array_equal(segundo["esfuerzo_mpa"], resultado["esfuerzo_mpa"])

    def test_09_vacios_invalidos_y_ceros(self):
        for fuerzas, alargamientos in (
            ([], []),
            ([np.nan, np.inf, -1, 1], [1, 1, 1, -1]),
        ):
            with self.subTest(fuerzas=fuerzas):
                resultado = self.analizar(fuerzas, alargamientos)
                self.assertEqual(resultado["esfuerzo_mpa"].size, 0)
                self.assertEqual(resultado["modulo_gpa"].size, 0)
                self.assertIsNone(resultado["resumen"])
        resultado = self.analizar([0], [0])
        self.assertEqual(resultado["ids_validos"].size, 1)
        self.assertEqual(resultado["resumen"]["desviacion_mpa"], 0)
        self.assertEqual(resultado["modulo_gpa"].size, 0)
        resultado = self.analizar([1000, 2000], [0, 0.025])
        np.testing.assert_array_equal(resultado["ids_modulo"], [2])
        self.assertEqual(resultado["ids_validos"].size, 2)

    def test_10_formas_y_geometria_invalidas(self):
        for fuerzas, alargamientos in (
            ([1, 2], [1]), ([[1, 2]], [[1, 2]]), (1, 1),
        ):
            with self.subTest(fuerzas=fuerzas):
                with self.assertRaises(ValueError):
                    self.analizar(fuerzas, alargamientos)
        for nombre in ("ancho_mm", "espesor_mm", "longitud_mm"):
            for valor in (0, -1, np.nan, np.inf):
                with self.subTest(nombre=nombre, valor=valor):
                    with self.assertRaises(ValueError):
                        self.analizar([1], [0.01], **{nombre: valor})

    def test_11_otro_escenario_con_calculo_manual(self):
        resultado = self.analizar(
            [500, 1000, 1500], [0.01, 0.02, 0.03],
            ancho_mm=10.0, espesor_mm=5.0, longitud_mm=200.0,
        )
        # A=50 mm²; esfuerzos 10/20/30 MPa; deformaciones 0.00005/0.0001/0.00015.
        np.testing.assert_allclose(resultado["esfuerzo_mpa"], [10, 20, 30])
        np.testing.assert_allclose(resultado["deformacion"], [0.00005, 0.0001, 0.00015])
        np.testing.assert_allclose(resultado["modulo_gpa"], [200, 200, 200])
        self.assertAlmostEqual(resultado["resumen"]["media_mpa"], 20)
        self.assertAlmostEqual(
            resultado["resumen"]["desviacion_mpa"], statistics.pstdev([10, 20, 30])
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
