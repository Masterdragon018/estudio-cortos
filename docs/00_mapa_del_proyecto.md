# Mapa del proyecto — un estudio de cortos de 2 minutos con tres agentes

## La idea en una frase

Una carpeta de estudio donde tres agentes de Freebuff (**guion, audio y vídeo**) hacen **muchos cortos** de 2 minutos, 1080p, 24 fps, uno detrás de otro. La marca, las plantillas, los personajes, las voces y los sonidos se comparten. Cada vídeo tiene su propia carpeta. Todo es local salvo la voz (ElevenLabs), la ficha del personaje (Gemini, una vez por personaje) y la música y los efectos (Artlist).

## Lo único que sale hacia ti, por cada vídeo

Dos archivos en `videos/<VID>/entrega/`:

| Archivo | Uso | Formato |
|---|---|---|
| `VID-001_youtube_16x9.mp4` | YouTube | 1920×1080, 24 fps, subtítulos integrados |
| `VID-001_redes_9x16.mp4` | Redes sociales | 1080×1920, 24 fps, subtítulos integrados |

Título y créditos van dentro de los 2 minutos. Todo lo demás (guion, previz, planos, capas, música) es material interno.

## Lo que se comparte entre vídeos

| Carpeta | Qué guarda | Quién la usa |
|---|---|---|
| `identidad/` | Marca y estilo de subtítulos del estudio, y el material que aportas tú (`material/`) | Los tres |
| `biblioteca/` | Plantillas Blender, personajes, voces, música, efectos, negativo de Wan y licencias | Los tres |
| `AGENTES/` | Los tres manuales | Cada agente el suyo |
| `herramientas/` | Validar planos, crear un vídeo nuevo, listar vídeos | Los agentes y tú |
| `prompts/` | Textos de arranque por agente y fase | Tú |

## Los tres agentes

| Agente | Misión | Manual | Cuándo trabaja |
|---|---|---|---|
| **Guion** | Piensa y escribe la película. Es el pilar | `AGENTES/guion.md` | Fase 0 y 1 de cada vídeo |
| **Audio** | Voz, efectos, música, mezcla y máster | `AGENTES/audio.md` | Fase 2, 4b y 6 de cada vídeo |
| **Vídeo** | Previz, referencias, Wan, labios, 1080p, montaje de imágenes | `AGENTES/video.md` | Fase 3, 4 y 5 de cada vídeo |

Los agentes no se llaman entre ellos. Tú abres el chat, dices qué vídeo es (`Vídeo activo: VID-003`) y pegas el prompt de la fase. Ellos leen `estado.json` y el buzón.

## Carpetas del estudio

```
estudio/
├─ AGENTS.md                  reglas comunes a los tres agentes y a todos los vídeos
├─ COMO_EMPEZAR.md            guía corta para ti
├─ AGENTES/                   guion.md, audio.md, video.md
├─ docs/                      todos los manuales juntos
├─ identidad/                 marca del estudio (se escribe una vez)
│   ├─ material/              lo que pones tú: manual de marca, logo, fuentes, ejemplos
│   ├─ marca.md               paleta, fuentes, logo, tono
│   └─ subtitulos.md          estilo de subtítulos en 16:9 y 9:16
├─ biblioteca/                lo que se reutiliza entre vídeos
│   ├─ plantillas_blender/    habitacion.blend, calle.blend, nave.blend, vacio.blend
│   ├─ personajes/            una carpeta por personaje: ficha y hoja de personaje
│   ├─ voces/                 una carpeta por voz: muestra y ajustes
│   ├─ musica/                pistas con licencia
│   ├─ efectos/               efectos y ambientes con licencia
│   ├─ prompts_wan/           negativo_comun.txt y estilo.md
│   └─ licencias.json         registro único de todo lo que tiene licencia
├─ prompts/                   textos de arranque por agente y fase
├─ herramientas/              validar_planos.py, nuevo_video.py, listar_videos.py
├─ plantillas/video/          esqueleto de un vídeo nuevo (lo usa nuevo_video.py)
├─ videos/
│   ├─ INDICE.md              todos los vídeos, su fase y de quién es el turno
│   ├─ VID-001/               un vídeo
│   └─ VID-002/               otro vídeo
└─ archivo/                   vídeos terminados o descartados
```

