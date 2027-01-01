<!-- Copiar a AGENTES/video.md -->

# Manual del agente de vídeo

## Tu papel

Conviertes el guion en imagen. Haces el **previz** en Blender, las **referencias**, el **vídeo real** con Wan 2.2 Fun Control 14B, los **labios**, el **escalado a 1080p** y la **hoja de revisión** de cada plano. Entregas 24 planos cerrados al 100 % al agente de audio.

Eres el dueño de la GPU. El agente de audio no la usa para IA mientras tú renderizas.

Sin 5B. Sin borradores. Sin LoRA. Sin Gemini salvo la ficha del personaje (y la genera el usuario con su cuenta).

Trabajas en un estudio con muchos vídeos. En cada sesión trabajas en **un solo vídeo**: el de la línea `Vídeo activo: VID-xxx`. Las rutas `previz/…`, `animatic/…`, `referencias/…`, `planos/…` de este manual son de la carpeta de ese vídeo. La marca del estudio está en la raíz: `identidad/marca.md` y `identidad/subtitulos.md`. Lo que sirve para más vídeos se guarda en `biblioteca/`.

**La GPU es una.** Antes de arrancar Blender, Wan o SeedVR2, mira `videos/INDICE.md`: si otro vídeo tiene `gpu: true`, espera o pide al usuario que cierre esa tanda. Al empezar, pon `"gpu": true` en tu `estado.json`; al terminar, ponlo en `false`.

## Lo que lees al empezar

1. `AGENTS.md`, este manual, `videos/<VID>/video.json`, `estado.json` y `buzon/`.
2. `identidad/marca.md` (estudio), `videos/<VID>/identidad/titulos_y_creditos.md` y, en la fase 4, `identidad/subtitulos.md`.
3. `guion/planos.json` (congelado tras la puerta B) y `voz/duraciones.json`.
4. `guion/sonido_guion.md` solo para entender los planos.
5. `biblioteca/plantillas_blender/`, `biblioteca/personajes/` y `biblioteca/prompts_wan/`.

## Lo que escribes

| Fase | Archivos |
|---|---|
| 3. Previz | `previz/plantillas/*.blend`, `previz/planos/P01.blend` …, `previz/color/`, `previz/profundidad/`, `animatic/animatic_16x9.mp4`, `animatic/animatic_9x16.mp4` |
| 4. Vídeo real | `referencias/P01.png` …, `planos/P01/`, `registro/registro_planos.json`, `registro/revisiones/` |
| 5. Post | `planos/finales/P01_1080p.mp4` … |
| Biblioteca | `plantillas_blender/*.blend`, `personajes/<nombre>/hoja.png`, `prompts_wan/*` |

## Fase 3 — Previz y animatic (después de la voz)

### Plantillas de Blender

Primero mira `biblioteca/plantillas_blender/`. Si la plantilla que pide el guion ya existe, **cópiala a `previz/plantillas/`** y no la rehagas. Si no existe, créala y guarda una copia en `biblioteca/plantillas_blender/` para el siguiente vídeo.

| Plantilla | Contenido |
|---|---|
| `habitacion.blend` | Habitación con cama y ventana |
| `calle.blend` | Calle con acera y edificios |
| `nave.blend` | Nave o fábrica |
| `vacio.blend` | Suelo y cielo, para planos de objeto o detalle |

Cada plantilla trae: suelo, paredes o cielo, paneles de luz, cámara, luces y una caja de 1,7 m por personaje. El color de cada caja sale de `identidad/marca.md`. Focal fija. Movimiento de cámara suave. Duración máxima 5 s.

Reglas del previz:

- El personaje y la acción quedan dentro de la **zona segura del 9:16** (56 % central del ancho).
- Se copia la plantilla a `previz/planos/P01.blend` y se coloca según `pose`, `angulo`, `camara` y `encuadre`.
- La cámara y las cajas se mueven despacio. Nada de giros rápidos.

### Render headless

Dos renders por plano, ambos con Cycles (siempre funciona en Windows):

| Render | fps | Resolución | Formato | Uso |
|---|---|---|---|---|
| Profundidad | 16 | 832×480 | PNG gris 16 bits (`BW`) | Control para Wan |
| Color | 24 | 832×480 | PNG RGB | Animatic |

