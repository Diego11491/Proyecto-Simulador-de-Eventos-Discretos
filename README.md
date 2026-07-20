# Sistema Profesional de Simulación de Eventos Discretos

Proyecto universitario desarrollado en **Python** para simular procesos de atención y producción mediante **SimPy**, con interfaz de escritorio en **PySide6**, análisis estadístico, gráficos ejecutivos, exportación para Power BI y reporte PDF automático.

El sistema permite seleccionar escenarios, ingresar parámetros, ejecutar réplicas de simulación, calcular estadísticas operativas, comparar configuraciones de recursos, aplicar predicción simple de demanda, ejecutar una optimización genética básica, exportar resultados a CSV/Excel, generar diagramas de proceso con NetworkX y producir reportes ejecutivos.

## Escenarios implementados

1. Banco: llegada → cola → caja → salida.
2. Hospital: recepción → triage → consultorio → laboratorio → farmacia → salida.
3. Fábrica: materia prima → corte → ensamblaje → control de calidad → empaque → salida.
4. Call Center: llamada → IVR → espera → operador → supervisor → fin.
5. Supermercado: ingreso → carrito → cola → caja → empaque → salida.
6. Empresa de impresiones: pedido → diseño → aprobación → impresión → secado → laminado → control de calidad → entrega.

## Herramientas utilizadas

| Herramienta | Uso |
|---|---|
| Python | Lenguaje principal |
| SimPy | Motor de simulación discreta |
| PySide6 | Interfaz gráfica de escritorio |
| NumPy | Aleatoriedad, predicción y algoritmo genético |
| Pandas | Organización y procesamiento de datos |
| Matplotlib | Gráficos ejecutivos y reporte PDF |
| NetworkX | Diagramas de flujo por escenario |
| OpenPyXL | Exportación Excel para Power BI |
| Pillow | Validación de imágenes para reportes |
| Power BI | Dashboard externo / análisis ejecutivo |

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar por consola

```bash
python run_cli.py
```

## Ejecutar interfaz gráfica

```bash
python run_gui.py
```

## Archivos generados por ejecución

Cada simulación crea una carpeta independiente en `outputs/ejecucion_FECHA_ESCENARIO/` con:

```text
detalle_entidades.csv
colas_tiempo.csv
resumen_corridas.csv
comparacion_servidores.csv
detalle_etapas.csv
prediccion_demanda.csv
optimizacion_genetica.csv
simulacion_powerbi.xlsx
espera_por_replica.png
comparacion_espera_servidores.png
utilizacion_servidores.png
histograma_esperas.png
colas_tiempo.png
gantt_etapas.png
diagrama_proceso.png
reporte_ejecutivo_simulacion.pdf
```

Además, se actualiza una carpeta fija:

```text
outputs/powerbi_dataset/
```

Esta carpeta sirve para conectar Power BI una sola vez y actualizar el dashboard después de cada simulación.

## Enfoque académico

El enfoque principal del proyecto es la **simulación de eventos discretos**. Las réplicas de simulación se usan para estabilizar resultados. La predicción de demanda, la optimización genética, los diagramas de proceso, el reporte PDF y la integración Power BI complementan el análisis para apoyar la toma de decisiones basada en evidencia.
