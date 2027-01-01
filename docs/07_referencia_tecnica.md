# Referencia técnica — todo lo que sabemos

## Equipo y entorno

| Pieza | Dato |
|---|---|
| GPU | RTX 3060, 12 GB |
| Disco | Más de 300 GB para el estudio |
| Sistema | Windows, con terminal (bash o PowerShell) |
| Harness | Freebuff, en local. Los tres agentes comparten carpeta. Muchos vídeos, uno por chat |
| Salida | 1080p, 24 fps, 16:9 y 9:16 |

## Modelos y servicios

| Pieza | Modelo o servicio | Dónde corre | Notas |
|---|---|---|---|
| Guion | Agente de guion (Freebuff) | Local | Sin GPU |
| Ficha del personaje | Nano Banana 3 | Nube, cuenta del usuario | Una vez por personaje; se reutiliza. 2K, fondo liso, sin texto. 4 imágenes de personaje entre 14 referencias. Marca de agua SynthID y C2PA |
| Referencias | Flux 1 Krea dev + PuLID-FLUX v0.9.1 (`--name flux-krea-dev`) | Local, GPU | ~12 GB. No comercial; uso interno vale. Usa una sola cara |
| Voz | ElevenLabs | Nube | Una voz, ajustes fijos, marcas por palabra. 1.000–1.500 caracteres por 2 min |
| Música y efectos | Artlist | Nube, cuenta del usuario | Script de descarga lo configura el usuario. Licencia ligada a la suscripción |
| Vídeo | Wan 2.2 Fun Control 14B GGUF Q4_K_M + Lightning 4 pasos | Local, GPU | 720p, 16 fps, 4 pasos |
| Labios | MuseTalk 1.5 (4 GB) o LatentSync 1.5 (8 GB, 25 fps) | Local, GPU | Solo planos hablados, antes del escalado |
| Escalado | SeedVR2 7B fp8 | Local, GPU | 1080p, ~2,9 s por fotograma, 10,5 GB de pico |
| Interpolación | RIFE (nodo de ComfyUI) | Local, GPU | 16 → 24 fps |
| Previz | Blender headless + Cycles | Local, GPU | 1 muestra, PNG gris 16 bits |
| Montaje | HyperFrames (HeyGen, Apache 2.0) | Local | `npx hyperframes init` y `npx hyperframes render`. Node 22.19+, FFmpeg, Chrome |
| Medición de audio | ffmpeg, ffprobe, librosa, pyloudnorm, YAMNet, Whisper.cpp | CPU | Sin IA en GPU mientras renderiza vídeo |
| Revisión de vídeo | ffmpeg, OpenCV, Pillow/NumPy, InsightFace ArcFace, CLIP/DINOv2, Laplacian/BRISQUE | CPU | Hojas de revisión |

Descartado: Wan 5B, LoRA, Gemini para cualquier cosa que no sea la ficha, CLAP, modelos de audio en GPU.

## Enlaces

| Recurso | Enlace |
|---|---|
| Wan 2.2 Fun Control (ComfyUI) | https://docs.comfy.org/tutorials/video/wan/wan2-2-fun-control |
| Wan 2.2 Fun Control 14B GGUF | https://huggingface.co/QuantStack/Wan2.2-Fun-A14B-Control-GGUF |
| Wan 2.2 Lightning | https://huggingface.co/lightx2v/Wan2.2-Lightning |
| Wan 2.2 (repositorio) | https://github.com/Wan-Video/Wan2.2 |
| PuLID para Flux | https://github.com/ToTheBeginning/PuLID/blob/main/docs/pulid_for_flux.md |
| SeedVR2 (ComfyUI) | https://docs.comfy.org/tutorials/utility/seedvr2 |
| LatentSync | https://github.com/bytedance/LatentSync |
| HyperFrames | https://github.com/heygen-com/hyperframes |
| HyperFrames (guía) | https://hyperframes.heygen.com/ |

## Tiempos medidos (RTX 3060 12 GB)

