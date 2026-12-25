"""Comparador de escenarios: el mismo plan bajo distintos "¿y si…?".

Lee `carrera/datos/escenarios.json`, aplica los cambios de cada escenario sobre
una copia de los datos, corre la proyección y arma `exports/comparador-escenarios.html`:
una página con la fecha de graduación de cada escenario en una misma línea de
tiempo y el plan cuatrimestre por cuatrimestre de cada uno, comparado con el
plan base.

Cada escenario pisa lo que diga `cambios`:
  · `estado`      → campos de estado.json por materia (status, intentosFinal, duration…);
  · `finales`     → pins de final (materia → mesa; null = soltar el pin);
  · `cursadas`    → pins de cursada (materia → cuatrimestre; null = soltar);
  · `promociones` → materias que se asumen promocionadas (acepta `ELEC5_*` y
                    `@promocionables` = todas las marcadas promocionables sin cursar);
  · `maxMaterias` → tope de materias por cuatrimestre.
Salvo `reacomodar: false`, se sueltan las cursadas fijadas en el tablero para
que el motor rearme el plan alrededor del cambio (un pin que ya no cumple
correlativas se ejecutaría igual y daría una fecha irreal).
"""

from __future__ import annotations

import copy
import json
import tempfile
from datetime import date
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any

from .modelo import ARCHIVO_PLAN_MANUAL, ErrorDeDatos, cargar
from .proyeccion import proyectar
from .reglas import ventanas_efectivas

ARCHIVO = "escenarios.json"
PLANTILLA = Path(__file__).parent / "plantilla_comparador.html"
_ENTRADAS = ("estado.json", "correlativas.json", "calendario.json", "config.json", "objetivos.json")


def _leer(ruta: Path, defecto: Any) -> Any:
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else defecto


def leer_definiciones(directorio: Path | str) -> list[dict]:
    crudo = _leer(Path(directorio) / ARCHIVO, None)
    if crudo is None:
        raise ErrorDeDatos(f"Falta {ARCHIVO} en {directorio}.")
    lista = crudo.get("escenarios", []) if isinstance(crudo, dict) else crudo
    vistos: set[str] = set()
    for esc in lista:
        if "id" not in esc or "titulo" not in esc:
            raise ErrorDeDatos(f"{ARCHIVO}: cada escenario necesita `id` y `titulo`.")
        if esc["id"] in vistos:
            raise ErrorDeDatos(f"{ARCHIVO}: el id '{esc['id']}' está repetido.")
        vistos.add(esc["id"])
    if not lista:
        raise ErrorDeDatos(f"{ARCHIVO} no define ningún escenario.")
    return lista


def aplicar_cambios(estado: dict, manual: dict, escenario: dict) -> tuple[dict, dict]:
    """Devuelve copias de estado.json y plan-manual.json con el escenario aplicado."""
    estado = copy.deepcopy(estado)
    manual = copy.deepcopy(manual or {})
    cambios = escenario.get("cambios") or {}
    materias = {m["code"]: m for m in estado.get("subjects", [])}
    estado.pop("summary", None)  # los contadores declarados dejan de valer

    manual.setdefault("cursadas", {})
    manual.setdefault("finales", {})
    manual.setdefault("promociones", [])
    if escenario.get("reacomodar", True):
        manual["cursadas"] = {}

    for codigo, campos in (cambios.get("estado") or {}).items():
        if codigo not in materias:
            raise ErrorDeDatos(f"Escenario '{escenario['id']}': la materia '{codigo}' no existe.")
        materias[codigo].update(campos)
        if "intentosFinal" in campos:
            (manual.get("intentosFinal") or {}).pop(codigo, None)  # si no, el tablero lo pisaría

    for clave in ("cursadas", "finales"):
        for codigo, destino in (cambios.get(clave) or {}).items():
            if codigo not in materias:
                raise ErrorDeDatos(f"Escenario '{escenario['id']}': la materia '{codigo}' no existe.")
            if destino is None:
                manual[clave].pop(codigo, None)
            else:
                manual[clave][codigo] = destino

    for patron in cambios.get("promociones") or []:
        if patron == "@promocionables":
            elegidas = [
                c for c, m in materias.items()
                if m.get("promocionable") and m.get("status") == "bloqueada" and not m.get("opcional")
            ]
        else:
            elegidas = [c for c in materias if fnmatchcase(c, patron)]
            if not elegidas:
                raise ErrorDeDatos(f"Escenario '{escenario['id']}': '{patron}' no coincide con ninguna materia.")
        for codigo in elegidas:
            if codigo not in manual["promociones"]:
                manual["promociones"].append(codigo)

    if cambios.get("maxMaterias"):
        manual["maxMateriasPorCuatrimestre"] = int(cambios["maxMaterias"])
    return estado, manual


