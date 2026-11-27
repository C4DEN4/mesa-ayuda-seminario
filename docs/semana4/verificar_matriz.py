"""Recalcula la matriz de diseño y falla si el documento contradice sus cifras."""

import json
import sys
from pathlib import Path

WEIGHTS = [5, 5, 4, 4, 2]
SCORES = {"A": [4, 5, 5, 4, 2], "B": [4, 4, 3, 5, 5], "C": [3, 2, 1, 3, 5]}


def calculate(weights):
    """Devuelve las sumas ponderadas de alternativas con los pesos indicados."""
    return {name: sum(w * s for w, s in zip(weights, scores, strict=True))
            for name, scores in SCORES.items()}


def verify(borrador=False):
    """Contrasta resultado y registro; lanza ValueError si la evidencia no coincide."""
    evidence = json.loads(Path(__file__).with_name("verificacion_matriz.json").read_text(
        encoding="utf-8"
    ))
    totals = calculate(WEIGHTS)
    expected = evidence["borrador"] if borrador else evidence["totales_corregidos"]
    if totals != expected:
        raise ValueError(f"Cifras redactadas {expected} contradicen el cálculo {totals}")
    print(json.dumps({"totales": totals, "crecimiento_peso_3": calculate([5, 5, 4, 4, 3]),
                      "crecimiento_peso_4": calculate([5, 5, 4, 4, 4])}, indent=2))


if __name__ == "__main__":
    verify(borrador="--borrador" in sys.argv)
