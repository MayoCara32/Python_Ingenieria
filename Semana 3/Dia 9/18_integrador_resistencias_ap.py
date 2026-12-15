# Integrador: comparar corriente y potencia de dos resistencias ideales.
# Fuente continua de 0 a 12 V aplicada por separado a R=12 Ω y R=24 Ω.
# Resistencia constante, sin tolerancias de fabricación ni calentamiento.
# El umbral de 6 W es didáctico, no una especificación de seguridad.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def calcular_escenario(voltaje_v, resistencia_ohm):
    """Devuelve corriente y potencia para una serie ordenada de voltajes."""
    voltajes = np.array(voltaje_v, dtype=float, copy=True)
    if voltajes.ndim != 1 or voltajes.size == 0:
        raise ValueError("Se necesita una serie no vacía de voltajes.")
    if not np.all(np.isfinite(voltajes)) or np.any(voltajes < 0):
        raise ValueError("Los voltajes deben ser finitos y no negativos.")
    if np.any(np.diff(voltajes) < 0):
        raise ValueError("Ordena los voltajes de menor a mayor antes de unir puntos.")
    if not np.isfinite(resistencia_ohm) or resistencia_ohm <= 0:
        raise ValueError("La resistencia debe ser finita y positiva.")

    corriente_a = voltajes / resistencia_ohm
    potencia_w = voltajes * corriente_a
    return {"resistencia_ohm": resistencia_ohm,
            "corriente_a": corriente_a, "potencia_w": potencia_w}


def cumple_umbral(potencia_w, limite_w):
    """Devuelve una máscara; la igualdad con el umbral también cumple."""
    potencias = np.array(potencia_w, dtype=float)
    if potencias.ndim != 1 or potencias.size == 0:
        raise ValueError("Se necesita una serie no vacía de potencias.")
    if not np.all(np.isfinite(potencias)) or np.any(potencias < 0):
        raise ValueError("Las potencias deben ser finitas y no negativas.")
    if not np.isfinite(limite_w) or limite_w <= 0:
        raise ValueError("El umbral debe ser finito y positivo.")
    return potencias <= limite_w


def comprobar_referencias():
    # Se contrastan resultados, no solo el hecho de que el programa termine.
    voltajes = np.array([0, 3, 6, 9, 12], dtype=float)
    escenario_a = calcular_escenario(voltajes, 12.0)
    escenario_b = calcular_escenario(voltajes, 24.0)
    esperado_a = np.array([0, 0.75, 3.0, 6.75, 12.0])
    esperado_b = np.array([0, 0.375, 1.5, 3.375, 6.0])

    assert escenario_a["potencia_w"].shape == esperado_a.shape
    assert escenario_b["potencia_w"].shape == esperado_b.shape
    assert np.allclose(escenario_a["potencia_w"], esperado_a, rtol=1e-12, atol=1e-12)
    assert np.allclose(escenario_b["potencia_w"], esperado_b, rtol=1e-12, atol=1e-12)
    assert np.isclose(escenario_a["corriente_a"][-1], 1.0, rtol=1e-12, atol=1e-12)
    assert np.isclose(escenario_b["corriente_a"][-1], 0.5, rtol=1e-12, atol=1e-12)

    # Las tres situaciones junto al umbral son distintas y se prueban por separado.
    assert np.array_equal(cumple_umbral([5.9, 6.0, 6.1], 6.0), [True, True, False])
    assert calcular_escenario([0.0], 12.0)["potencia_w"][0] == 0.0
    try:
        calcular_escenario([12.0], 0.0)
    except ValueError:
        pass  # Rechazo esperado de un denominador cero.
    else:
        raise AssertionError("Se aceptó una resistencia cero.")


