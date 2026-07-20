"""Generación de gráficos del sistema.

Los gráficos se diseñan con estilo claro para mejorar su lectura en proyector
y reforzar la presentación ejecutiva del proyecto.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


PRIMARY = "#0F766E"
PRIMARY_DARK = "#0D9488"
TEXT = "#0F172A"
MUTED = "#475569"
GRID = "#CBD5E1"
WARN = "#F59E0B"
BAD = "#DC2626"
GOOD = "#16A34A"


def _prepare_axes(ax, title: str, xlabel: str = "", ylabel: str = "") -> None:
    """Aplica un estilo ejecutivo común a todos los gráficos."""

    ax.set_title(title, color=TEXT, fontsize=15, fontweight="bold", pad=16)
    if xlabel:
        ax.set_xlabel(xlabel, color="#334155", fontsize=12, labelpad=10)
    if ylabel:
        ax.set_ylabel(ylabel, color="#334155", fontsize=12, labelpad=10)
    ax.tick_params(axis="x", colors="#334155", labelsize=10)
    ax.tick_params(axis="y", colors="#334155", labelsize=10)
    ax.grid(True, axis="y", alpha=0.28, color="#94A3B8")
    for spine in ax.spines.values():
        spine.set_color(GRID)


def plot_wait_by_replication(summary_df: pd.DataFrame, output_path: str) -> str:
    """Grafica la espera promedio por réplica."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    ax.plot(
        summary_df["replication"],
        summary_df["avg_wait_minutes"],
        marker="o",
        linewidth=2.0,
        color=PRIMARY,
        markerfacecolor="#E0F2F1",
        markeredgecolor=PRIMARY,
    )
    _prepare_axes(ax, "Espera promedio por réplica", "Réplica", "Espera promedio (min)")

    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_server_wait_comparison(comparison_df: pd.DataFrame, output_path: str) -> str:
    """Genera un gráfico claro de espera promedio por recursos.

    Esta versión está pensada para exposición en proyector y lectura ejecutiva.
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    df = comparison_df.copy().sort_values("servers")
    servers = df["servers"].astype(int).tolist()
    waits = df["avg_wait_minutes_mean"].astype(float).tolist()

    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    bars = ax.bar(
        servers,
        waits,
        color=PRIMARY,
        edgecolor=PRIMARY_DARK,
        linewidth=1.3,
        width=0.55,
    )

    _prepare_axes(
        ax,
        "Espera promedio según recursos disponibles",
        "Recursos disponibles",
        "Espera promedio (min)",
    )
    ax.set_xticks(servers)

    if len(servers) == 1:
        ax.set_xlim(servers[0] - 0.6, servers[0] + 0.6)
    elif servers:
        ax.set_xlim(min(servers) - 0.6, max(servers) + 0.6)

    max_wait = max(waits) if waits else 0
    if max_wait > 0:
        ax.set_ylim(0, max_wait * 1.22)

    for bar, wait in zip(bars, waits):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + (max_wait * 0.03 if max_wait > 0 else 0.5),
            f"{wait:.2f} min",
            ha="center",
            va="bottom",
            color=TEXT,
            fontsize=11,
            fontweight="bold",
            bbox={
                "boxstyle": "round,pad=0.25",
                "facecolor": "#E0F2F1",
                "edgecolor": PRIMARY,
                "alpha": 0.95,
            },
        )

    if max_wait > 60:
        ax.text(
            0.98,
            0.92,
            "Alta espera = posible saturación",
            transform=ax.transAxes,
            ha="right",
            va="center",
            color="#92400E",
            fontsize=11,
            fontweight="bold",
            bbox={
                "boxstyle": "round,pad=0.35",
                "facecolor": "#FEF3C7",
                "edgecolor": WARN,
                "alpha": 0.98,
            },
        )

    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_server_utilization_comparison(comparison_df: pd.DataFrame, output_path: str) -> str:
    """Grafica la utilización promedio por recursos."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df = comparison_df.copy().sort_values("servers")
    servers = df["servers"].astype(int).tolist()

    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    ax.plot(
        servers,
        df["utilization_pct_mean"],
        marker="o",
        linewidth=2.5,
        color=PRIMARY,
        markerfacecolor="#E0F2F1",
        markeredgecolor=PRIMARY,
    )
    ax.axhspan(40, 90, color="#DCFCE7", alpha=0.45, label="Rango operativo sugerido")
    ax.set_xticks(servers)
    ax.set_ylim(0, 105)
    _prepare_axes(ax, "Utilización promedio por recursos", "Recursos disponibles", "Utilización (%)")
    ax.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_wait_histogram(detail_df: pd.DataFrame, output_path: str) -> str:
    """Genera un histograma de tiempos de espera."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    if detail_df.empty or "wait_minutes" not in detail_df.columns:
        ax.text(0.5, 0.5, "Sin datos de espera", ha="center", va="center", color=MUTED)
    else:
        ax.hist(detail_df["wait_minutes"], bins=20, color=PRIMARY, edgecolor="#FFFFFF", alpha=0.92)

    _prepare_axes(ax, "Histograma de tiempos de espera", "Espera (min)", "Frecuencia")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_queue_timeline(queue_df: pd.DataFrame, output_path: str) -> str:
    """Grafica la evolución promedio de colas en el tiempo."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    if queue_df.empty:
        ax.text(0.5, 0.5, "Sin datos de colas", ha="center", va="center", color=MUTED)
    else:
        temp = (
            queue_df.groupby("time_minute", as_index=False)["queue_length"]
            .mean()
            .sort_values("time_minute")
        )
        ax.plot(temp["time_minute"], temp["queue_length"], color=PRIMARY, linewidth=2.2)
        ax.fill_between(temp["time_minute"], temp["queue_length"], color="#CCFBF1", alpha=0.65)

    _prepare_axes(ax, "Evolución promedio de colas", "Minuto de simulación", "Entidades en cola")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_stage_gantt(stage_df: pd.DataFrame, output_path: str, max_entities: int = 12) -> str:
    """Genera un diagrama tipo Gantt con las primeras entidades atendidas."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(11.2, 5.2), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    required = {"entity_id", "stage", "stage_start", "stage_end"}
    if stage_df.empty or not required.issubset(stage_df.columns):
        ax.text(0.5, 0.5, "Sin datos suficientes para Gantt", ha="center", va="center", color=MUTED)
    else:
        df = stage_df.copy().sort_values(["entity_id", "stage_start"])
        entity_ids = df["entity_id"].drop_duplicates().head(max_entities).tolist()
        df = df[df["entity_id"].isin(entity_ids)]

        stages = list(df["stage"].drop_duplicates())
        stage_to_y = {stage: index for index, stage in enumerate(stages)}

        for _, row in df.iterrows():
            y = stage_to_y[row["stage"]]
            start = float(row["stage_start"])
            end = float(row["stage_end"])
            width = max(0.01, end - start)
            ax.barh(y, width, left=start, height=0.42, color=PRIMARY, alpha=0.72, edgecolor=PRIMARY_DARK)

        ax.set_yticks(list(stage_to_y.values()))
        ax.set_yticklabels(list(stage_to_y.keys()), color="#334155")
        ax.invert_yaxis()

    _prepare_axes(ax, "Diagrama temporal tipo Gantt por etapas", "Minuto de simulación", "Etapa")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def plot_genetic_optimization(optimization_df: pd.DataFrame, output_path: str) -> str:
    """Grafica la evolución del algoritmo genético."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10.8, 4.8), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    if optimization_df.empty:
        ax.text(0.5, 0.5, "Optimización genética no activada", ha="center", va="center", color=MUTED)
    else:
        best_by_generation = optimization_df.groupby("generation")["fitness_cost"].min().reset_index()
        ax.plot(
            best_by_generation["generation"],
            best_by_generation["fitness_cost"],
            marker="o",
            linewidth=2.3,
            color=PRIMARY,
        )

    _prepare_axes(ax, "Evolución del algoritmo genético", "Generación", "Mejor costo fitness")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    return output_path