def _proyectar(base: Path, estado: dict, manual: dict):
    """Corre la proyección sobre una copia temporal de los datos con estado/pins pisados."""
    with tempfile.TemporaryDirectory() as tmp:
        destino = Path(tmp)
        for nombre in _ENTRADAS:
            if nombre != "estado.json" and (base / nombre).exists():
                (destino / nombre).write_bytes((base / nombre).read_bytes())
        (destino / "estado.json").write_text(json.dumps(estado, ensure_ascii=False), encoding="utf-8")
        (destino / ARCHIVO_PLAN_MANUAL).write_text(json.dumps(manual, ensure_ascii=False), encoding="utf-8")
        datos = cargar(destino)
    return datos, proyectar(datos)


def correr_escenario(directorio: Path | str, escenario: dict) -> dict:
    """Corre la proyección de UN escenario y devuelve su resumen serializable."""
    base = Path(directorio)
    estado, manual = aplicar_cambios(
        _leer(base / "estado.json", {}), _leer(base / ARCHIVO_PLAN_MANUAL, {}), escenario
    )
    datos, proy = _proyectar(base, estado, manual)

    periodos = []
    for p in proy.periodos:
        periodos.append(
            {
                "clave": p.cuatrimestre.clave,
                "etiqueta": p.cuatrimestre.etiqueta,
                "cursa": list(p.cursa),
                "continua": list(p.continua),
                "recursa": list(p.recursa),
                "promociona": list(p.promociona),
                "sinCupo": [c for c in p.cursa if datos.materia(c).actividad],
                "cupo": p.cupo,
                "finales": [
                    {"codigo": f.codigo, "fecha": f.fecha.isoformat(), "estimada": f.ventana_estimada}
                    for f in sorted(p.finales, key=lambda f: f.fecha)
                ],
            }
        )
    return {
        "id": escenario["id"],
        "grupo": escenario.get("grupo", ""),
        "titulo": escenario["titulo"],
        "detalle": escenario.get("detalle", ""),
        "accion": escenario.get("accion", ""),
        "graduacion": proy.graduacion.isoformat() if proy.graduacion else None,
        "completa": proy.completa,
        "pendientes": list(proy.pendientes),
        "maxMaterias": proy.max_materias,
        "periodos": periodos,
        "violaciones": [f"{v['codigo']} en {v['donde']}: {v['motivo']}" for v in proy.violaciones],
    }