def crear_figura(voltaje_v, escenario_a, escenario_b, limite_w):
    figura, ejes = plt.subplots(
        1, 2, figsize=(11, 4.8), sharex=True, layout="constrained"
    )
    for escenario, color, estilo in [
        (escenario_a, "#176B87", "-"),
        (escenario_b, "#B45309", "--"),
    ]:
        etiqueta = f"R = {escenario['resistencia_ohm']:.0f} Ω"
        ejes[0].plot(voltaje_v, escenario["corriente_a"], color=color,
                     linestyle=estilo, linewidth=2, label=etiqueta)
        ejes[1].plot(voltaje_v, escenario["potencia_w"], color=color,
                     linestyle=estilo, linewidth=2, label=etiqueta)

    ejes[1].axhline(limite_w, color="#6B7280", linestyle=":",
                    label=f"Umbral didáctico: {limite_w:g} W")
    ejes[0].set_title("Corriente")
    ejes[1].set_title("Potencia disipada")
    ejes[0].set_ylabel("Corriente [A]")
    ejes[1].set_ylabel("Potencia [W]")
    for eje in ejes:
        eje.set_xlabel("Voltaje [V]")
        eje.grid(True, alpha=0.25)
        eje.legend(loc="upper left", fontsize=9)
    figura.suptitle("Dos escenarios óhmicos ideales | 0 a 12 V")
    return figura


def redactar_conclusion(voltaje_v, escenario_a, escenario_b, limite_w):
    voltaje_final = voltaje_v[-1]
    potencia_a = escenario_a["potencia_w"][-1]
    potencia_b = escenario_b["potencia_w"][-1]
    corriente_a = escenario_a["corriente_a"][-1]
    corriente_b = escenario_b["corriente_a"][-1]
    cumple_a = cumple_umbral(escenario_a["potencia_w"], limite_w)
    cumple_b = cumple_umbral(escenario_b["potencia_w"], limite_w)

    lineas = [
        "Comparación de dos escenarios óhmicos ideales",
        f"A {voltaje_final:.2f} V:",
        f"- R={escenario_a['resistencia_ohm']:g} Ω: {corriente_a:.2f} A y {potencia_a:.2f} W.",
        f"- R={escenario_b['resistencia_ohm']:g} Ω: {corriente_b:.2f} A y {potencia_b:.2f} W.",
    ]
    if potencia_a > 0:
        reduccion = (potencia_a - potencia_b) / potencia_a * 100
        lineas.append(f"Reducción de potencia de B respecto de A: {reduccion:.2f} %.")
    else:
        lineas.append("Sin reducción relativa: la potencia de referencia es cero.")

    lineas.extend([
        f"Umbral del ejercicio: {limite_w:g} W, incluyendo la igualdad.",
        f"En el último punto, A cumple: {bool(cumple_a[-1])}; B cumple: {bool(cumple_b[-1])}.",
        "A igual voltaje, duplicar la resistencia reduce corriente y potencia a la mitad.",
        "Supuestos: resistencias ideales constantes y fuente continua ideal.",
        "El modelo no incluye calentamiento ni tolerancias; no certifica un montaje real.",
    ])
    return "\n".join(lineas)


def main():
    # La validación usa if/raise; assert comprueba referencias de desarrollo.
    # Ejecutar SIN -O para que las comprobaciones con assert estén activas.
    comprobar_referencias()
    print("Referencias numéricas y casos frontera comprobados.")

    voltaje_v = np.linspace(0, 12, 121)
    escenario_a = calcular_escenario(voltaje_v, 12.0)
    escenario_b = calcular_escenario(voltaje_v, 24.0)
    limite_w = 6.0

    # Para estudiar ambas curvas se utilizan 121 puntos calculados, no medidos.
    figura = crear_figura(voltaje_v, escenario_a, escenario_b, limite_w)
    conclusion = redactar_conclusion(voltaje_v, escenario_a, escenario_b, limite_w)
    carpeta = Path(__file__).resolve().parent / "resultados"
    carpeta.mkdir(exist_ok=True)
    figura.savefig(carpeta / "18_comparacion_resistencias.png", dpi=180, bbox_inches="tight")
    figura.savefig(carpeta / "18_comparacion_resistencias.svg", bbox_inches="tight")
    (carpeta / "18_conclusion.txt").write_text(conclusion + "\n", encoding="utf-8")

    print(conclusion)
    print("Gráficas y conclusión guardadas en:", carpeta)
    plt.show()
    plt.close(figura)


if __name__ == "__main__":
    main()

# Referencia manual a 12 V: 12²/12=12 W y 12²/24=6 W; reducción relativa 50 %.
# La figura apoya la interpretación, pero no reemplaza las pruebas numéricas.
