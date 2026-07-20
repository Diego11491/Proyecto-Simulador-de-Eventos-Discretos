"""Generación de reporte ejecutivo PDF.

El reporte PDF resume la simulación, sus KPIs, gráficos principales,
diagrama de proceso y recomendación operativa. Se genera automáticamente
en cada ejecución para cubrir el requisito de reportes.
"""

from __future__ import annotations

from pathlib import Path
from textwrap import wrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import pandas as pd

from src.analytics.image_utils import open_image_rgb
from src.simulation.config import SCENARIO_LABELS, SimulationConfig


TEXT = "#0F172A"
MUTED = "#475569"
PRIMARY = "#0F766E"


def _add_wrapped_text(ax, text: str, x: float, y: float, width: int = 100, size: int = 11, color: str = TEXT) -> float:
    """Dibuja texto envuelto y devuelve la nueva posición vertical."""

    lines: list[str] = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
        else:
            lines.extend(wrap(paragraph, width=width))

    for line in lines:
        ax.text(x, y, line, transform=ax.transAxes, fontsize=size, color=color, va="top")
        y -= 0.045 if line else 0.025
    return y


def _new_text_page(title: str):
    fig, ax = plt.subplots(figsize=(11.69, 8.27), facecolor="#FFFFFF")
    ax.axis("off")
    ax.text(0.05, 0.94, title, fontsize=20, fontweight="bold", color=TEXT, transform=ax.transAxes)
    ax.plot([0.05, 0.95], [0.90, 0.90], color=PRIMARY, linewidth=2, transform=ax.transAxes)
    return fig, ax


def _add_image_page(pdf: PdfPages, title: str, image_path: str) -> None:
    image = open_image_rgb(image_path)
    if image is None:
        return

    fig, ax = plt.subplots(figsize=(11.69, 8.27), facecolor="#FFFFFF")
    ax.axis("off")
    ax.text(0.05, 0.94, title, fontsize=18, fontweight="bold", color=TEXT, transform=ax.transAxes)
    ax.plot([0.05, 0.95], [0.90, 0.90], color=PRIMARY, linewidth=2, transform=ax.transAxes)
    ax.imshow(image, extent=[0.05, 0.95, 0.10, 0.86], aspect="auto")
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)


def generate_pdf_report(
    config: SimulationConfig,
    executive_summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    recommendation: str,
    paths: dict[str, str],
    output_path: str,
) -> str:
    """Genera un reporte ejecutivo PDF de la simulación."""

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    scenario_name = SCENARIO_LABELS.get(config.scenario, config.scenario)
    summary = executive_summary_df.iloc[0].to_dict() if not executive_summary_df.empty else {}

    with PdfPages(output_path) as pdf:
        fig, ax = _new_text_page("Reporte ejecutivo de simulación")
        y = 0.84
        y = _add_wrapped_text(
            ax,
            f"Escenario analizado: {scenario_name}\n"
            f"Demanda usada: {config.arrivals_per_hour:.2f} entidades por hora\n"
            f"Tiempo promedio de atención: {config.service_mean_minutes:.2f} minutos\n"
            f"Recursos máximos evaluados: {config.servers}\n"
            f"Duración simulada: {config.duration_minutes} minutos\n"
            f"Réplicas ejecutadas: {config.replications}",
            0.06,
            y,
            width=105,
            size=12,
        )
        y -= 0.02
        y = _add_wrapped_text(ax, "KPIs principales", 0.06, y, width=105, size=14, color=PRIMARY)
        metrics = [
            ("Entidades atendidas promedio", summary.get("served_entities_mean", 0), "entidades"),
            ("Espera promedio", summary.get("avg_wait_minutes_mean", 0), "min"),
            ("Cola promedio", summary.get("avg_queue_length_mean", 0), "entidades"),
            ("Utilización promedio", summary.get("utilization_pct_mean", 0), "%"),
            ("Productividad por hora", summary.get("productivity_per_hour_mean", 0), "ent/h"),
        ]
        for name, value, unit in metrics:
            try:
                value_text = f"{float(value):.2f}"
            except Exception:
                value_text = str(value)
            y = _add_wrapped_text(ax, f"• {name}: {value_text} {unit}", 0.08, y, width=105, size=11, color=TEXT)

        y -= 0.02
        y = _add_wrapped_text(ax, "Recomendación operativa", 0.06, y, width=105, size=14, color=PRIMARY)
        _add_wrapped_text(ax, recommendation, 0.08, y, width=105, size=11, color=TEXT)
        pdf.savefig(fig, bbox_inches="tight")
        plt.close(fig)

        if not comparison_df.empty:
            fig, ax = _new_text_page("Análisis de capacidad")
            display_df = comparison_df[[
                "servers",
                "avg_wait_minutes_mean",
                "utilization_pct_mean",
                "productivity_per_hour_mean",
            ]].copy()
            display_df.columns = ["Recursos", "Espera promedio", "Utilización", "Productividad/h"]
            display_df["Espera promedio"] = display_df["Espera promedio"].map(lambda x: f"{float(x):.2f} min")
            display_df["Utilización"] = display_df["Utilización"].map(lambda x: f"{float(x):.2f}%")
            display_df["Productividad/h"] = display_df["Productividad/h"].map(lambda x: f"{float(x):.2f}")
            table = ax.table(
                cellText=display_df.values,
                colLabels=display_df.columns,
                cellLoc="center",
                colLoc="center",
                loc="center",
            )
            table.auto_set_font_size(False)
            table.set_fontsize(10)
            table.scale(1, 1.5)
            ax.text(
                0.06,
                0.80,
                "La tabla compara alternativas de recursos para identificar saturación, equilibrio u ociosidad.",
                transform=ax.transAxes,
                fontsize=11,
                color=MUTED,
            )
            pdf.savefig(fig, bbox_inches="tight")
            plt.close(fig)

        image_pages = [
            ("Impacto de recursos en la espera", paths.get("comparacion_espera_recursos_png") or paths.get("comparacion_espera_servidores_png")),
            ("Utilización promedio por recursos", paths.get("utilizacion_recursos_png") or paths.get("utilizacion_servidores_png")),
            ("Evolución de colas", paths.get("colas_tiempo_png")),
            ("Histograma de esperas", paths.get("histograma_esperas_png")),
            ("Diagrama de proceso", paths.get("diagrama_proceso_png")),
            ("Diagrama temporal tipo Gantt", paths.get("gantt_etapas_png")),
        ]
        for title, image_path in image_pages:
            if image_path:
                _add_image_page(pdf, title, image_path)

    return output_path
