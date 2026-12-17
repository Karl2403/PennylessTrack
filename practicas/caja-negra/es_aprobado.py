"""Función bajo prueba para la práctica de caja negra (PE y AVL).

Especificación (supuestos explícitos, ya que el enunciado no los fija):
  - Entrada: nota decimal en el rango cerrado [0, 10].
  - Salida: True (APROBADO) si nota >= 5; False (SUSPENSO) si nota < 5.
  - Entrada fuera de rango o no numérica -> ValueError / TypeError.
"""
import math


def es_aprobado(nota: float) -> bool:
    if isinstance(nota, bool) or not isinstance(nota, (int, float)):
        raise TypeError("la nota debe ser numérica")
    if math.isnan(nota) or nota < 0 or nota > 10:
        raise ValueError("la nota debe estar entre 0 y 10")
    return nota >= 5
