"""Control conceptual del reloj de simulación.

El reloj real de la simulación lo controla simpy.Environment. Este módulo se
incluye para documentar esa responsabilidad dentro de la arquitectura solicitada.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationClockInfo:
    unit: str = "minutos"
    mode: str = "avance por eventos discretos"
    description: str = (
        "El sistema no avanza segundo a segundo; SimPy mueve el reloj al siguiente "
        "evento relevante, como llegada, inicio de atención o salida."
    )
