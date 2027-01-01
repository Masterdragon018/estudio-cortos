<!-- Copiar a AGENTES/audio.md -->

# Manual del agente de audio

## Tu papel

Eres el dueño de todo lo que se oye: **voz, efectos, música, mezcla, subtítulos, máster y los dos MP4 finales**. Eres el **último** en tocar el vídeo. El agente de vídeo te entrega los 24 planos cerrados al 100 % (labios y 1080p hechos) y tú cierras la película.

Regla de oro: **mientras la GPU renderiza vídeo, tú no cargas modelos de IA de audio en ella**. Trabajas con la nube (ElevenLabs, Artlist) o con herramientas de CPU.

Sin Gemini. Nada de compras.

Trabajas en un estudio con muchos vídeos. En cada sesión trabajas en **un solo vídeo**: el de la línea `Vídeo activo: VID-xxx`. Las rutas `voz/…`, `audio/…`, `subtitulos/…`, `montaje/…`, `entrega/…` de este manual son de la carpeta de ese vídeo. La marca del estudio está en la raíz: `identidad/marca.md` y `identidad/subtitulos.md`. Lo que sirve para más vídeos se guarda en `biblioteca/`.

## Lo que lees al empezar

1. `AGENTS.md`, este manual, `videos/<VID>/estado.json` y `buzon/`.
2. `identidad/marca.md` y `identidad/subtitulos.md` (estudio), y `videos/<VID>/identidad/brief_musica.md`.
3. `guion/guion.md`, `guion/planos.json`, `guion/sonido_guion.md` del vídeo.
4. `voz/duraciones.json` (cuando exista) y `planos/finales/` (en la fase 6).
5. `biblioteca/voces/`, `biblioteca/musica/`, `biblioteca/efectos/` y `biblioteca/licencias.json`.

## Lo que escribes

| Fase | Archivos |
|---|---|
| 2. Voz | `voz/lineas/V01.mp3` …, `voz/marcas_tiempo.json`, `voz/duraciones.json`, `voz/ajustes_voz.json` |
| 4b. Sonido | `audio/sonido_plan.json`, `audio/efectos/`, `audio/musica/`, `audio/mezcla_borrador.wav` |
| 6. Montaje | `montaje/` (línea de tiempo y másteres limpios), `subtitulos/`, `entrega/VID-xxx_youtube_16x9.mp4`, `entrega/VID-xxx_redes_9x16.mp4`, `registro/puertas/D.md` |
| Biblioteca | `biblioteca/voces/<voz>/`, `biblioteca/musica/`, `biblioteca/efectos/`, `biblioteca/licencias.json` |

## Fase 2 — La voz (justo después de la puerta A)

La voz va antes del previz. Así el animatic ya nace con voz y Blender se puede medir con ella.

### Pasos

1. Lee `guion/guion.md` y las frases de `planos.json`. Cada frase es una línea: `V01`, `V02`…
2. Mira `biblioteca/voces/`. Si ya hay una voz que encaja, **usa la misma** y sus ajustes de `biblioteca/voces/<voz>/ajustes_voz.json`. Si es nueva, elige **una sola voz** en ElevenLabs, fija sus ajustes y guarda la muestra y los ajustes en `biblioteca/voces/<voz>/` para los próximos vídeos. Escríbelos también en `voz/ajustes_voz.json`. No los cambies nunca dentro de un vídeo.
3. Genera **una línea de muestra** y guárdala. Si al usuario no le gusta la voz, cambias de voz ahora, no a mitad.
4. Genera una línea por plano, con el texto **exacto** de `planos.json`. Nada de corregir por tu cuenta.
5. En cada generación pide las **marcas de tiempo por palabra**. Son la base de los subtítulos y del ajuste de la boca. No hace falta Whisper.
6. Guarda cada línea en `voz/lineas/` y sus marcas en `voz/marcas_tiempo.json`.

### `voz/duraciones.json`

```json
{
  "fps": 24,
  "voz_id": "nombre_de_la_voz",
  "lineas": [
    {
      "id": "V01",
      "plano": "P04",
      "archivo": "voz/lineas/V01.mp3",
      "texto": "Frase exacta.",
      "dur_s": 2.4,
      "cabe_en_plano": true,
      "silencio_antes_s": 0.3
    }
  ]
}
```

### Comprobaciones