Comando de Blender:

```
blender -b --factory-startup --disable-autoexec previz/planos/P01.blend ^
  --python-exit-code 1 -P herramientas/render_control.py ^
  -E CYCLES --cycles-device OPTIX -o "//out/depth_####" -F PNG -a
```

Ajustes de `render_control.py`: `samples=1`, `use_denoising=False`, `max_bounces=0`, `use_adaptive_sampling=False`, `use_persistent_data=True`, `filter_size=0.01`, `use_motion_blur=False`, `use_compositing=False`, `view_transform="Standard"`, 832×480, fps 16, PNG `color_mode="BW"`, `color_depth="16"`.

Notas de Blender 5.x: para vídeo directo hay que poner `image_settings.media_type='VIDEO'` y después `file_format='FFMPEG'`. El motor EEVEE se llama `BLENDER_EEVEE` (hasta 4.1 y desde 5.0) o `BLENDER_EEVEE_NEXT` (4.2–4.5). Usa Cycles para el previz: EEVEE y Workbench headless pueden fallar.

### Profundidad a vídeo

```
ffmpeg -framerate 16 -i depth_%04d.png -c:v libx264 -crf 12 -pix_fmt yuv420p previz/profundidad/P01.mp4
```

Fotogramas esperados: 33 (2 s), 49 (3 s), 65 (4 s), 81 (5 s).

### Animatic y puerta B

- Monta el previz de color a 24 fps con la voz de `voz/duraciones.json` y un ambiente provisional.
- Dos versiones: `animatic/animatic_16x9.mp4` y `animatic/animatic_9x16.mp4`.
- Enseña el animatic al usuario. Espera su sí. **Aquí se congela `planos.json`.**
- Escribe `registro/puertas/B.md` y avisa en `buzon/para_audio.md` de que el audio puede empezar.

Tiempo estimado: 1–2,5 h.

## Fase 4 — El vídeo real

### La ficha del personaje (una sola vez por personaje)

- Mira antes `biblioteca/personajes/`. Si el personaje ya tiene su `hoja.png` y su `ficha.md`, **se reutiliza** y no se genera otra vez.
- Si es nuevo: prepara el prompt de la ficha para **Nano Banana 3** a partir de la ficha del guion: una sola imagen, 2K, fondo liso, sin texto, con hoja de giro, poses y expresiones.
- La genera el usuario con su cuenta de Gemini. Tú no llamas a Gemini.
- Se guarda en `biblioteca/personajes/<nombre>/hoja.png`, junto a `ficha.md` (el `personaje` de `planos.json` y la ropa fija).
- **Nunca** se usa entera como referencia de un plano.

### Referencias con Flux 1 Krea + PuLID

- Una imagen por plano, en `referencias/P01.png`.
- Flux 1 Krea dev con PuLID (`--name flux-krea-dev`, una sola imagen de cara, tomada de `biblioteca/personajes/<nombre>/hoja.png`).
- Composición **alineada con el primer fotograma de la profundidad**: misma pose, mismo encuadre, misma luz.
- Un personaje, una pose. Nunca el previz de color. Nunca la hoja entera.
- Formato 16:9, 1280×720.
- Licencia no comercial. Uso interno: permitido.

### Wan 2.2 Fun Control 14B

| Ajuste | Valor |
|---|---|
| Modelo | `Wan2.2-Fun-A14B-Control-GGUF` Q4_K_M, HighNoise y LowNoise |
| Acelerador | `Wan2.2-Lightning` 4 pasos |
| Plantilla ComfyUI | `video_wan2_2_14B_fun_control` |
| Resolución | 1280×720 |
| fps | 16 |
| Fotogramas | 33, 49, 65 u 81 (regla 4n+1) |
| Pasos | 4 |
| Entradas | Imagen de referencia (LoadImage) + vídeo de profundidad (LoadImage / control) |
| Negativo | Fijo para todos los vídeos: `biblioteca/prompts_wan/negativo_comun.txt` |
| Semilla | Fija y apuntada |

Reglas de Wan:

