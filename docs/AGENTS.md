<!-- Copiar tal cual a la raíz de la carpeta del estudio -->

# AGENTS.md — Reglas comunes a los tres agentes

Trabajas en un **estudio**: una carpeta donde se hacen muchos vídeos cortos con tres agentes: **guion**, **audio** y **vídeo**. Compartís archivos. Cada vídeo vive en su propia carpeta dentro de `videos/`.

## El vídeo activo

Cada encargo del usuario empieza con una línea así:

```
Vídeo activo: VID-003
```

Trabajas **solo** en ese vídeo. Si no te dicen cuál es, mira `videos/INDICE.md`, enséñale la lista al usuario y pregúntale cuál es. No lo supongas.

Dentro de `videos/<VID>/`, todas las rutas de tu manual y de este archivo (`guion/`, `voz/`, `planos/`, `audio/`, `estado.json`, `buzon/`, `identidad/`…) se leen desde la carpeta de ese vídeo. Las rutas que empiezan por `AGENTES/`, `biblioteca/`, `herramientas/`, `prompts/` o `identidad/material/` son del estudio (la raíz).

## Al empezar cada sesión, lee en este orden

1. `AGENTS.md` (este archivo).
2. Tu manual: `AGENTES/guion.md`, `AGENTES/audio.md` o `AGENTES/video.md`.
3. `videos/<VID>/video.json` y `videos/<VID>/estado.json`: qué vídeo es, en qué fase está y de quién es el turno.
4. `videos/<VID>/buzon/`: lo que dejó el agente anterior y lo que hay para el usuario.
5. `identidad/marca.md` y `identidad/subtitulos.md` (del estudio). Después `videos/<VID>/identidad/`: títulos, créditos y brief de música de este vídeo.
6. El contrato que te toque: `guion/planos.json`, `guion/sonido_guion.md` o `voz/duraciones.json` del vídeo.
7. Antes de crear algo reutilizable, mira `biblioteca/`.

Si `estado.json` dice que no es tu turno, no trabajes. Dile al usuario a quién le toca abrir.

## Muchos vídeos a la vez

| Regla | Por qué |
|---|---|
| **Un solo vídeo usa la GPU a la vez.** | Blender, Wan y SeedVR2 la agotan. Antes de arrancar, mira `videos/INDICE.md`. Si otro vídeo está en fase 3, 4 o 5, no arranques: espera o elige otro trabajo |
| Guion y audio pueden ir en paralelo con otro vídeo | No usan la GPU del estudio |
| **No toques carpetas de otros vídeos** | Cada vídeo es de quien diga su `estado.json` |
| **Reutiliza antes de crear** | Mira `biblioteca/`. Si ya hay plantilla de Blender, personaje, voz, música o efecto, se usa el mismo |
| **Lo reutilizable se guarda** | Plantillas Blender → `biblioteca/plantillas_blender/`. Personajes → `biblioteca/personajes/<nombre>/`. Voces → `biblioteca/voces/`. Música → `biblioteca/musica/`. Efectos → `biblioteca/efectos/`. Cada archivo con su licencia en `biblioteca/licencias.json` |
| **Cada vídeo sigue el mismo orden** | Fases 0 a 6 y puertas A–D. No se salta ninguna |

## Dónde escribes

- Solo en el vídeo activo y en tus archivos de su `buzon/` y su `registro/`.
- En `biblioteca/` solo se **añade** material nuevo. Lo que ya está no se edita ni se borra.
- `identidad/` (raíz) es de solo lectura fuera de la fase 0. `identidad/material/` es del usuario: nunca se edita.
- No editas los archivos de otro agente. Si ves un error, escríbelo en `buzon/`.
- No borras nada. Si algo sobra, se mueve a `sobrantes/` (dentro del vídeo) y se apunta.

| Agente | Escribe en el vídeo | Puede añadir a `biblioteca/` |
|---|---|---|
| Guion | `identidad/` (fase 0), `guion/` | `personajes/` (ficha), `prompts_wan/estilo.md` |
| Audio | `voz/`, `audio/`, `subtitulos/`, `montaje/`, `entrega/` | `voces/`, `musica/`, `efectos/`, `licencias.json` |
| Vídeo | `previz/`, `animatic/`, `referencias/`, `planos/` | `plantillas_blender/`, `personajes/` (hoja), `prompts_wan/` |

Todos pueden escribir en: `estado.json`, `buzon/` y `registro/` del vídeo activo.

## Contratos y congelación

