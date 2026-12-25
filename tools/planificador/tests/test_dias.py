"""Días de cursada por semana y tope propio por cuatrimestre."""

from __future__ import annotations

import json
import unittest
from dataclasses import replace

from .. import correr
from ..modelo import PlanManual, cargar, parsear_materias, parsear_plan_manual
from ..proyeccion import proyectar
from ..tablero import construir_payload
from .base import FIXTURES


def _datos(dias_de_todas: int | None = None, **manual):
    datos = cargar(FIXTURES)
    if dias_de_todas:
        crudo = json.loads((FIXTURES / "estado.json").read_text(encoding="utf-8"))
        for item in crudo["subjects"]:
            item["diasSemana"] = dias_de_todas
        datos = replace(datos, materias=parsear_materias(crudo, datos.config))
    return replace(datos, plan_manual=PlanManual(**manual))


def _dias(datos, periodo) -> int:
    return sum(datos.materia(c).dias_semana for c in periodo.cursa if not datos.materia(c).actividad)


class TestDiasPorSemana(unittest.TestCase):
    def test_por_defecto_una_materia_es_un_dia(self):
        self.assertTrue(all(m.dias_semana == 1 for m in cargar(FIXTURES).materias))

    def test_el_motor_no_arma_una_semana_imposible(self):
        datos = _datos(dias_de_todas=2, dias_por_semana=4)
        for periodo in proyectar(datos).periodos:
            if periodo.inscripcion_abierta:
                self.assertLessEqual(_dias(datos, periodo), 4)

    def test_plan_manual_y_payload(self):
        manual = parsear_plan_manual({"diasPorSemana": 6, "topesPorCuatrimestre": {"1C-2028": 6, "2C-2028": 0}})
        self.assertEqual(manual.dias_por_semana, 6)
        self.assertEqual(manual.topes, {"1C-2028": 6})
        self.assertEqual(manual.a_dict()["diasPorSemana"], 6)
        datos = _datos(dias_por_semana=6)
        payload = construir_payload(correr(datos))
        self.assertEqual(payload["config"]["diasPorSemana"], 6)
        self.assertIn("diasSemana", payload["materias"][0])


class TestTopePorCuatrimestre(unittest.TestCase):
    def test_el_tope_propio_solo_vale_en_su_cuatrimestre(self):
        datos = _datos(max_materias=2)
        base = proyectar(datos)
        futuro = next(p for p in base.periodos if p.inscripcion_abierta and len(p.nuevas) == 2)
        clave = futuro.cuatrimestre.clave
        con = proyectar(_datos(max_materias=2, topes={clave: 1}))
        for antes, ahora in zip(base.periodos, con.periodos):
            if ahora.cuatrimestre.clave == clave:
                self.assertEqual(ahora.cupo, 1)
                break
            self.assertEqual(antes.cursa, ahora.cursa)


if __name__ == "__main__":
    unittest.main()
