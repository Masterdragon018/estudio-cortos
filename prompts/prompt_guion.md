# Prompt del agente de guion

Cambia `VID-001` por el vídeo con el que quieras trabajar.

## Fase 0a — Marca del estudio (solo la primera vez, si falta `identidad/marca.md`)

```
Vídeo activo: VID-001
Lee AGENTS.md, AGENTES/guion.md, videos/VID-001/video.json,
videos/VID-001/estado.json, videos/VID-001/buzon/ e identidad/material/.
Eres el agente de guion. Estamos en la fase 0a: la marca del estudio.
No existe identidad/marca.md. Ya he puesto mis documentos en identidad/material/.
Léelos, hazme solo las preguntas que falten y escribe
identidad/marca.md e identidad/subtitulos.md.
Enséñame un resumen corto para aprobarlo. No pases a la fase 0b hasta que yo diga sí.
```

## Fase 0b — Identidad del vídeo (títulos y brief de música)

```
Vídeo activo: VID-001
Lee AGENTS.md, AGENTES/guion.md, videos/VID-001/video.json,
videos/VID-001/estado.json, videos/VID-001/buzon/, identidad/marca.md
e identidad/subtitulos.md.
Eres el agente de guion. Estamos en la fase 0b de este vídeo:
títulos, créditos y brief de música.
Escribe videos/VID-001/identidad/titulos_y_creditos.md y
videos/VID-001/identidad/brief_musica.md, siguiendo la marca del estudio.
Antes de preguntarme, mira el buzón y el material.
Enséñame un resumen corto para aprobarlo. No pases a la historia hasta que yo diga sí.
```

## Fase 1 — Historia

```
Vídeo activo: VID-001
Lee AGENTS.md, AGENTES/guion.md, videos/VID-001/video.json,
videos/VID-001/estado.json, videos/VID-001/buzon/, la marca del estudio,
videos/VID-001/identidad/ y biblioteca/personajes/.
Eres el agente de guion. La identidad ya está aprobada.
Trabaja la historia con tu método: idea.md, tratamiento.md, guion.md,
planos.json (con plan_b en los planos de riesgo alto) y sonido_guion.md.
Reutiliza personajes de biblioteca/personajes/ si sirven.
Pasa herramientas/validar_planos.py antes de enseñarme nada.
Cuando esté, preséntame la puerta A: logline, guion entero, tabla de planos,
planos de riesgo y su plan B, decisiones de producción y tu duda principal.
No cierres la puerta sin mi sí.
```