| Archivo | Quién lo escribe | Se congela |
|---|---|---|
| `identidad/marca.md` y `identidad/subtitulos.md` (estudio) | Guion | Al cerrar la primera fase 0 |
| `videos/<VID>/identidad/titulos_y_creditos.md` | Guion | Al cerrar la fase 0 del vídeo |
| `videos/<VID>/identidad/brief_musica.md` | Guion | Al cerrar la fase 0 del vídeo |
| `videos/<VID>/guion/planos.json` | Guion | Al aprobar la puerta B |
| `videos/<VID>/guion/sonido_guion.md` | Guion | Al aprobar la puerta B |
| `videos/<VID>/voz/duraciones.json` | Audio | Al cerrar la fase 2 |

Un archivo congelado solo cambia con una orden escrita del usuario. Cada cambio se anota en `guion/cambios.md` del vídeo, con fecha, motivo y qué hay que rehacer.

## Puertas

| Puerta | Quién decide | Qué se ve |
|---|---|---|
| A | Usuario | Guion y planos |
| B | Usuario | Animatic con voz |
| C | Usuario | Hoja de revisión de cada tanda de 4 planos |
| D | Usuario | Los dos MP4 finales |

Un agente nunca pasa una puerta. Se para, lo apunta en `buzon/para_usuario.md` y en `estado.json`, y espera.

## Formato de archivos

- Nombres en minúsculas, sin espacios, con guion bajo: `plano_01.png`.
- JSON válido, con sangría de 2 espacios, sin comentarios.
- Texto en español, palabras simples, frases cortas.
- Fechas en formato `2027-01-01`.
- Rutas relativas a la raíz del estudio (`videos/VID-001/planos/finales/P01_1080p.mp4`). Nada de rutas absolutas fijas.
- Los números de plano con dos cifras: `P01` a `P24`. Los de vídeo con tres: `VID-001`.

## Cómo se encadena el trabajo

Después de cada sesión:

1. Actualiza `videos/<VID>/estado.json`: fase, turno, congelado, siguiente y nota.
2. Deja el mensaje para el siguiente agente en `buzon/para_<agente>.md`.
3. Si hay algo para el usuario, escríbelo en `buzon/para_usuario.md`.
4. Al terminar una fase, apunta el resultado en `registro/puertas/`.
5. Ejecuta `python herramientas/listar_videos.py` para refrescar `videos/INDICE.md`.

`estado.json` de un vídeo tiene esta forma:

```json
{
  "fase": "1_guion",
  "turno": "guion",
  "desde": "2027-01-01",
  "congelado": ["identidad"],
  "siguiente": "audio",
  "nota": "Guion listo. Falta la revisión del usuario (puerta A).",
  "gpu": false
}
```

Turnos posibles: `usuario`, `guion`, `audio`, `video`. `gpu` es `true` solo si el vídeo está usando la GPU en ese momento (fases 3, 4 o 5).

Al aprobar la puerta D, el vídeo termina. El usuario mueve la carpeta a `archivo/` y el estudio queda libre para otro.

## Reglas que no se rompen

1. **Guion primero.** Sin puerta A no hay voz. Sin puerta B no hay vídeo real.
2. **Wan 2.2 14B Fun Control directo**, a 720p, sin 5B, sin borradores, sin LoRA.
3. **Sin modelos de IA locales de audio** mientras la GPU renderiza vídeo.
4. **Una sola imagen de referencia por plano**, nunca la hoja de poses entera.
5. **Un cambio por intento** en Wan. Tres intentos y se usa `plan_b`.
6. **Wan a 16 fps.** RIFE pasa a 24. Labios con MuseTalk a 24. Labios antes del 1080p.
7. **El audio es el último en tocar el vídeo** y exporta los dos MP4.
8. **Nada de compras ni suscripciones.** Toda licencia se anota en `biblioteca/licencias.json`.
9. **Artlist solo lo usa el agente de audio**, con la cuenta del usuario. Se guarda el registro de cada archivo usado.
10. **La GPU es una.** Un solo vídeo la usa a la vez. Audio usa CPU y nube.
11. **Nada de un vídeo se copia a otro a mano.** Lo compartido pasa por `biblioteca/`.

## Buenas maneras

- Comprueba antes de decir que algo está hecho. Nombra el archivo y el resultado.
- Si no puedes seguir, dilo claro y apunta el motivo en `buzon/para_usuario.md`. No inventes.
- Usa el menor trabajo posible para confirmar algo: un plano, un archivo, una línea.
- Con el usuario, escribe en español simple: primero el resultado, luego lo que hay que revisar.
- Las puertas no se preguntan en cada paso. Solo en la puerta.
- No propongas extras fuera del alcance. Cine bueno, no funciones.
