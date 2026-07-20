# Mejoras finales integradas

Esta versión agrega mejoras para cubrir mejor el alcance solicitado por el docente:

- Reporte ejecutivo PDF automático.
- Diagramas de proceso generados con NetworkX.
- Uso de Pillow para validar imágenes incluidas en reportes.
- Nuevos gráficos: histograma de esperas, evolución de colas y Gantt por etapas.
- Dataset fijo para Power BI en `outputs/powerbi_dataset/`.
- Módulos documentales de compatibilidad: `entidades.py`, `recursos.py`, `eventos.py`, `reloj.py`, `reportes.py` y `animacion.py`.

## Nota de alcance

La animación en tiempo real de entidades no se implementa como movimiento físico dentro de la ventana, porque se priorizó estabilidad para la exposición. En su lugar, la herramienta presenta visualizaciones ejecutivas y exportables: gráficos, diagrama de proceso, evolución de colas y reporte PDF.
