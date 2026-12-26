"""Tablero interactivo arrastrable: el editor visual del plan de carrera.

Genera `carrera/exports/tablero.html`, un HTML autocontenido (sin CDN, offline)
donde se arrastran cursadas a cuatrimestres y finales a mesas. El tablero
valida en vivo correlativas, cupos, promociones e intentos, y exporta
`plan-manual.json` para que el motor respete lo fijado en la próxima corrida.

Se dibuja como UNA COLUMNA POR CUATRIMESTRE: arriba lo que se cursa, abajo las
mesas de final que caen entre ese cuatrimestre y el siguiente. Por eso cada
mesa viaja con el cuatrimestre al que pertenece (`mesas[].cuatrimestre`).

La plantilla vive en `plantilla_tablero.html` (mismo directorio); acá solo se
arma el payload de datos y se inyecta. Toda la información sale del motor:
el JS del tablero re-valida las mismas reglas para dar feedback inmediato,
pero la corrida "oficial" sigue siendo la de `tools.planificador.cli plan`.
"""

from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from .modelo import Cuatrimestre, DatosCarrera
from .proyeccion import Proyeccion, proyectar
from .reglas import (
    cuatrimestre_de_cursada,
    fin_cuatrimestre,
    horas_esfuerzo,
    inicio_cuatrimestre,
    preparacion,
    ventanas_efectivas,
)
from .salidas import Resultado

PLANTILLA = Path(__file__).parent / "plantilla_tablero.html"


def _horizonte(datos: DatosCarrera, *proyecciones: Proyeccion) -> date:
    """Hasta cuándo ofrecer cuatrimestres y mesas en el tablero.

    Un año más allá de la graduación más tardía (para poder correr cosas hacia
    adelante); si ninguna proyección termina la carrera, cuatro años desde hoy.
    El tablero igual esconde las columnas vacías del final.
    """
    graduaciones = [p.graduacion for p in proyecciones if p.graduacion]
    if graduaciones:
        return date(max(graduaciones).year + 1, 12, 31)
    return date(datos.calendario.hoy.year + 4, 12, 31)


def _ubicaciones(proyeccion: Proyeccion) -> dict[str, dict[str, str]]:
    """De una proyección, dónde quedó cada cursada (cuatrimestre) y cada final (mesa)."""
    cursadas: dict[str, str] = {}
    finales: dict[str, str] = {}
    fechas: dict[str, str] = {}  # llamado exacto: el tablero reparte los llamados igual
    for periodo in proyeccion.periodos:
        for codigo in periodo.nuevas:
            cursadas.setdefault(codigo, periodo.cuatrimestre.clave)
        for final in periodo.finales:
            if final.codigo not in finales:
                finales[final.codigo] = final.ventana_clave
                fechas[final.codigo] = final.fecha.isoformat()
    return {"cursadas": cursadas, "finales": finales, "fechas": fechas}


