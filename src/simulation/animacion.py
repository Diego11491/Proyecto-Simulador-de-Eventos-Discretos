"""Soporte conceptual para animación y visualización operativa.

La versión actual no anima clientes en tiempo real para no comprometer la
estabilidad de la exposición. En su lugar, muestra una visualización ejecutiva
con gráficos, tablas, diagrama de proceso y evolución de colas.
"""

ANIMATION_SCOPE = {
    "implementado": [
        "gráfico de espera por recursos",
        "evolución de colas",
        "diagrama de proceso",
        "diagrama temporal tipo Gantt",
    ],
    "extensible": [
        "clientes moviéndose",
        "semáforos de recursos",
        "colas animadas en tiempo real",
    ],
}
