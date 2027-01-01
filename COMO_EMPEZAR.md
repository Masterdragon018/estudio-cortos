# Cómo empezar

## 1. Prepara la carpeta

Copia la carpeta `estudio/` a tu disco, por ejemplo a `D:\estudio`.

Pon tu material de marca en `estudio\identidad\material\`: manual de marca, logo, fuentes, ejemplos, lo que tengas.

## 2. Crea el primer vídeo

En una terminal, dentro de `estudio`:

```
python herramientas/nuevo_video.py "Título del primer vídeo"
```

Crea `videos\VID-001\` con todas las carpetas, su `estado.json` y su buzón. Te dice el ID.

## 3. Abre el chat de guion

Abre un chat de Freebuff en la carpeta `estudio` y pega el bloque de `prompts\prompt_guion.md` que toque. Cambia `VID-001` por el ID que te dio el paso 2.

- **Fase 0** la primera vez: el agente lee tu marca y escribe `marca.md` y `subtitulos.md` del estudio, y los títulos y el brief de música del vídeo.
- **Fase 1**: escribe la historia y los 24 planos. Te enseña el guion (puerta A).
- Cuando digas sí, el proyecto sigue con **audio** (voz) según el buzón y el prompt.

Cada vez que un agente termina, apunta en `estado.json` de quién es el turno. Si abres el chat de un agente al que no le toca, te lo dice y no trabaja.

## 4. Ve por dónde va cada vídeo

```
python herramientas\listar_videos.py
```

Te muestra una tabla con todos los vídeos, su fase, de quién es el turno y si alguno usa la GPU. También refresca `videos\INDICE.md`.

## 5. Cuantos más vídeos, más fácil

| Primera vez | Siguientes vídeos |
|---|---|
| La marca se escribe una vez | La marca ya está: solo se escriben los títulos y el brief de música |
| El personaje y su hoja de personaje se guardan en `biblioteca\personajes\` | Se reutiliza el mismo personaje sin volver a generarlo |
| La voz se guarda en `biblioteca\voces\` | Se reutiliza la misma voz y los mismos ajustes |
| Las plantillas de Blender se guardan en `biblioteca\plantillas_blender\` | Se reutilizan tal cual, o se añade una nueva |
| Música y efectos se guardan en `biblioteca\musica\` y `biblioteca\efectos\` | Se reutilizan si la licencia lo permite |

Regla de la GPU: **un solo vídeo renderiza a la vez**. Puedes tener otro vídeo escribiendo guion o preparando audio al mismo tiempo.

## 6. Cuando un vídeo termina

Cuando apruebes los dos MP4 (puerta D), mueve `videos\VID-001\` a `archivo\`. La entrega es la carpeta `entrega\` dentro del vídeo.
