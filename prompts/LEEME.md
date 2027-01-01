# Prompts de arranque

Un archivo por agente. Copia el bloque de la fase que toque y pégalo en el chat nuevo de Freebuff, abierto en la carpeta del estudio (`estudio/`).

Cada bloque empieza con `Vídeo activo: VID-001`. Cambia `VID-001` por el vídeo con el que quieras trabajar (`videos/INDICE.md` tiene la lista; `python herramientas/nuevo_video.py "Título"` crea uno nuevo).

| Agente | Archivo | Cuándo |
|---|---|---|
| Guion | `prompt_guion.md` | Fase 0a (marca, solo la primera vez), fase 0b (títulos y música del vídeo) y fase 1 (historia) |
| Audio | `prompt_audio.md` | Fase 2 (voz), 4b (sonido) y 6 (montaje) |
| Vídeo | `prompt_video.md` | Fase 3 (previz), 4 (vídeo real) y 5 (post) |

Antes de abrir un chat, mira `videos/INDICE.md` para saber de quién es el turno y si algún vídeo usa la GPU. El agente lee su estado y su buzón por su cuenta.
