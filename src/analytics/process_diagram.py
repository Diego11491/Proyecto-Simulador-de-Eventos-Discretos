"""Diagramas de flujo de procesos usando NetworkX.

Este módulo permite evidenciar visualmente el flujo de cada escenario.
NetworkX se usa para construir el grafo dirigido del proceso, mientras que
Matplotlib lo exporta como imagen PNG para el informe, la exposición y Power BI.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx


PROCESS_FLOWS: dict[str, list[str]] = {
    "banco": ["Llegada", "Cola", "Caja", "Salida"],
    "hospital": ["Recepción", "Triage", "Consultorio", "Laboratorio", "Farmacia", "Salida"],
    "fabrica": ["Materia prima", "Corte", "Ensamblaje", "Control calidad", "Empaque", "Salida"],
    "call_center": ["Llamada", "IVR", "Espera", "Operador", "Supervisor", "Fin"],
    "supermercado": ["Ingreso", "Carrito", "Cola", "Caja", "Empaque", "Salida"],
    "impresiones": [
        "Pedido",
        "Diseño",
        "Aprobación",
        "Impresión",
        "Secado",
        "Laminado",
        "Control calidad",
        "Entrega",
    ],
}


SCENARIO_TITLES: dict[str, str] = {
    "banco": "Flujo operativo - Banco",
    "hospital": "Flujo operativo - Hospital",
    "fabrica": "Flujo operativo - Fábrica",
    "call_center": "Flujo operativo - Call Center",
    "supermercado": "Flujo operativo - Supermercado",
    "impresiones": "Flujo operativo - Empresa de impresiones",
}


def get_process_flow(scenario: str) -> list[str]:
    """Devuelve las etapas visuales de un escenario."""

    return PROCESS_FLOWS.get(scenario, ["Inicio", "Proceso", "Salida"])


def build_process_graph(scenario: str) -> nx.DiGraph:
    """Construye un grafo dirigido del flujo operativo."""

    stages = get_process_flow(scenario)
    graph = nx.DiGraph()

    for stage in stages:
        graph.add_node(stage)

    for origin, target in zip(stages, stages[1:]):
        graph.add_edge(origin, target)

    return graph


def generate_process_diagram(scenario: str, output_path: str) -> str:
    """Genera un diagrama de proceso en PNG.

    El diagrama ayuda a sustentar que el simulador no solo calcula métricas,
    sino que modela un flujo de eventos discretos para cada escenario.
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    graph = build_process_graph(scenario)
    nodes = list(graph.nodes())

    # Posición horizontal para que sea fácil de leer en proyector.
    pos = {node: (index, 0) for index, node in enumerate(nodes)}

    fig_width = max(10.5, len(nodes) * 1.45)
    fig, ax = plt.subplots(figsize=(fig_width, 3.2), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    nx.draw_networkx_edges(
        graph,
        pos,
        ax=ax,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=18,
        width=2.2,
        edge_color="#0F766E",
        connectionstyle="arc3,rad=0.02",
    )

    nx.draw_networkx_nodes(
        graph,
        pos,
        ax=ax,
        node_color="#E0F2F1",
        edgecolors="#0F766E",
        linewidths=2.0,
        node_size=2700,
    )

    nx.draw_networkx_labels(
        graph,
        pos,
        ax=ax,
        font_size=9,
        font_weight="bold",
        font_color="#0F172A",
    )

    ax.set_title(
        SCENARIO_TITLES.get(scenario, "Flujo operativo"),
        fontsize=15,
        fontweight="bold",
        color="#0F172A",
        pad=16,
    )
    ax.text(
        0.5,
        -0.18,
        "Diagrama generado con NetworkX para representar eventos, etapas y flujo del proceso.",
        transform=ax.transAxes,
        ha="center",
        va="center",
        fontsize=10,
        color="#475569",
    )

    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor(), bbox_inches="tight")
    plt.close(fig)

    return output_path
