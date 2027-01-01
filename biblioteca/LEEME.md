# Biblioteca — lo que se reutiliza entre vídeos

Aquí se guarda todo lo que sirve para más de un vídeo. **Antes de crear algo, mira aquí.** Si ya existe, se usa. Si es nuevo, se guarda.

| Carpeta | Qué guarda | Quién la llena | Archivos |
|---|---|---|---|
| `plantillas_blender/` | Escenarios del previz | Vídeo | `habitacion.blend`, `calle.blend`, `nave.blend`, `vacio.blend`… |
| `personajes/` | Fichas y hojas de personaje | Guion (ficha) y Vídeo (hoja) | `biblioteca/personajes/mara/ficha.md`, `hoja.png` |
| `voces/` | Voces aprobadas de ElevenLabs | Audio | `biblioteca/voces/<voz>/ajustes_voz.json`, `muestra.mp3` |
| `musica/` | Música con licencia | Audio | `biblioteca/musica/<nombre>.wav` |
| `efectos/` | Efectos, ambientes y room tones con licencia | Audio | `biblioteca/efectos/<nombre>.wav` |
| `prompts_wan/` | Negativo común y hoja de estilo | Vídeo | `negativo_comun.txt`, `estilo.md` |
| `licencias.json` | Registro único de todo lo que tiene licencia | Audio | ver abajo |

## Reglas

- Solo se **añade**. Lo que ya existe no se edita ni se borra. Si hace falta una versión nueva, se añade otra carpeta o archivo con nombre distinto.
- El negativo de Wan es el mismo para todos los vídeos: `prompts_wan/negativo_comun.txt`.
- Un personaje tiene una sola hoja de personaje. Si cambia de ropa o de edad, es otro personaje.
- Una voz tiene unos ajustes fijos. Si hace falta otra voz, es otra carpeta.
- Cada archivo con licencia (música, efectos) se apunta en `licencias.json` con el vídeo donde se usa. El mismo archivo se puede usar en varios vídeos: se añade una línea por vídeo.

## `licencias.json`

Lista de entradas. Una por archivo y vídeo:

```json
[
  {
    "archivo": "biblioteca/musica/tema_principal.wav",
    "nombre": "Nombre de la pista",
    "id": "ID de Artlist",
    "enlace": "https://...",
    "video": "VID-001",
    "planos": ["P04", "P14"],
    "licencia": "Artlist, suscripción del usuario",
    "fecha": "2027-01-01"
  }
]
```
