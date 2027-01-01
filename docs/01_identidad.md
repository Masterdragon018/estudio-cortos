# Identidad — lo que se escribe una vez y lo que se escribe por vídeo

La identidad tiene dos niveles:

| Nivel | Dónde vive | Qué contiene | Cuándo se escribe |
|---|---|---|---|
| **Estudio** (compartida) | `identidad/` en la raíz | `marca.md` y `subtitulos.md` | Una sola vez, en la fase 0 del primer vídeo |
| **Vídeo** | `videos/<VID>/identidad/` | `titulos_y_creditos.md` y `brief_musica.md` | En la fase 0 de cada vídeo |

La identidad del estudio se congela cuando la apruebas. Todos los vídeos la usan. Un vídeo no cambia la marca; si de verdad hace falta, lo decides tú y se anota.

## Qué pones tú

En `identidad/material/`:

- Tu **manual de marca** (colores, tipografías, logo, tono).
- Ejemplos de vídeos que te gusten.
- Público objetivo, plataformas y objetivo.
- Cualquier texto de marca o plantilla que ya uses.
- Tu **logotipo** y sus variantes (color y blanco).
- Tu **música** de referencia, si la tienes.

Estos archivos son tuyos: los agentes los leen y no los tocan.

## Qué produce el agente de guion contigo

### Fase 0a — Estudio (solo la primera vez)

Si falta `identidad/marca.md`, el agente de guion escribe:

| Archivo | Qué contiene |
|---|---|
| `identidad/marca.md` | Resumen operativo: paleta con códigos, fuentes, logo, tono |
| `identidad/subtitulos.md` | Estilo de los subtítulos en 16:9 y en 9:16 |

Tú los repasas. La fase 0 no se cierra sin tu visto bueno.

### Fase 0b — Cada vídeo

Con la marca ya cerrada, el agente de guion escribe en la carpeta del vídeo:

| Archivo | Qué contiene |
|---|---|
| `videos/<VID>/identidad/titulos_y_creditos.md` | Cómo se ven el título y los créditos de este vídeo |
| `videos/<VID>/identidad/brief_musica.md` | Ánimo, instrumentos, referencias y lo que no se quiere |

Los dos salen de `marca.md` y de lo que pidas para ese vídeo.

## Quién lee qué

| Archivo | Guion | Audio | Vídeo |
|---|---|---|---|
| `identidad/marca.md` | Sí | Sí | Sí |
| `identidad/subtitulos.md` | Sí | Sí | Sí |
| `videos/<VID>/identidad/titulos_y_creditos.md` | Lo escribe | Sí | Sí |
| `videos/<VID>/identidad/brief_musica.md` | Lo escribe | Sí | — |

## Reglas de los títulos y créditos

- Van **dentro de los 2 minutos**.
- **Sin cartulina negra.** El último plano se desvanece y sobre él entran los créditos, o los créditos entran poco a poco sobre la última imagen.
- Se pueden integrar al principio si el estilo lo pide (por ejemplo, el título sobre el primer plano).
- El texto se escribe en `titulos_y_creditos.md`, línea por línea, con duración aproximada.
- Deben caber en las dos versiones: 16:9 y 9:16.
- El texto se renderiza con HyperFrames (texto nítido), no dentro de Wan.

## Reglas de los subtítulos

- Son un estilo textual, no un archivo de subtítulos. El agente de audio crea la capa.
- Idioma y puntuación: en español, con tildes y signos correctos.
- Dos líneas como máximo. De 4 a 6 palabras por línea.
- Posición en 16:9: parte baja, dentro del 12 % inferior, sin tapar caras.
- Posición en 9:16: tercio inferior, más arriba que en 16:9, por los botones de las redes.
- Salen del texto escrito, no de transcripción automática: la voz y los subtítulos dicen lo mismo.
- Los tiempos salen de las marcas por palabra de ElevenLabs.
- El estilo describe: fuente, tamaño, color, color de borde o caja, mayúsculas o no, si aparecen palabra a palabra o de golpe.

## La zona segura de la versión vertical

Para el 9:16 se recorta el 16:9. El recorte que cabe es el **56 % central del ancho** (1080 de 1920 píxeles).

| Elemento | Regla |
|---|---|
| Personaje y acción | Dentro del 56 % central desde el previz |
| Títulos | Dentro de la zona segura de las dos versiones |
| Créditos | En el tercio inferior del 9:16 y en el centro del 16:9 |
| Subtítulos | Se colocan aparte en cada versión |
| Logo | En `titulos_y_creditos.md` se indica dónde va en cada versión |

El agente de vídeo comprueba esa zona en el previz antes de rodar. Si un plano la rompe, se marca en la hoja de revisión y se corrige.

## Qué hace cada agente con la identidad

| Agente | Uso |
|---|---|
| Guion | Tono de los textos, nombre del corto, estructura de títulos |
| Vídeo | Colores de las cajas en Blender, plantillas, marco de los títulos, logo |
| Audio | Ánimo de la música, cortina de entrada y salida, tono de la voz, estilo de subtítulos |

## Qué no va aquí

- El guion. Eso va en `guion/` del vídeo.
- Reglas de otros agentes.
- Copias de los manuales.

## Al cerrar la fase 0

Si es la primera vez, el agente de guion escribe `estudio`: `identidad/marca.md` y `identidad/subtitulos.md`, y lo apunta en el `estado.json` del vídeo con `"congelado": ["identidad_estudio"]`.

En cada vídeo, al cerrar la fase 0, el agente de guion escribe en `videos/<VID>/estado.json`:

```json
{
  "fase": "1_guion",
  "turno": "guion",
  "congelado": ["identidad"],
  "siguiente": "guion"
}
```

Y te avisa: "Identidad lista. Ahora la historia".
