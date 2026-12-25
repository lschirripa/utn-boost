"""Materias opcionales, actividades sin cupo, final que se rinde último y equivalencias."""

from __future__ import annotations

import json
from dataclasses import replace

from ..grafo import validar
from ..modelo import PlanManual, parsear_materias
from ..proyeccion import proyectar
from ..tablero import construir_payload
from .. import correr
from .base import FIXTURES, CasoConDatos


def con_marcas(datos, marcas: dict[str, dict], **manual):
    """Copia de la fixture con claves extra por materia (opcional, actividad, …)."""
    crudo = json.loads((FIXTURES / "estado.json").read_text(encoding="utf-8"))
    for item in crudo["subjects"]:
        item.update(marcas.get(item["code"], {}))
    return replace(
        datos,
        materias=parsear_materias(crudo, datos.config),
        plan_manual=PlanManual(**manual),
    )


class TestOpcional(CasoConDatos):
    def test_no_se_cursa_sola_ni_corre_la_graduacion(self):
        datos = con_marcas(self.datos, {"SI": {"opcional": True}})
        proy = proyectar(datos)
        self.assertTrue(proy.completa)
        self.assertNotIn("SI", {c for p in proy.periodos for c in p.cursa})
        self.assertNotIn("SI", {f.codigo for f in proy.finales})
        self.assertNotIn("SI", proy.pendientes)

    def test_fijada_se_cursa_igual(self):
        base = proyectar(con_marcas(self.datos, {"SI": {"opcional": True}}))
        primero_abierto = next(p for p in base.periodos if p.inscripcion_abierta).cuatrimestre.clave
        datos = con_marcas(self.datos, {"SI": {"opcional": True}}, cursadas={"SI": primero_abierto})
        proy = proyectar(datos)
        self.assertIn("SI", {c for p in proy.periodos for c in p.cursa})


class TestActividad(CasoConDatos):
    def test_no_ocupa_cupo_ni_rinde_final(self):
        datos = con_marcas(self.datos, {"PPS": {"actividad": True}})
        proy = proyectar(datos, max_materias=3)
        self.assertTrue(proy.completa)
        self.assertNotIn("PPS", {f.codigo for f in proy.finales})
        con_pps = [p for p in proy.periodos if "PPS" in p.nuevas]
        self.assertEqual(len(con_pps), 1)
        comunes = [c for c in con_pps[0].cursa if c != "PPS"]
        self.assertLessEqual(len(comunes), 3)
        self.assertFalse([v for v in proy.violaciones if v["tipo"] == "cupo-excedido"])

    def test_no_empeora_la_graduacion(self):
        sin = proyectar(self.datos, max_materias=3)
        con = proyectar(con_marcas(self.datos, {"PPS": {"actividad": True}}), max_materias=3)
        self.assertLessEqual(con.graduacion, sin.graduacion)


class TestRindeUltima(CasoConDatos):
    def test_final_despues_de_todo_lo_demas(self):
        datos = con_marcas(
            self.datos, {"PFinal": {"rindeUltima": True}, "PPS": {"actividad": True}, "SI": {"opcional": True}}
        )
        for tope in (3, 4, 5):
            proy = proyectar(datos, max_materias=tope)
            self.assertTrue(proy.completa)
            fechas = {f.codigo: f.fecha for f in proy.finales}
            otras = [f for c, f in fechas.items() if c != "PFinal"]
            self.assertGreater(fechas["PFinal"], max(otras))
            self.assertEqual(proy.graduacion, fechas["PFinal"])


class TestEquivalencia(CasoConDatos):
    def test_no_avisa_por_correlativas(self):
        marcada = {
            p.codigo for p in validar(self.datos).avisos if "figura como" in p.mensaje
        }
        if not marcada:
            self.skipTest("la fixture no tiene materias aprobadas sin correlativas")
        codigo = sorted(marcada)[0]
        datos = con_marcas(self.datos, {codigo: {"porEquivalencia": True}})
        siguen = {p.codigo for p in validar(datos).avisos if "figura como" in p.mensaje}
        self.assertNotIn(codigo, siguen)


class TestPayloadDelTablero(CasoConDatos):
    def test_lleva_las_marcas(self):
        datos = con_marcas(
            self.datos, {"SI": {"opcional": True}, "PPS": {"actividad": True}, "PFinal": {"rindeUltima": True}}
        )
        materias = {m["codigo"]: m for m in construir_payload(correr(datos))["materias"]}
        self.assertTrue(materias["SI"]["opcional"])
        self.assertTrue(materias["PPS"]["actividad"])
        self.assertTrue(materias["PFinal"]["rindeUltima"])
        self.assertFalse(materias["AN"]["opcional"])