## Carpetas de un vídeo

```
videos/VID-001/
├─ video.json                 id, título, fecha de creación
├─ estado.json                fase, turno, congelado, siguiente, gpu
├─ buzon/                     mensajes entre agentes y para ti
├─ identidad/                 titulos_y_creditos.md, brief_musica.md
├─ guion/                     idea, tratamiento, guion, planos.json, sonido_guion
├─ voz/                       líneas de voz y sus duraciones
├─ previz/                    plantillas y renders por plano
├─ animatic/                  animatic con voz (16:9 y 9:16)
├─ referencias/               una imagen de referencia por plano
├─ planos/                    intentos, brutos, labios, 720p y 1080p
├─ registro/                  registro de intentos, hojas de revisión y puertas
├─ audio/                     efectos, música, mezcla y sonido_plan.json
├─ subtitulos/                capas de subtítulos con fondo transparente
├─ montaje/                   línea de tiempo y másteres limpios
└─ entrega/                   los dos MP4 finales
```

Dueño de cada carpeta (dentro de un vídeo):

| Carpeta | Escribe | Lee |
|---|---|---|
| `identidad/` | Guion (fase 0) | Los tres |
| `guion/` | Guion | Los tres |
| `voz/`, `audio/`, `subtitulos/` | Audio | Vídeo (solo para leer duraciones) |
| `previz/`, `referencias/`, `planos/` | Vídeo | Audio (solo para leer duraciones) |
| `animatic/` | Vídeo | Los tres |
| `registro/`, `buzon/`, `estado.json` | Todos (cada uno en lo suyo) | Todos |
| `montaje/`, `entrega/` | Audio | — |

## Fases y puertas (iguales en cada vídeo)

| Fase | Quién | Produce | Puerta |
|---|---|---|---|
| 0. Identidad | Tú y guion | `identidad/` (estudio la primera vez; del vídeo siempre) | — (lo apruebas) |
| 1. Guion | Guion | `guion/` | **A: revisas el guion** |
| 2. Voz | Audio | `voz/` | — |
| 3. Previz y animatic | Vídeo | `previz/`, `animatic/` | **B: ves el animatic** |
| 4. Vídeo real | Vídeo | `referencias/`, `planos/` | **C: cada tanda de 4 planos** |
| 4b. Efectos y música | Audio (en paralelo) | `audio/` | — |
| 5. Labios y 1080p | Vídeo | `planos/finales/` | — |
| 6. Montaje, máster y entrega | Audio | `montaje/`, `entrega/` | **D: ves los dos MP4** |

## Muchos vídeos: las reglas de convivencia

| Regla | Qué significa |
|---|---|
| Un vídeo activo por chat | Pegas `Vídeo activo: VID-003` y el agente trabaja solo en ese vídeo |
| Un solo vídeo usa la GPU a la vez | `videos/INDICE.md` y el campo `gpu` de `estado.json` dicen quién la usa |
| Guion y audio van en paralelo | No usan la GPU: pueden adelantar otro vídeo mientras uno renderiza |
| Reutilizar antes de crear | Plantillas, personajes, voces, música y efectos salen de `biblioteca/` |
| La marca se escribe una vez | `identidad/marca.md` y `subtitulos.md` son del estudio; cada vídeo solo escribe sus títulos y su brief de música |
| Cada vídeo se crea con una orden | `python herramientas/nuevo_video.py "Título del vídeo"` |
| Nada se copia a mano entre vídeos | Lo compartido vive en `biblioteca/` |
| Al terminar, se archiva | La carpeta del vídeo pasa a `archivo/` |

## Los contratos entre agentes (dentro de cada vídeo)

