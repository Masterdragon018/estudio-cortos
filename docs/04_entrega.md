# Entrega: los dos MP4 finales

Para el usuario, cada vídeo acaba en dos archivos dentro de `videos/<VID>/entrega/`. Todo lo demás es material interno del estudio.

## Los dos archivos

| Archivo | Uso | Tamaño | Relación |
|---|---|---|---|
| `videos/<VID>/entrega/<VID>_youtube_16x9.mp4` | YouTube | 1920×1080 | 16:9 |
| `videos/<VID>/entrega/<VID>_redes_9x16.mp4` | Redes sociales | 1080×1920 | 9:16 |

Ejemplo: `videos/VID-001/entrega/VID-001_youtube_16x9.mp4`.

Los dos llevan:

- El corto completo, con título y créditos dentro de los 2 minutos.
- Los subtítulos quemados en la imagen.
- El mismo audio y el mismo montaje. Solo cambia el encuadre.

## Especificaciones del vídeo

| Parámetro | Valor |
|---|---|
| Fotogramas | 24 fps, constantes |
| Códec | H.264, perfil High, nivel 4.2 |
| Color | yuv420p, 8 bits, bt709 |
| Calidad | CRF 14, o dos pasadas a 16–20 Mbps (más calidad para YouTube) |
| Movimiento | Sin interpolación al exportar: ya viene a 24 fps del montaje |
| Duración | 120 s ± 2 |
| Subtítulos | Quemados desde la capa transparente |

## Especificaciones del audio

| Parámetro | Valor |
|---|---|
| Códec | AAC, 320 kbps |
| Muestra | 48 kHz, estéreo |
| Sonoridad | **−14 LUFS** integrados (objetivo de YouTube) |
| Pico | Por debajo de **−1 dBTP** |
| Voz | Clara y al frente |
| Música | 12–18 dB por debajo de la voz |
| Silencio final | Desvanecido limpio, sin chasquidos |

## Cómo se construyen

1. El agente de vídeo entrega los planos finales: `videos/<VID>/planos/finales/P01_1080p.mp4` … `P24_1080p.mp4`.
2. El agente de audio monta en HyperFrames la línea de tiempo de 16:9 y la de 9:16, a 24 fps, con el audio final.
3. Sobre cada una pone la capa de subtítulos (`subtitulos/subs_16x9.mov` y `subs_9x16.mov`, con fondo transparente).
4. Renderiza los dos MP4 en `videos/<VID>/entrega/`.
5. Guarda los másteres limpios en `montaje/master_limpio_16x9.mp4` y `master_limpio_9x16.mp4` (sin subtítulos, para uso interno).

## Reglas de la versión vertical

- El recorte es el **56 % central** del 16:9.
- El personaje y la acción quedan dentro de esa zona desde el previz.
- Si un plano no se puede recortar sin perder lo importante, el agente de vídeo lo dice en la hoja de revisión antes de aprobarlo.
- Títulos, créditos, logo y subtítulos se colocan aparte para el 9:16.
- Los subtítulos van más arriba que en el 16:9, fuera de la zona de botones de las redes.

## Comprobación antes de cerrar (puerta D)

| Comprobación | Cómo |
|---|---|
| Los dos archivos existen y se abren | `ffprobe` |
| 1920×1080 y 1080×1920 | `ffprobe` |
| 24 fps e igual en todo | `ffprobe` |
| Audio a 48 kHz, 320 kbps | `ffprobe` |
| −14 LUFS y pico < −1 dBTP | `ffmpeg loudnorm`, `pyloudnorm` |
| Duración 120 s ± 2 | `ffprobe` |
| Sin negros ni congelados | Detector de fotogramas |
| Voz sincronizada con la boca | Revisión a mano |
| Subtítulos bien escritos y a tiempo | Revisión a mano |
| Títulos y créditos legibles en las dos versiones | Revisión a mano |
| El audio no satura ni chasquea | Medidor |

Si algo falla, se corrige y se vuelve a exportar. No se entrega "casi".

## Lo que ve el usuario

En el chat, el agente de audio escribe:

- Los dos archivos, con su ruta.
- Lo que comprobó y lo que no.
- Que los dos duran lo mismo y dicen lo mismo.

El usuario los ve. Si dice que sí, se cierra la puerta D y el vídeo termina: el usuario mueve `videos/<VID>/` a `archivo/` y el estudio queda libre para otro.
