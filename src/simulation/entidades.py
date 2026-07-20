"""Definición conceptual de entidades del simulador.

Este módulo documenta las entidades usadas por los escenarios solicitados.
El motor operativo las registra dinámicamente en los DataFrames de resultados.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EntityDefinition:
    """Representa una entidad que ingresa a un proceso simulado."""

    name: str
    description: str
    scenario: str


ENTITY_CATALOG = [
    EntityDefinition("Cliente", "Usuario atendido en caja o ventanilla.", "banco"),
    EntityDefinition("Paciente", "Persona que recorre etapas clínicas.", "hospital"),
    EntityDefinition("Pedido", "Orden de producción o impresión.", "impresiones"),
    EntityDefinition("Producto", "Unidad que recorre una línea productiva.", "fabrica"),
    EntityDefinition("Llamada", "Solicitud atendida por operadores.", "call_center"),
    EntityDefinition("Compra", "Cliente o carrito atendido en caja.", "supermercado"),
]
