# Dataset Power BI del simulador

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
