# Script de referencia para visual Python en Power BI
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