def generate_all_charts(
    summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    optimization_df: pd.DataFrame,
    output_dir: str = "outputs",
    detail_df: pd.DataFrame | None = None,
    queue_df: pd.DataFrame | None = None,
    stage_df: pd.DataFrame | None = None,
) -> dict[str, str]:
    """Genera todos los gráficos principales del simulador."""

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    if detail_df is None:
        detail_df = pd.DataFrame()
    if queue_df is None:
        queue_df = pd.DataFrame()
    if stage_df is None:
        stage_df = pd.DataFrame()

    paths = {
        "espera_por_replica_png": str(output / "espera_por_replica.png"),
        "comparacion_espera_recursos_png": str(output / "comparacion_espera_servidores.png"),
        "utilizacion_recursos_png": str(output / "utilizacion_servidores.png"),
        "histograma_esperas_png": str(output / "histograma_esperas.png"),
        "colas_tiempo_png": str(output / "colas_tiempo.png"),
        "gantt_etapas_png": str(output / "gantt_etapas.png"),
    }

    plot_wait_by_replication(summary_df, paths["espera_por_replica_png"])
    plot_server_wait_comparison(comparison_df, paths["comparacion_espera_recursos_png"])
    plot_server_utilization_comparison(comparison_df, paths["utilizacion_recursos_png"])
    plot_wait_histogram(detail_df, paths["histograma_esperas_png"])
    plot_queue_timeline(queue_df, paths["colas_tiempo_png"])
    plot_stage_gantt(stage_df, paths["gantt_etapas_png"])

    if not optimization_df.empty:
        paths["optimizacion_genetica_png"] = str(output / "optimizacion_genetica.png")
        plot_genetic_optimization(optimization_df, paths["optimizacion_genetica_png"])

    return paths
