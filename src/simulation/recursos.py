"""Catálogo conceptual de recursos de simulación.

En SimPy los recursos se implementan con simpy.Resource. Este archivo ayuda a
explicar qué representa cada recurso a nivel de negocio.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResourceDefinition:
    name: str
    description: str
    examples: str


RESOURCE_CATALOG = [
    ResourceDefinition("Servidor", "Capacidad genérica de atención.", "cajero, médico, operador, máquina"),
    ResourceDefinition("Caja", "Punto de atención en banco o supermercado.", "ventanilla, caja de pago"),
    ResourceDefinition("Impresora", "Equipo productivo para pedidos de impresión.", "plotter, impresora industrial"),
    ResourceDefinition("Operador", "Agente que atiende solicitudes.", "call center, soporte"),
    ResourceDefinition("Consultorio", "Recurso clínico limitado.", "médico, sala, equipo"),
    ResourceDefinition("Máquina", "Recurso productivo industrial.", "corte, ensamblaje, empaque"),
]