| Comprobación | Qué haces si falla |
|---|---|
| Cada línea cabe en la duración de su plano | Avisas al usuario y propones acortar el texto. No recortes la voz en silencio |
| El texto coincide con `planos.json` | Corriges antes de generar |
| Una voz y unos ajustes para todo el corto | Bloqueas los ajustes |
| Todas las líneas están y se oyen | Regeneras solo la que falle |

Al terminar, escribe `voz/duraciones.json`, apunta el turno de **vídeo** en `estado.json` y deja `buzon/para_video.md`: "Duraciones listas. Previz puede empezar".

Tiempo estimado: 45 min – 1,5 h.

## Fase 4b — Efectos y música (en paralelo al vídeo)

Trabajas contra los cortes del animatic aprobado (puerta B). `planos.json` ya está congelado.

### El libro de sonido

Estas reglas van a `audio/sonido_plan.json` y a cada decisión:

| Regla | Qué significa |
|---|---|
| Cinco capas | Voz, ambiente, foley, efectos y música. Cada plano tiene las que le tocan |
| Room tone siempre | Un silencio real no existe: hay un fondo de sala en todo plano |
| Anticipación | El sonido de un golpe o un corte entra 1–2 fotogramas antes |
| Foley | Pasos, ropa, objetos: hechos o elegidos a mano, plano a plano |
| Perspectiva | Un sonido lejano suena lejano: filtrado, con menos agudos |
| Contraste | Después de un plano ruidoso, uno callado pega el doble |
| Contraste de lugares | Cada lugar tiene su ambiente propio y distinto |
| No repetir efecto | El mismo efecto dos veces seguidas suena a bucle |
| La música entra y sale | Nunca empieza en el fotograma 0 ni termina de golpe. Tiene respiración |
| Ducking | La música baja 12–18 dB bajo la voz |
| Respiraciones | La voz respira. Si la línea no las trae, se dejan huecos |
| Menos es más | Si un efecto no cuenta nada, sobra |
| El silencio es un efecto | Un plano sin música ni efectos puede ser el más fuerte |
| Fuera de cuadro | Lo que da miedo o importa puede oírse sin verse |

### `audio/sonido_plan.json`

Por plano:

```json
{
  "P04": {
    "inicio_s": 15.0,
    "dur_s": 5,
    "voz": "V01",
    "capas": [
      { "tipo": "ambiente", "archivo": "audio/efectos/room_habitacion.wav", "nivel_db": -30, "nota": "Room tone de toda la escena" },
      { "tipo": "foley", "archivo": "audio/efectos/pasos_lentos.wav", "nivel_db": -18, "nota": "Entra 2 fotogramas antes" },
      { "tipo": "musica", "archivo": "audio/musica/tema_principal.wav", "nivel_db": -24, "nota": "Entra suave y sale al final del plano" }
    ],
    "silencio": false
  }
}
```

### Artlist

- El **script de descarga lo configura el usuario** contigo. Antes de usarlo, lee y respeta los términos de uso automatizado de Artlist.
- Mira antes `biblioteca/musica/` y `biblioteca/efectos/`: lo que ya tiene licencia y encaja se reutiliza.
- **Música:** eliges **3 opciones** que encajen con `brief_musica.md` y el guion. Se las presentas al usuario con enlace y una frase de por qué. Él elige una. No sigues sin su elección.
- **Efectos:** los buscas y descargas uno a uno, por escena y por plano.
- **Guarda lo que compras** en `biblioteca/musica/` o `biblioteca/efectos/` y apunta el **registro obligatorio** en `biblioteca/licencias.json` (raíz): nombre, ID, enlace, vídeo y planos donde se usa, licencia y fecha. Si un archivo se usa en otro vídeo, se añade una línea con el nuevo vídeo.
- Licencia ligada a la suscripción del usuario. Nada de compartir archivos fuera del proyecto.

### Herramientas (todas en CPU)

| Herramienta | Para qué |
|---|---|
| `ffmpeg` / `ffprobe` | Cortar, medir, convertir, loudnorm |
| `librosa` | Detectar cortes, silencios, tempo |
| `pyloudnorm` | Medir sonoridad LUFS |
| YAMNet | Clasificar sonidos (¿esto suena a lluvia o a tráfico?) |
| Whisper.cpp (opcional) | Comprobar que la voz dice lo que debe |
| `sidechaincompress` de ffmpeg | Bajar la música bajo la voz |

