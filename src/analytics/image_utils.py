"""Utilidades de imagen usadas para reportes.

Pillow se usa para validar y preparar imágenes generadas por Matplotlib antes
de incluirlas en reportes ejecutivos.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from PIL import Image


def open_image_rgb(path: str | Path) -> Optional[Image.Image]:
    """Abre una imagen y la convierte a RGB de forma segura."""

    image_path = Path(path)
    if not image_path.exists():
        return None

    try:
        return Image.open(image_path).convert("RGB")
    except Exception:
        return None


def image_size(path: str | Path) -> tuple[int, int] | None:
    """Devuelve el tamaño de una imagen si puede leerse."""

    img = open_image_rgb(path)
    if img is None:
        return None
    return img.size
