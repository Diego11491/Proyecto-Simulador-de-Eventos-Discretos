"""Eventos considerados por el sistema de simulación.

SimPy administra los eventos a través del entorno de simulación. Este módulo
sirve como capa documental y extensible para eventos operativos.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EventDefinition:
    name: str
    description: str
    implemented: bool


EVENT_CATALOG = [
    EventDefinition("Llegada", "Ingreso de una entidad al sistema.", True),
    EventDefinition("Inicio de atención", "Momento en que una entidad toma un recurso.", True),
    EventDefinition("Salida", "Finalización del flujo de una entidad.", True),
    EventDefinition("Falla", "Interrupción temporal de un recurso.", False),
    EventDefinition("Reparación", "Restablecimiento del recurso después de una falla.", False),
    EventDefinition("Mantenimiento", "Pausa programada de capacidad.", False),
    EventDefinition("Cambio de turno", "Variación de capacidad por horario.", False),
]