def construir_payload(resultado: Resultado) -> dict:
    """Arma el JSON que consume el JS del tablero."""
    datos = resultado.datos
    config = datos.config
    hoy = datos.calendario.hoy

    # El tablero abre con el plan OFICIAL (el del motor respetando los pins: lo
    # mismo que dice plan-carrera.md). La sugerencia es el plan SIN pins: el
    # estado al que se vuelve con "Soltar pins".
    sugerencia = proyectar(datos, resultado.grafo, usar_pins=False)
    tope_fecha = _horizonte(datos, sugerencia, resultado.proyeccion)

    # -- cuatrimestres del horizonte --------------------------------------
    # Arranca en el cuatrimestre de lo que figura `cursando`: en el hueco entre
    # cuatrimestres es el que ACABA de cerrar (sus finales todavía se rinden).
    actual = cuatrimestre_de_cursada(hoy, config)
    cuatrimestres = []
    cursor: Cuatrimestre = actual
    while inicio_cuatrimestre(cursor, config) <= tope_fecha:
        inicio = inicio_cuatrimestre(cursor, config)
        fin = fin_cuatrimestre(cursor, config)
        cuatrimestres.append(
            {
                "clave": cursor.clave,
                "etiqueta": cursor.etiqueta,
                "numero": cursor.numero,
                "inicio": inicio.isoformat(),
                "fin": fin.isoformat(),
                "abierta": inicio >= hoy,
                "enCurso": inicio <= hoy <= fin,
                "cerrada": fin < hoy,
                "actual": cursor == actual,
            }
        )
        cursor = cursor.siguiente()

    def columna_de(desde: date) -> str:
        """Cuatrimestre (columna) al que pertenece una mesa que abre en `desde`:
        el último que ya arrancó para esa fecha. Así feb/mar cuelga del 2C anterior."""
        clave = cuatrimestres[0]["clave"]
        for cuatri in cuatrimestres:
            if cuatri["inicio"] <= desde.isoformat():
                clave = cuatri["clave"]
        return clave

    # -- mesas (declaradas + estimadas) -----------------------------------
    # Solo llamados que todavía se pueden rendir: una mesa abierta cuyos llamados
    # ya pasaron no se ofrece (el motor tampoco le asigna nada).
    mesas = []
    for v in ventanas_efectivas(datos.calendario, config, tope_fecha):
        fechas = [f for f in v.fechas_de_llamados() if f >= hoy]
        if not fechas:
            continue
        mesas.append(
            {
                "clave": v.clave,
                "id": v.id,
                "desde": v.desde.isoformat(),
                "hasta": v.hasta.isoformat(),
                "llamados": len(fechas),
                "especial": v.especial,
                "estimada": v.estimada,
                "candidatas": list(v.candidatas),
                "fechas": [f.isoformat() for f in fechas],
                "cuatrimestre": columna_de(v.desde),
            }
        )

    # -- materias ---------------------------------------------------------
    cierre_actual = fin_cuatrimestre(actual, config).isoformat()
    materias = []
    for m in datos.materias:
        horas, _ = horas_esfuerzo(m, config)
        prep = preparacion(m, hoy + timedelta(days=90), config)  # solo por los días
        materias.append(
            {
                "codigo": m.codigo,
                "nombre": m.nombre,
                "nivel": m.nivel,
                "estado": m.estado,
                "nota": m.nota,
                "anio": m.anio,
                "anual": m.es_anual,
                "electiva": m.electiva,
                "slug": m.slug,
                "intentos": m.intentos_final,
                "promocionable": m.promocionable,
                "opcional": m.opcional,
                "actividad": m.actividad,
                "rindeUltima": m.rinde_ultima,
                "diasSemana": m.dias_semana,
                "asumirPromocion": m.asumir_promocion or (m.codigo in datos.plan_manual.promociones),
                "horas": horas,
                "prepDias": prep.dias_calendario,
                "cierreActual": cierre_actual if m.estado == "cursando" else None,
            }
        )

    return {
        "meta": {
            "plan": datos.plan,
            "carrera": datos.carrera,
            "hoy": hoy.isoformat(),
        },
        "config": {
            "maxMaterias": datos.plan_manual.max_materias or config.max_materias_por_cuatrimestre,
            "anualArranca": int(config.cursada["anual_empieza_en_cuatrimestre"]),
            "diasPorSemana": datos.plan_manual.dias_por_semana or int(config.cursada.get("dias_por_semana", 5)),
            "intentosMaximo": int(config.intentos["maximo"]),
            "intentosAvisoDesde": int(config.intentos["aviso_desde"]),
            "diasMinEntreFinales": int(config.finales["dias_minimos_entre_finales"]),
            "parcialAntes": int(config.finales["bloqueo_parcial_dias_antes"]),
            "parcialDespues": int(config.finales["bloqueo_parcial_dias_despues"]),
            # false = el tablero abre sin los finales de materias todavía sin cursar.
            "mostrarFinalesSinCursar": config.mostrar_finales_sin_cursar,
        },
        "materias": materias,
        "correlativas": [
            {
                "codigo": corr.codigo,
                "reg": list(corr.requiere_regularizadas),
                "apr": list(corr.requiere_aprobadas),
            }
            for corr in datos.correlativas.values()
        ],
        "cuatrimestres": cuatrimestres,
        "mesas": mesas,
        "parciales": [
            {"codigo": p.codigo, "nombre": p.nombre, "numero": p.numero, "fecha": p.fecha.isoformat()}
            for p in datos.calendario.parciales
        ],
        "plan": _ubicaciones(resultado.proyeccion),
        "sugerencia": _ubicaciones(sugerencia),
        "pins": None if datos.plan_manual.vacio else datos.plan_manual.a_dict(),
        # Electivas reales para elegir en cada lugar, y cómo es cada lugar sin elegir.
        "electivas": [{**e, "reg": list(e["reg"]), "apr": list(e["apr"])} for e in datos.catalogo_electivas],
        "lugaresElectiva": {
            k: {**v, "reg": list(v["reg"]), "apr": list(v["apr"])} for k, v in datos.lugares_electiva.items()
        },
    }


def a_tablero_html(resultado: Resultado) -> str:
    """Renderiza el tablero con el payload embebido (autocontenido)."""
    datos = resultado.datos
    payload = json.dumps(construir_payload(resultado), ensure_ascii=False)
    # Que ningún contenido pueda cerrar el <script> que lo embebe.
    payload = payload.replace("</", "<\\/")
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    return (
        plantilla.replace("__DATOS__", payload)
        .replace("__PLAN__", datos.plan)
        .replace("__CARRERA__", datos.carrera)
        .replace("__HOY__", datos.calendario.hoy.isoformat())
    )
