#!/usr/bin/env python3
"""Crea la carpeta de un video nuevo: videos/VID-00N.

Uso:
    python herramientas/nuevo_video.py "Titulo del video"

Copia plantillas/video/, escribe video.json y estado.json con la fecha de hoy
y refresca videos/INDICE.md.
"""

import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VIDEOS = RAIZ / "videos"
ARCHIVO = RAIZ / "archivo"
PLANTILLA = RAIZ / "plantillas" / "video"


def siguiente_id():
    usados = []
    for base in (VIDEOS, ARCHIVO):
        if base.is_dir():
            for d in base.iterdir():
                m = re.fullmatch(r"VID-(\d{3})", d.name)
                if m and d.is_dir():
                    usados.append(int(m.group(1)))
    return f"VID-{max(usados, default=0) + 1:03d}"


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print('Uso: python herramientas/nuevo_video.py "Titulo del video"')
        return 1
    titulo = sys.argv[1].strip()

    if not PLANTILLA.is_dir():
        print(f"Falta la plantilla: plantillas/video/")
        return 1

    vid = siguiente_id()
    destino = VIDEOS / vid
    if destino.exists():
        print(f"Ya existe: videos/{vid}/")
        return 1

    VIDEOS.mkdir(exist_ok=True)
    shutil.copytree(PLANTILLA, destino)

    hoy = date.today().isoformat()
    video = {
        "id": vid,
        "titulo": titulo,
        "creado": hoy,
        "estado": "activo",
    }
    (destino / "video.json").write_text(
        json.dumps(video, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    ruta_estado = destino / "estado.json"
    try:
        estado = json.loads(ruta_estado.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        estado = {}
    estado.update({
        "fase": "0_identidad",
        "turno": "guion",
        "desde": hoy,
        "congelado": [],
        "siguiente": "usuario",
        "gpu": False,
        "nota": "Vídeo nuevo. Fase 0: identidad y después historia.",
    })
    ruta_estado.write_text(
        json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    listar = RAIZ / "herramientas" / "listar_videos.py"
    if listar.exists():
        subprocess.run([sys.executable, str(listar)], check=False)

    print(f"Vídeo creado: {vid} — {titulo}")
    print(f"Carpeta: videos/{vid}/")
    print("Abre el chat en la carpeta del estudio y pega el prompt de prompts/")
    print(f"con la línea: Vídeo activo: {vid}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