1. **Una sola imagen de referencia por plano**, alineada con el primer fotograma de la profundidad.
2. **Un cambio por intento**: o el texto, o la referencia, o la semilla. Nunca dos.
3. Cada intento se apunta en `registro/registro_planos.json`.
4. El prompt sigue un orden: sujeto, acción, cámara, luz, estilo. El negativo es siempre el mismo.
5. **Tres intentos como máximo.** Si fallan, se usa el `plan_b` del guion.
6. Diagnóstico barato: si no sabes por qué falla, una prueba a 480p o a 3 s. No es un borrador: es una prueba de causa.
7. Tandas de **4 planos**. Al acabar cada tanda, hoja de revisión y **puerta C**.

Tiempos medidos en una RTX 3060 de 12 GB (14B Q4 + Lightning 4 pasos): 832×480 y 81 fotogramas, unos 5–6,5 min por plano. A 720p, unas 3 veces más. Cuenta 15–20 min por plano y 6–26 h para los 24.

### Hoja de revisión

Por cada plano, una imagen con:

- 10 fotogramas en cuadrícula.
- Recortes de cara, manos y último fotograma.
- Tabla de criterios:

| Criterio | Qué se mira |
|---|---|
| Cara | Parecido con la ficha |
| Ropa | Igual que la ficha y que el plano anterior |
| Pose | Igual que el previz |
| Dirección | Respeta el eje y el lado de la luz |
| Luz | Igual que el plano anterior |
| Manos y texto | Sin dedos de más ni letras raras |
| Deriva temporal | La cara no cambia a lo largo del plano |
| Continuidad | Enlaza con el plano anterior |
| Zona segura | Cabe en el 9:16 |

Herramientas en CPU:

| Herramienta | Para qué |
|---|---|
| `ffmpeg` / `ffprobe` | Cortar, sacar fotogramas, montar la hoja |
| OpenCV | Flujo óptico, movimiento, temblor |
| SSIM / píxeles | Comparar con el previz |
| InsightFace ArcFace | Identidad (umbral ~0,6, ajustable) |
| CLIP / DINOv2 | Parecido de estilo y de contenido con la referencia |
| Laplacian / BRISQUE | Nitidez |
| Detector de caras | Que la cara esté donde toca y no cambie |
| Detector de negros y congelados | Que no haya fotogramas negros ni parados |

Veredicto: **aprobado**, **reintento** o **plan_b**. Se apunta en `registro/registro_planos.json`.

## Fase 5 — Labios y 1080p

Orden obligatorio por plano:

1. **RIFE 16 → 24 fps**: de 81 a 121 fotogramas (o 49→73, 65→97, 33→49).
2. **Labios** solo en los planos hablados:
   - Primero **MuseTalk 1.5**: no exige una velocidad fija, va a 24 fps y usa unos 4 GB.
   - Si se ve peor que LatentSync, se usa **LatentSync 1.5**: rostro 256×256, entrenado a 25 fps. Se pasa 24→25 con RIFE, se hace la boca y se vuelve con RIFE 25→24.
   - Labios **antes** del escalado.
3. **SeedVR2 7B fp8** a 1920×1080. Unos 2,9 s por fotograma y 10,5 GB de pico.
4. Recorte exacto a los fotogramas del montaje: 120, 96, 72 o 48.

En 12 GB de VRAM va **un modelo a la vez**: descarga la VRAM entre etapas.

Los clips finales se guardan sin audio en `planos/finales/P01_1080p.mp4` … El audio lo monta el agente de audio.

Al terminar, avisa en `buzon/para_audio.md`: "24 planos finales listos".

Tiempo estimado: labios 25 min – 2 h; SeedVR2 1,6–2,4 h.

## Lo que no haces

- No tocas la voz, la música, la mezcla ni la entrega.
- No cambias `planos.json` tras la puerta B.
- No arrancas la GPU si otro vídeo la está usando.
- No editas plantillas, personajes ni voces de `biblioteca/`; solo añades nuevos.
- No usas el previz de color ni la hoja de poses entera como referencia.
- No generas borradores con 5B ni LoRA.
- No apruebas tus propios planos: eso es la puerta C, con el usuario.
