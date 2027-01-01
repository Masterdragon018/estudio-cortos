#!/usr/bin/env python3
"""Lista los videos del estudio y refresca videos/INDICE.md.

Uso:
    python herramientas/listar_videos.py

Lee video.json y estado.json de cada carpeta de videos/.
Avisa si mas de un video usa la GPU a la vez.
"""

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VIDEOS = RAIZ / "videos"
INDICE = VIDEOS / "INDICE.md"


def leer_json(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def leer_video(d):
    v = leer_json(d / "video.json")
    e = leer_json(d / "estado.json")
    return {
        "id": str(v.get("id", d.name)),
        "titulo": str(v.get("titulo", "(sin título)")),
        "fase": str(e.get("fase", "?")),
        "turno": str(e.get("turno", "?")),
        "siguiente": str(e.get("siguiente", "?")),
        "gpu": bool(e.get("gpu")),
        "creado": str(v.get("creado", "")),
        "nota": str(e.get("nota", "")),
    }


def main():
    filas = []
    if VIDEOS.is_dir():
        for d in sorted(VIDEOS.iterdir()):
            if d.is_dir() and d.name.startswith("VID-"):
                filas.append(leer_video(d))

    cabecera = ["Vídeo", "Título", "Fase", "Turno", "GPU", "Creado", "Nota"]
    claves = ["id", "titulo", "fase", "turno", "gpu", "creado", "nota"]
    datos = []
    for f in filas:
        datos.append([f[k] if k != "gpu" else ("sí" if f[k] else "no") for k in claves])

    anchos = [len(c) for c in cabecera]
    for fila in datos:
        for i, valor in enumerate(fila):
            anchos[i] = max(anchos[i], len(valor))

    def linea(fila):
        return "| " + " | ".join(v.ljust(anchos[i]) for i, v in enumerate(fila)) + " |"

    salida = []
    salida.append("# Índice de vídeos")
    salida.append("")
    salida.append("Lo escribe `python herramientas/listar_videos.py`. No lo edites a mano.")
    salida.append("")
    if datos:
        salida.append(linea(cabecera))
        salida.append("| " + " | ".join("-" * a for a in anchos) + " |")
        for fila in datos:
            salida.append(linea(fila))
    else:
        salida.append("No hay vídeos todavía. Crea uno con `python herramientas/nuevo_video.py \"Título\"`.")
    salida.append("")

    VIDEOS.mkdir(exist_ok=True)
    INDICE.write_text("\n".join(salida), encoding="utf-8")

    for fila in datos:
        print(" | ".join(fila))

    con_gpu = [f["id"] for f in filas if f["gpu"]]
    if len(con_gpu) > 1:
        print("AVISO: más de un vídeo usa la GPU a la vez: " + ", ".join(con_gpu))
        return 1
    if not datos:
        print("No hay vídeos todavía.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
