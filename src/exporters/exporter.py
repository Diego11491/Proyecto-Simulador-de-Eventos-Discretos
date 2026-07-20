"""Exportación de resultados para Excel, CSV y Power BI."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def export_powerbi_dataset(
    detail_df: pd.DataFrame,
    queue_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    stage_df: pd.DataFrame,
    demand_prediction_df: pd.DataFrame,
    genetic_optimization_df: pd.DataFrame,
    output_dir: str = "outputs",
) -> dict[str, str]:
    """Exporta todos los resultados del sistema.

    Se generan dos salidas:
    1. Carpeta específica de la ejecución.
    2. Carpeta fija `powerbi_dataset` para que Power BI pueda refrescar datos
       sin reconectarse a una ruta nueva cada vez.
    """

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    paths = {
        "detalle_entidades_csv": str(output / "detalle_entidades.csv"),
        "colas_tiempo_csv": str(output / "colas_tiempo.csv"),
        "resumen_corridas_csv": str(output / "resumen_corridas.csv"),
        "comparacion_servidores_csv": str(output / "comparacion_servidores.csv"),
        "detalle_etapas_csv": str(output / "detalle_etapas.csv"),
        "prediccion_demanda_csv": str(output / "prediccion_demanda.csv"),
        "optimizacion_genetica_csv": str(output / "optimizacion_genetica.csv"),
        "excel_powerbi": str(output / "simulacion_powerbi.xlsx"),
    }

    _write_csv_outputs(
        detail_df=detail_df,
        queue_df=queue_df,
        summary_df=summary_df,
        comparison_df=comparison_df,
        stage_df=stage_df,
        demand_prediction_df=demand_prediction_df,
        genetic_optimization_df=genetic_optimization_df,
        paths=paths,
    )

    _write_excel_output(
        detail_df=detail_df,
        queue_df=queue_df,
        summary_df=summary_df,
        comparison_df=comparison_df,
        stage_df=stage_df,
        demand_prediction_df=demand_prediction_df,
        genetic_optimization_df=genetic_optimization_df,
        excel_path=paths["excel_powerbi"],
    )

    fixed_paths = export_fixed_powerbi_dataset(
        detail_df=detail_df,
        queue_df=queue_df,
        summary_df=summary_df,
        comparison_df=comparison_df,
        stage_df=stage_df,
        demand_prediction_df=demand_prediction_df,
        genetic_optimization_df=genetic_optimization_df,
        output_dir=output_dir,
    )
    paths.update(fixed_paths)

    return paths


def _write_csv_outputs(
    detail_df: pd.DataFrame,
    queue_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    stage_df: pd.DataFrame,
    demand_prediction_df: pd.DataFrame,
    genetic_optimization_df: pd.DataFrame,
    paths: dict[str, str],
) -> None:
    """Guarda las tablas principales en CSV."""

    detail_df.to_csv(paths["detalle_entidades_csv"], index=False, encoding="utf-8-sig")
    queue_df.to_csv(paths["colas_tiempo_csv"], index=False, encoding="utf-8-sig")
    summary_df.to_csv(paths["resumen_corridas_csv"], index=False, encoding="utf-8-sig")
    comparison_df.to_csv(paths["comparacion_servidores_csv"], index=False, encoding="utf-8-sig")
    stage_df.to_csv(paths["detalle_etapas_csv"], index=False, encoding="utf-8-sig")
    demand_prediction_df.to_csv(paths["prediccion_demanda_csv"], index=False, encoding="utf-8-sig")
    genetic_optimization_df.to_csv(paths["optimizacion_genetica_csv"], index=False, encoding="utf-8-sig")


def _write_excel_output(
    detail_df: pd.DataFrame,
    queue_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    stage_df: pd.DataFrame,
    demand_prediction_df: pd.DataFrame,
    genetic_optimization_df: pd.DataFrame,
    excel_path: str,
) -> None:
    """Guarda el archivo Excel consolidado para Power BI."""

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        detail_df.to_excel(writer, sheet_name="detalle_entidades", index=False)
        queue_df.to_excel(writer, sheet_name="colas_tiempo", index=False)
        summary_df.to_excel(writer, sheet_name="resumen_corridas", index=False)
        comparison_df.to_excel(writer, sheet_name="comparacion_servidores", index=False)
        stage_df.to_excel(writer, sheet_name="detalle_etapas", index=False)
        demand_prediction_df.to_excel(writer, sheet_name="prediccion_demanda", index=False)
        genetic_optimization_df.to_excel(writer, sheet_name="optimizacion_genetica", index=False)


def export_fixed_powerbi_dataset(
    detail_df: pd.DataFrame,
    queue_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    comparison_df: pd.DataFrame,
    stage_df: pd.DataFrame,
    demand_prediction_df: pd.DataFrame,
    genetic_optimization_df: pd.DataFrame,
    output_dir: str,
) -> dict[str, str]:
    """Genera una carpeta fija para Power BI.

    Así Power BI puede conectarse una sola vez a `outputs/powerbi_dataset`
    y solo refrescar datos después de cada ejecución.
    """

    output = Path(output_dir)
    dataset_dir = output.parent / "powerbi_dataset"
    dataset_dir.mkdir(parents=True, exist_ok=True)

    paths = {
        "powerbi_dataset_dir": str(dataset_dir),
        "powerbi_dataset_resumen_csv": str(dataset_dir / "resumen_corridas.csv"),
        "powerbi_dataset_comparacion_csv": str(dataset_dir / "comparacion_servidores.csv"),
        "powerbi_dataset_detalle_csv": str(dataset_dir / "detalle_entidades.csv"),
        "powerbi_dataset_colas_csv": str(dataset_dir / "colas_tiempo.csv"),
        "powerbi_dataset_etapas_csv": str(dataset_dir / "detalle_etapas.csv"),
        "powerbi_dataset_excel": str(dataset_dir / "simulacion_powerbi.xlsx"),
        "powerbi_python_visual": str(dataset_dir / "powerbi_python_visual.py"),
        "powerbi_readme": str(dataset_dir / "README_POWERBI.md"),
    }

    detail_df.to_csv(paths["powerbi_dataset_detalle_csv"], index=False, encoding="utf-8-sig")
    queue_df.to_csv(paths["powerbi_dataset_colas_csv"], index=False, encoding="utf-8-sig")
    summary_df.to_csv(paths["powerbi_dataset_resumen_csv"], index=False, encoding="utf-8-sig")
    comparison_df.to_csv(paths["powerbi_dataset_comparacion_csv"], index=False, encoding="utf-8-sig")
    stage_df.to_csv(paths["powerbi_dataset_etapas_csv"], index=False, encoding="utf-8-sig")

    _write_excel_output(
        detail_df=detail_df,
        queue_df=queue_df,
        summary_df=summary_df,
        comparison_df=comparison_df,
        stage_df=stage_df,
        demand_prediction_df=demand_prediction_df,
        genetic_optimization_df=genetic_optimization_df,
        excel_path=paths["powerbi_dataset_excel"],
    )

    _write_powerbi_script(Path(paths["powerbi_python_visual"]))
    _write_powerbi_readme(Path(paths["powerbi_readme"]))

    return paths


def _write_powerbi_script(script_path: Path) -> None:
    """Crea un script de referencia para visual Python en Power BI."""

    script_content = """# Script de referencia para visual Python en Power BI