def fechas_limite(directorio: Path | str, mesas_a_probar: int = 9) -> dict:
    """Qué hay que aprobar/cursar sí o sí y hasta cuándo, probando contra el motor.

    · Finales adeudados (materia regularizada o en curso): se fija el final en cada
      mesa siguiente a la del plan y se mira cuándo te recibirías. El resto del
      plan queda libre para que el motor lo reacomode.
    · Cursadas en curso: qué pasa si no se regulariza (hay que recursarla).
    · Cursadas futuras: qué pasa si se corre un cuatrimestre (un año si es anual).
    """
    base = Path(directorio)
    estado0 = _leer(base / "estado.json", {})
    manual0 = _leer(base / ARCHIVO_PLAN_MANUAL, {}) or {}
    estado0.pop("summary", None)
    datos, plan = _proyectar(base, estado0, manual0)
    if not plan.graduacion:
        return {"graduacion": None, "finales": [], "regularizar": [], "cursadas": []}
    ref = plan.graduacion

    def graduacion_con(estado=None, **pisar) -> str | None:
        manual = copy.deepcopy(manual0)
        manual["cursadas"] = {}
        manual.update(pisar)
        _, proy = _proyectar(base, estado or estado0, manual)
        return proy.graduacion.isoformat() if proy.graduacion and proy.completa else None

    horizonte = date(ref.year + 2, 12, 31)
    ventanas = [
        v for v in ventanas_efectivas(datos.calendario, datos.config, horizonte)
        if not v.especial and v.hasta >= datos.calendario.hoy
    ]
    mesas = [{"clave": v.clave, "etiqueta": f"{v.id} {v.anio}", "hasta": v.hasta.isoformat()} for v in ventanas]

    estado_de = {m["code"]: m.get("status") for m in estado0.get("subjects", [])}
    finales = []
    for periodo in plan.periodos:
        for final in periodo.finales:
            if estado_de.get(final.codigo) not in ("regularizada", "cursando"):
                continue
            desde = next((i for i, v in enumerate(ventanas) if v.clave == final.ventana_clave), None)
            if desde is None:
                continue
            resultados = {}
            for v in ventanas[desde : desde + mesas_a_probar]:
                resultados[v.clave] = (
                    ref.isoformat()
                    if v.clave == final.ventana_clave
                    else graduacion_con(finales={final.codigo: v.clave})
                )
            materia = datos.materia(final.codigo)
            finales.append(
                {
                    "codigo": final.codigo,
                    "plan": final.fecha.isoformat(),
                    "mesaPlan": final.ventana_clave,
                    "intentos": materia.intentos_final,
                    "porMesa": resultados,
                }
            )
    finales.sort(key=lambda f: f["plan"])

    regularizar = []
    for codigo, st in estado_de.items():
        if st != "cursando":
            continue
        estado = copy.deepcopy(estado0)
        for m in estado["subjects"]:
            if m["code"] == codigo:
                m["status"] = "bloqueada"
        sin_final = {k: v for k, v in (manual0.get("finales") or {}).items() if k != codigo}
        regularizar.append({"codigo": codigo, "siNo": graduacion_con(estado, finales=sin_final)})

    cursadas = []
    for periodo in plan.periodos:
        for codigo in periodo.nuevas:
            materia = datos.materia(codigo)
            if not periodo.inscripcion_abierta or materia.actividad:
                continue
            destino = periodo.cuatrimestre.siguiente()
            if materia.es_anual:
                destino = destino.siguiente()
            cursadas.append(
                {
                    "codigo": codigo,
                    "plan": periodo.cuatrimestre.clave,
                    "etiqueta": periodo.cuatrimestre.etiqueta,
                    "siSeCorre": graduacion_con(cursadas={codigo: destino.clave}),
                    "aDonde": destino.etiqueta,
                }
            )
    return {
        "graduacion": ref.isoformat(),
        "mesas": mesas,
        "finales": finales,
        "regularizar": regularizar,
        "cursadas": cursadas,
        "maxIntentos": int(datos.config.intentos["maximo"]),
    }


def construir_payload(directorio: Path | str) -> dict:
    """Todos los escenarios corridos. El primero es la referencia para comparar."""
    base = Path(directorio)
    datos = cargar(base)
    resultados = [correr_escenario(base, esc) for esc in leer_definiciones(base)]
    return {
        "meta": {
            "plan": datos.plan,
            "carrera": datos.carrera,
            "hoy": datos.calendario.hoy.isoformat(),
            "base": resultados[0]["id"],
        },
        "materias": {
            m.codigo: {"nombre": m.nombre, "nivel": m.nivel, "anual": m.es_anual, "electiva": m.electiva}
            for m in datos.materias
        },
        "escenarios": resultados,
        "limites": fechas_limite(base),
    }


def a_escenarios_html(directorio: Path | str) -> str:
    """Renderiza el comparador con el payload embebido (autocontenido, tema claro)."""
    payload = construir_payload(directorio)
    crudo = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return (
        PLANTILLA.read_text(encoding="utf-8")
        .replace("__DATOS__", crudo)
        .replace("__CARRERA__", payload["meta"]["carrera"])
        .replace("__HOY__", payload["meta"]["hoy"])
    )