| Tarea | Tiempo |
|---|---|
| Wan 14B GGUF Q4 + Lightning 4 pasos, 832×480, 81 fotogramas | ~5–6,5 min por plano |
| Wan 14B a 720p | ~3 veces más: 15–20 min por plano |
| 24 planos a 720p | 6–26 h según rehaces |
| SeedVR2 7B fp8 a 1080p | ~2,9 s por fotograma; 1,6–2,4 h en total |
| Labios (MuseTalk o LatentSync) | 25 min – 2 h |

## Comandos clave

Blender headless:

```
blender -b --factory-startup --disable-autoexec previz/planos/P01.blend ^
  --python-exit-code 1 -P herramientas/render_control.py ^
  -E CYCLES --cycles-device OPTIX -o "//out/depth_####" -F PNG -a
```

Unir profundidad:

```
ffmpeg -framerate 16 -i depth_%04d.png -c:v libx264 -crf 12 -pix_fmt yuv420p depth_control.mp4
```

Medir sonoridad:

```
ffmpeg -i mezcla.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=summary -f null -
```

HyperFrames:

```
npx hyperframes init
npx hyperframes render
```

## Ajustes de Blender

`render_control.py`: `samples=1`, `use_denoising=False`, `max_bounces=0`, `use_adaptive_sampling=False`, `use_persistent_data=True`, `filter_size=0.01`, `use_motion_blur=False`, `use_compositing=False`, `view_transform="Standard"`, 832×480, fps 16, PNG `color_mode="BW"`, `color_depth="16"`.

Blender 5.x: para vídeo directo, `image_settings.media_type='VIDEO'` y luego `file_format='FFMPEG'`. Motor EEVEE: `BLENDER_EEVEE` (hasta 4.1 y desde 5.0) o `BLENDER_EEVEE_NEXT` (4.2–4.5).

## Cifras de sonido

| Dato | Valor |
|---|---|
| Sonoridad de YouTube | −14 LUFS integrados |
| Pico máximo | −1 dBTP |
| Música bajo la voz | 12–18 dB |
| Muestra | 48 kHz |
| Códec de audio del MP4 | AAC 320 kbps |

## Cifras de vídeo

| Dato | Valor |
|---|---|
| Duración | 120 s ± 2 |
| Fotogramas por segundo | 24 en montaje y entrega |
| Fotogramas Wan | 16 fps; 33, 49, 65 u 81 fotogramas |
| Fotogramas en montaje | 48, 72, 96 o 120 |
| Zona segura 9:16 | 56 % central del ancho |
| Códec de entrega | H.264 High 4.2, yuv420p, bt709, CRF 14 o 16–20 Mbps |
| Audio de entrega | AAC 320 kbps, 48 kHz, estéreo |

## Horas de máquina (más 20 % de revisión)

| Fase | Optimista | Conservador |
|---|---|---|
| Identidad y guion | 2 h | 4 h |
| Voz | 45 min | 1,5 h |
| Previz y animatic | 1 h | 2,5 h |
| Referencias | 40 min | 2 h |
| Wan 14B a 720p | 6,2 h | 25,8 h |
| Labios | 25 min | 2 h |
| SeedVR2 | 1,6 h | 2,4 h |
| Audio (en paralelo) | 2 h | 5 h |
| Montaje y entrega | 1,5 h | 3 h |
| **Total con revisión** | **~14 h (2–3 días)** | **~48 h (6–8 días)** |

## Licencias y uso

- Uso **interno**. No se vende.
- Flux 1 Krea dev: no comercial. Aquí no hay problema.
- Artlist: ligado a la suscripción del usuario. Registro único en `biblioteca/licencias.json`. La música y los efectos se guardan en `biblioteca/` para reutilizarlos.
- Nano Banana 3: SynthID y C2PA en las imágenes. Solo se usa para la ficha.
- HyperFrames: Apache 2.0. Exportaciones locales ilimitadas. El Studio web es de pago y no se usa.