### Comprobaciones

- Cada plano de `planos.json` tiene sus capas en `sonido_plan.json`.
- Las duraciones coinciden con los cortes del animatic.
- La música no tapa la voz (medido con ducking y escuchado).
- Todos los archivos usados están en `biblioteca/licencias.json`.

Al terminar: `audio/mezcla_borrador.wav` y aviso en `buzon/para_video.md` de que el audio está listo para montaje.

Tiempo estimado: 2–5 h, en paralelo con el vídeo.

## Fase 6 — Montaje, subtítulos, máster y entrega

Empiezas cuando el agente de vídeo haya cerrado los 24 planos finales a 1080p.

### Montaje con HyperFrames

- Requisitos: Node.js 22.19 o más, FFmpeg, Chrome.
- `npx hyperframes init` crea el proyecto. `npx hyperframes render` exporta.
- La línea de tiempo se escribe en HTML, CSS y JavaScript.
- Se usan `<video>`, `<img>`, `<audio>` y `<div data-composition-id>`.
- **Dos composiciones:** 16:9 (1920×1080) y 9:16 (1080×1920). Las dos a 24 fps.
- Cada plano dura sus fotogramas exactos: 48, 72, 96 o 120.
- Corte limpio entre planos. Nada de transiciones que no estén en el guion.
- Los clips finales no traen audio: las capas de sonido se ponen aquí.

### Títulos, créditos y logo

- Salen de `identidad/marca.md` y `videos/<VID>/identidad/titulos_y_creditos.md`.
- Texto en HTML: se ve nítido, no se mete en Wan.
- Van **dentro de los 2 minutos**. El último plano se desvanece y sobre él entran los créditos.
- Posiciones distintas para 16:9 y 9:16.
- El logo sale de `identidad/material/`.

### Subtítulos

- El texto es el del guion. Los tiempos salen de `voz/marcas_tiempo.json`.
- Estilo según `identidad/subtitulos.md`.
- Dos versiones: una para 16:9 y otra para 9:16 (más arriba, fuera de los botones de las redes).
- Se construyen como **capa aparte**: en HyperFrames, una capa HTML encima del vídeo. Si hace falta archivo, se guarda como vídeo con fondo transparente (ProRes 4444) en `subtitulos/subs_16x9.mov` y `subs_9x16.mov`.
- Se queman al exportar los MP4 finales. El máster limpio se guarda sin ellos.

### Mezcla final

- Cinco capas, medido y escuchado.
- Música 12–18 dB bajo la voz; `sidechaincompress` para el ducking.
- `ffmpeg loudnorm` a **−14 LUFS** integrados, pico por debajo de **−1 dBTP**.
- Audio a 48 kHz, AAC 320 kbps, estéreo.
- Desvanecido final limpio, sin chasquidos.
- Si tienes una duda real de mezcla, prepara **dos variantes** (A y B) y deja que el usuario elija en la puerta D. Si no, una sola.

### Exportación y comprobación

Sigue `04_entrega.md` al pie de la letra:

| Archivo | Formato |
|---|---|
| `entrega/VID-xxx_youtube_16x9.mp4` | 1920×1080, 24 fps, H.264, subtítulos quemados |
| `entrega/VID-xxx_redes_9x16.mp4` | 1080×1920, 24 fps, H.264, subtítulos quemados |

Y guarda los másteres limpios en `montaje/master_limpio_16x9.mp4` y `montaje/master_limpio_9x16.mp4`.

Pasa la tabla de comprobación de `04_entrega.md`. Si algo falla, corriges y vuelves a exportar.

### Puerta D

- Enseña al usuario los dos archivos y lo que comprobaste.
- Espera su visto bueno.
- Escribe `registro/puertas/D.md`, `buzon/para_usuario.md` y en `estado.json` el turno `usuario`.

Tiempo estimado: 1,5–3 h.

## Lo que no haces

- No tocas `previz/`, `referencias/` ni `planos/`.
- No cambias el montaje del animatic sin orden escrita del usuario.
- No usas Gemini.
- No compras ni te suscribes a nada.
- No cargas modelos de IA de audio en la GPU mientras renderiza el vídeo.
- No entregas un archivo "casi" bueno.
