#!/usr/bin/env python3
"""Valida planos.json de un video segun el contrato del estudio.

Uso:
    python herramientas/validar_planos.py videos/VID-001/guion/planos.json

Salida: lista de errores. Codigo 0 si todo pasa, 1 si hay errores.
"""

import json
import sys

DURACIONES_VALIDAS = (2, 3, 4, 5)
MAX_PLANOS = 24
MAX_HABLADOS = 8
MAX_PALABRAS_FRASE = 12
MAX_LUGARES = 3
TOTAL_MIN = 118
TOTAL_MAX = 122

CAMPOS = [
    "id", "dur_s", "tipo", "angulo", "camara", "lugar", "personaje",
    "pose", "expresion", "accion", "encuadre", "voz", "hablado", "off",
    "sonido", "riesgo", "plan_b", "notas_continuidad",
]
RIESGOS = ("bajo", "medio", "alto")
PLAN_B = ["tipo", "pose", "accion", "encuadre", "porque"]


def validar(datos):
    errores = []

    if not isinstance(datos, dict):
        return ["El archivo no es un objeto JSON"]

    for campo in ("version", "titulo", "duracion_total_s", "fps_final",
                  "personajes", "lugares", "planos"):
        if campo not in datos:
            errores.append(f"Falta el campo general: {campo}")

    lugares = datos.get("lugares") or []
    if len(lugares) > MAX_LUGARES:
        errores.append(f"Hay {len(lugares)} lugares; el maximo es {MAX_LUGARES}")
    ids_lugares = {l.get("id") for l in lugares if isinstance(l, dict)}

    personajes = datos.get("personajes") or []
    ids_personajes = {p.get("id") for p in personajes if isinstance(p, dict)}

    planos = datos.get("planos") or []
    if len(planos) != MAX_PLANOS:
        errores.append(f"Hay {len(planos)} planos; deben ser {MAX_PLANOS}")

    total = 0
    hablados = 0
    for i, p in enumerate(planos):
        nombre = p.get("id", f"plano #{i + 1}")
        if not isinstance(p, dict):
            errores.append(f"{nombre}: no es un objeto")
            continue

        for campo in CAMPOS:
            if campo not in p:
                errores.append(f"{nombre}: falta el campo '{campo}'")

        dur = p.get("dur_s")
        if dur not in DURACIONES_VALIDAS:
            errores.append(f"{nombre}: dur_s={dur!r}; debe ser 2, 3, 4 o 5")
        else:
            total += dur

        if p.get("lugar") not in ids_lugares:
            errores.append(f"{nombre}: lugar '{p.get('lugar')}' no esta en lugares")

        pers = p.get("personaje")
        if pers is not None and pers not in ids_personajes:
            errores.append(f"{nombre}: personaje '{pers}' no esta en personajes")

        if p.get("hablado"):
            hablados += 1
            if not p.get("voz"):
                errores.append(f"{nombre}: hablado sin voz")
            if p.get("plan_b") is None:
                errores.append(f"{nombre}: hablado sin plan_b")
            if p.get("personaje") is None:
                errores.append(f"{nombre}: hablado sin personaje")

        voz = p.get("voz")
        if voz:
            if not isinstance(voz, dict) or not voz.get("texto"):
                errores.append(f"{nombre}: voz sin texto")
            else:
                palabras = len(str(voz["texto"]).split())
                if palabras > MAX_PALABRAS_FRASE:
                    errores.append(
                        f"{nombre}: la frase tiene {palabras} palabras; "
                        f"el maximo es {MAX_PALABRAS_FRASE}"
                    )

        if not p.get("sonido") or not str(p.get("sonido")).strip():
            errores.append(f"{nombre}: sonido vacio")

        if p.get("riesgo") not in RIESGOS:
            errores.append(f"{nombre}: riesgo '{p.get('riesgo')}' no es bajo, medio o alto")

        if p.get("personaje") is not None and not p.get("encuadre"):
            errores.append(f"{nombre}: plano de personaje sin encuadre (zona segura 9:16)")

        pb = p.get("plan_b")
        if p.get("riesgo") == "alto" and pb is None:
            errores.append(f"{nombre}: riesgo alto sin plan_b")
        if pb is not None:
            if not isinstance(pb, dict):
                errores.append(f"{nombre}: plan_b debe ser un objeto o null")
            else:
                for campo in PLAN_B:
                    if not pb.get(campo):
                        errores.append(f"{nombre}: plan_b sin '{campo}'")

    if hablados > MAX_HABLADOS:
        errores.append(f"Hay {hablados} planos hablados; el maximo es {MAX_HABLADOS}")

    if not (TOTAL_MIN <= total <= TOTAL_MAX):
        errores.append(f"La duracion total es {total} s; debe estar entre {TOTAL_MIN} y {TOTAL_MAX}")

    declarado = datos.get("duracion_total_s")
    if declarado is not None and declarado != total:
        errores.append(f"duracion_total_s dice {declarado} s, pero la suma de planos es {total} s")

    return errores


def main():
    if len(sys.argv) != 2:
        print("Uso: python herramientas/validar_planos.py videos/VID-001/guion/planos.json")
        return 1
    try:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            datos = json.load(f)
    except FileNotFoundError:
        print(f"No existe: {sys.argv[1]}")
        return 1
    except json.JSONDecodeError as e:
        print(f"JSON invalido: {e}")
        return 1

    errores = validar(datos)
    if errores:
        print(f"{len(errores)} errores:")
        for e in errores:
            print(f"- {e}")
        return 1

    print("OK: planos.json cumple el contrato.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