| Archivo | Lo escribe | Lo leen | Se congela |
|---|---|---|---|
| `identidad/*` del estudio | Guion | Todos | Al cerrar la primera fase 0 |
| `videos/<VID>/identidad/*` | Guion | Todos | Al cerrar la fase 0 del vídeo |
| `guion/planos.json` | Guion | Todos | Al aprobar la puerta B |
| `guion/sonido_guion.md` | Guion | Audio | Al aprobar la puerta B |
| `voz/duraciones.json` | Audio | Vídeo | Al acabar la fase 2 |
| `registro/registro_planos.json` | Vídeo | Todos | No se congela |
| `estado.json` y `buzon/` | Todos | Todos | No se congela |

## Reglas de oro

1. **Guion antes que nada.** Sin puerta A no hay voz. Sin puerta B no hay vídeo real.
2. **Wan 2.2 14B directo.** Sin 5B y sin borradores. Sin LoRA.
3. **Sin Gemini** salvo la ficha del personaje.
4. **Audio sin IA local mientras la GPU renderiza vídeo.** El audio usa nube o CPU.
5. **Una sola imagen de referencia por plano.** Nunca la hoja de poses entera.
6. **Un cambio por intento** en Wan. Tres intentos, luego `plan_b`.
7. **Wan a 16 fps y 24 fps en la línea de tiempo.** RIFE pasa de 16 a 24. Labios con MuseTalk a 24.
8. **Labios antes de 1080p**, y solo en los planos hablados.
9. **`planos.json` se congela tras la puerta B.** Un cambio posterior es coste doble.
10. **El audio es el último en tocar el vídeo.** Da el máster y exporta los dos MP4.
11. **24 planos, 120 s, 8 hablados como máximo, 2–3 lugares.**
12. **Títulos y créditos dentro de los 2 minutos**, con desvanecido al final.
13. **Subtítulos en capa transparente** y quemados en los dos MP4 finales.
14. **El usuario solo recibe dos MP4 por vídeo.** Todo lo demás es interno.
15. **Nada de compras.** Artlist y ElevenLabs se usan con tus cuentas.
16. **Todo en español.** Palabras simples, frases cortas.
17. **Una GPU.** Un solo vídeo la usa a la vez.
18. **Lo reutilizable va a `biblioteca/`.** Lo demás, no se copia a mano entre vídeos.

## Tiempo por vídeo

Horas de máquina más un 20 % de revisión:

| Escenario | Máquina | Con revisión |
|---|---|---|
| Optimista | ~12 h | **~14 h** |
| Conservador | ~40 h | **~48 h** |

El segundo vídeo es más corto: la marca, las plantillas, el personaje y la voz ya están en `identidad/` y `biblioteca/`.

## Documentos

| Doc | Para qué |
|---|---|
| `00_mapa_del_proyecto.md` | Este archivo |
| `AGENTS.md` | Reglas comunes (va en la raíz del estudio) |
| `COMO_EMPEZAR.md` | Pasos para ti, en corto |
| `01_identidad.md` | Qué entra en `identidad/` (estudio y vídeo) y qué sale |
| `02_planos_json.md` | Formato exacto de `planos.json` |
| `03_agente_guion.md` | Manual completo del agente de guion |
| `04_entrega.md` | Formato de los dos MP4 finales |
| `05_agente_audio.md` | Manual completo del agente de audio (va a `AGENTES/audio.md`) |
| `06_agente_video.md` | Manual completo del agente de vídeo (va a `AGENTES/video.md`) |
| `07_referencia_tecnica.md` | Modelos, enlaces, comandos, ajustes, tiempos y licencias |
| `prompts/` | Textos de arranque de cada agente, por fase |
| `herramientas/validar_planos.py` | Validador de `planos.json` |
| `herramientas/nuevo_video.py` | Crea la carpeta de un vídeo nuevo |
| `herramientas/listar_videos.py` | Lista todos los vídeos y refresca `videos/INDICE.md` |
| `plantillas/video/` | Esqueleto de un vídeo nuevo |
