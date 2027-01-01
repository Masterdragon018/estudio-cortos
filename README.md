# Estudio de cortos — tres agentes, muchos vídeos

Un estudio para hacer cortos de 2 minutos (1080p, 24 fps, 16:9 y 9:16) con tres agentes de Freebuff que comparten esta carpeta: **guion, audio y vídeo**.

- Todo es local salvo la voz (ElevenLabs), la ficha del personaje (Nano Banana 3, una vez por personaje) y la música y los efectos (Artlist).
- Los agentes se coordinan por archivos: `estado.json`, `buzon/` y los contratos de cada vídeo.
- Cada vídeo vive en `videos/VID-001/`, `videos/VID-002/`…
- La marca, las plantillas, los personajes, las voces y los sonidos se comparten en `identidad/` y `biblioteca/`.

## Empezar

1. Lee [COMO_EMPEZAR.md](COMO_EMPEZAR.md).
2. Pon tu material de marca en `identidad/material/`.
3. Crea un vídeo:

   ```
   python herramientas/nuevo_video.py "Título del vídeo"
   ```

4. Abre un chat de Freebuff en esta carpeta y pega el bloque de `prompts/prompt_guion.md` con la línea `Vídeo activo: VID-001`.
5. Mira por dónde va cada vídeo con:

   ```
   python herramientas/listar_videos.py
   ```

## Documentos

| Doc | Para qué |
|---|---|
| `AGENTS.md` | Reglas comunes a los tres agentes |
| `COMO_EMPEZAR.md` | Pasos para empezar |
| `docs/00_mapa_del_proyecto.md` | Vista de pájaro: carpetas, fases, puertas, reglas |
| `docs/01_identidad.md` | Identidad del estudio y de cada vídeo |
| `docs/02_planos_json.md` | Contrato de `planos.json` |
| `docs/03_agente_guion.md` | Manual del agente de guion (copia en `AGENTES/guion.md`) |
| `docs/04_entrega.md` | Formato de los dos MP4 finales |
| `docs/05_agente_audio.md` | Manual del agente de audio (copia en `AGENTES/audio.md`) |
| `docs/06_agente_video.md` | Manual del agente de vídeo (copia en `AGENTES/video.md`) |
| `docs/07_referencia_tecnica.md` | Modelos, enlaces, comandos, ajustes, tiempos y licencias |

## Estructura

```
AGENTS.md            reglas comunes
AGENTES/             guion.md, audio.md, video.md
identidad/           marca del estudio y tu material (material/)
biblioteca/          plantillas Blender, personajes, voces, música, efectos, licencias
prompts/             textos de arranque por agente y fase
herramientas/        validar_planos.py, nuevo_video.py, listar_videos.py
plantillas/video/    esqueleto de un vídeo nuevo
videos/              un vídeo por carpeta (VID-001, VID-002…)
archivo/             vídeos terminados o descartados
```

Los archivos de vídeo y audio pesados (mp4, wav, blend, png…) no se suben a GitHub: están en `.gitignore`. Esta carpeta es para la documentación, los contratos, los scripts y la biblioteca ligera.
