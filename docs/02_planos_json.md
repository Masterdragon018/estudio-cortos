# Contrato: `guion/planos.json`

Es el archivo más importante del vídeo. Lo escribe el agente de guion en `videos/<VID>/guion/planos.json`. Lo leen los tres. Manda sobre el vídeo, la voz y el audio de ese vídeo.

Se congela al aprobar la puerta B (animatic). Cambiarlo después cuesta doble.

## Reglas

- 24 planos, `P01` a `P24`.
- Duración total **120 s ± 2**, sin contar créditos aparte (los créditos van dentro).
- Duración de cada plano: **2, 3, 4 o 5 segundos**, en pasos de 1 segundo.
- 8 planos hablados como máximo. Mejor 5 o 6.
- 2–3 lugares distintos.
- Campos con valor `null` permitidos. Los vacíos se escriben `""`, no se omiten.
- `hoja_ref` es la ruta, desde la raíz del estudio, de la hoja del personaje en `biblioteca/personajes/`.
- El agente de guion escribe hasta `plan_b`. El agente de vídeo rellena después los campos marcados como suyos en `registro/registro_planos.json`.

## Frecuencias y duraciones

Wan trabaja a **16 fps** y admite `4n+1` fotogramas. La línea de tiempo final va a **24 fps**.

| Duración en guion | Fotogramas Wan (16 fps) | Duración real Wan | Fotogramas en montaje (24 fps) |
|---|---|---|---|
| 2 s | 33 | 2,06 s | 48 |
| 3 s | 49 | 3,06 s | 72 |
| 4 s | 65 | 4,06 s | 96 |
| 5 s | 81 | 5,06 s | 120 |

El montaje recorta a la duración en guion. El sobrante de 0,06 s se descarta.

## Esquema

```json
{
  "version": 1,
  "titulo": "Título del corto",
  "idioma": "es",
  "duracion_total_s": 120,
  "fps_final": 24,
  "formato": "16:9",
  "zona_segura_9x16": 0.56,
  "personajes": [
    {
      "id": "PERSONAJE_1",
      "nombre": "Mara",
      "edad": "30",
      "fisico": "Descripción breve y fija",
      "ropa": "Lo que lleva durante todo el corto",
      "color_caja": "#E4572E",
      "hoja_ref": "biblioteca/personajes/mara/hoja.png",
      "voz": {
        "voz_id": "elegida en fase 2",
        "ajustes": {}
      }
    }
  ],
  "lugares": [
    {
      "id": "LUGAR_1",
      "nombre": "Habitación",
      "plantilla_blender": "habitacion",
      "nota": "Una habitación con cama y ventana"
    }
  ],
  "planos": [
    {
      "id": "P01",
      "dur_s": 5,
      "tipo": "plano general",
      "angulo": "frontal",
      "camara": "fija",
      "lugar": "LUGAR_1",
      "personaje": "PERSONAJE_1",
      "pose": "De pie junto a la ventana, de espaldas",
      "expresion": "No se ve la cara",
      "accion": "La luz de la tarde entra mientras ela respira despacio.",
      "encuadre": "Personaje en el centro de la zona segura 9:16",
      "voz": null,
      "hablado": false,
      "off": false,
      "sonido": "Calma de la tarde. Un pájaro lejano.",
      "riesgo": "bajo",
      "plan_b": null,
      "notas_continuidad": "Primer plano. La luz vendrá del mismo lado en todo el corto."
    }
  ]
}
```

## Campos de cada plano

| Campo | Quién | Valores | Qué significa |
|---|---|---|---|
| `id` | Guion | `P01` … `P24` | Número fijo del plano |
| `dur_s` | Guion | 2, 3, 4 o 5 | Segundos en montaje |
| `tipo` | Guion | general, medio, primer plano, detalle, plano de dos, off | Tamaño del plano |
| `angulo` | Guion | frontal, perfil, tres cuartos, desde arriba, desde abajo, espaldas | Posición de la cámara |
| `camara` | Guion | fija, paneo izquierda, paneo derecha, tilt, seguimiento, acercamiento | Movimiento. Simple, corto y suave |
| `lugar` | Guion | `id` de `lugares` | Dónde pasa |
| `personaje` | Guion | `id` de `personajes` o `null` | Quién sale. `null` en planos de objeto o lugar |
| `pose` | Guion | Texto | Qué hace el cuerpo en el primer fotograma. Una sola pose |
| `expresion` | Guion | Texto | Qué cara pone. Si no se ve la cara, se escribe |
| `accion` | Guion | Texto | Un solo movimiento o cambio en 5 segundos |
| `encuadre` | Guion | Texto | Dónde está el personaje y cómo respeta la zona segura |
| `voz` | Guion | `{id, texto}` o `null` | Frase que se dice |
| `hablado` | Guion | verdadero o falso | Si se ve la boca al hablar |
| `off` | Guion | verdadero o falso | Si la voz suena sin que el personaje esté en pantalla |
| `sonido` | Guion | Texto | **Obligatorio.** Qué se oye: ambiente, golpes, silencio |
| `riesgo` | Guion | bajo, medio, alto | Dificultad para Wan: cara, manos, movimiento, texto |
| `plan_b` | Guion | Objeto o `null` | Alternativa más fácil con la misma duración y el mismo sonido |
| `notas_continuidad` | Guion | Texto | Lo que debe enlazar con el plano anterior y el siguiente |