# Requiere una tabla con las columnas: servers y avg_wait_minutes_mean.
# En Power BI, agregue esas columnas al visual Python y pegue este código.

import matplotlib.pyplot as plt

df = dataset.sort_values("servers")

fig, ax = plt.subplots(figsize=(8, 4), facecolor="white")
ax.bar(df["servers"], df["avg_wait_minutes_mean"], color="#0F766E")
ax.set_title("Espera promedio por recursos disponibles")
ax.set_xlabel("Recursos disponibles")
ax.set_ylabel("Espera promedio (min)")
ax.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.show()
"""
    script_path.write_text(script_content, encoding="utf-8")


def _write_powerbi_readme(readme_path: Path) -> None:
    """Crea una guía rápida para conectar Power BI."""

    readme_content = """# Dataset Power BI del simulador

Esta carpeta contiene archivos fijos generados por la aplicación.
La idea es conectar Power BI a estos CSV/XLSX una sola vez y luego refrescar el dashboard.

## Tablas principales
- resumen_corridas.csv: KPIs por réplica.
- comparacion_servidores.csv: análisis de capacidad por recursos.
- detalle_entidades.csv: entidades atendidas y tiempos.
- detalle_etapas.csv: análisis por etapa del proceso.
- colas_tiempo.csv: evolución de colas en el tiempo.
- simulacion_powerbi.xlsx: archivo consolidado en Excel.

## Uso sugerido
1. Abrir Power BI Desktop.
2. Conectar a esta carpeta o a simulacion_powerbi.xlsx.
3. Crear relaciones entre escenario, réplicas, recursos y etapas.
4. Presionar Actualizar después de cada exportación del simulador.
"""
    readme_path.write_text(readme_content, encoding="utf-8")