## Ficha de `plan_b`

Obligatoria cuando `riesgo` es `alto`. También en los planos hablados y en los primeros planos.

| Campo | Qué es |
|---|---|
| `tipo` | general, medio, detalle, off, espaldas… |
| `pose` | Qué se ve, sin cara o con la cara menos protagonista |
| `accion` | Un solo cambio en el plano |
| `encuadre` | Dónde queda el personaje en la zona segura |
| `porque` | Qué parte difícil evita (manos, discurso largo, movimiento rápido) |

Reglas del plan B:

- Misma duración, mismo lugar, mismo `sonido`.
- No cambia el ritmo ni el montaje.
- No puede llevar voz en pantalla.
- El plan B nunca es un plano distinto de la historia: es otra forma de contar el mismo momento.

## Reglas de voz en el archivo

- `voz` lleva `{ "id": "V01", "texto": "Frase exacta." }`.
- `hablado` es verdadero solo si se ve la boca en el plano.
- `off` es verdadero si la frase suena sobre otra imagen.
- Una frase cabe en un plano. Si no cabe, se parte en dos.
- La frase más larga tiene 12 palabras como máximo.
- No se escribe voz en off para describir lo que ya se ve.

## Qué valida `herramientas/validar_planos.py`

| Comprobación | Falla si |
|---|---|
| Campos presentes | Falta algún campo del esquema |
| Número de planos | No hay 24 |
| Duración total | Suma fuera de 118–122 s |
| Duraciones | Alguna no es 2, 3, 4 o 5 |
| Hablados | Más de 8 |
| Palabras por frase | Alguna frase supera 12 palabras |
| Lugares | Más de 3 |
| `sonido` | Alguno vacío |
| `plan_b` | Riesgo alto sin plan B |
| `plan_b` con voz | Plan B con `hablado` verdadero |
| Zona segura | Falta `encuadre` en planos de personaje |

El agente de guion pasa el validador antes de la puerta A:

```
python herramientas/validar_planos.py videos/VID-001/guion/planos.json
```

## Ejemplo de plano hablado con plan B

```json
{
  "id": "P14",
  "dur_s": 5,
  "tipo": "primer plano",
  "angulo": "frontal",
  "camara": "fija",
  "lugar": "LUGAR_1",
  "personaje": "PERSONAJE_1",
  "pose": "Sentada en la cama, mira a cámara",
  "expresion": "Cansada, pero firme",
  "accion": "Traga saliva y niega con la cabeza",
  "encuadre": "Cara en la mitad superior de la zona segura 9:16",
  "voz": { "id": "V08", "texto": "No puedo quedarme aquí sentada." },
  "hablado": true,
  "off": false,
  "sonido": "La habitación en silencio. Su respiración.",
  "riesgo": "alto",
  "plan_b": {
    "tipo": "detalle",
    "pose": "Sus manos aprietan la sábana",
    "accion": "Los dedos se cierran y sueltan",
    "encuadre": "Manos en el centro de la zona segura",
    "porque": "Evita labios y rostro en primer plano"
  },
  "notas_continuidad": "La luz sigue viniendo de la ventana a la izquierda."
}
```

## Campos que añade el agente de vídeo (no van en `planos.json`)

En `registro/registro_planos.json`, por plano:

| Campo | Ejemplo |
|---|---|
| `referencia` | `referencias/P01.png` |
| `profundidad` | `previz/profundidad/P01.mp4` |
| `prompt_wan` | Texto final del prompt |
| `negativo` | El negativo fijo del estudio (`biblioteca/prompts_wan/negativo_comun.txt`) |
| `semilla` | 123456 |
| `intentos` | Lista de intentos con qué se cambió |
| `estado` | pendiente / aprobado / plan_b / descartado |
| `final_720p` | Ruta del 720p con labios |
| `final_1080p` | Ruta del 1080p escalado |

## Después de la puerta B

`planos.json` queda congelado. Un cambio solo se hace por orden escrita del usuario y se anota en `guion/cambios.md`:

| Fecha | Plano | Cambio | Motivo | Coste |
|---|---|---|---|---|
