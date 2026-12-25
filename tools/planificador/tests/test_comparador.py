"""Comparador de escenarios: cambios sobre los datos y payload de la página."""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ..comparador import a_escenarios_html, aplicar_cambios, construir_payload, leer_definiciones
from ..modelo import ErrorDeDatos
from .base import FIXTURES


def _estado() -> dict:
    return json.loads((FIXTURES / "estado.json").read_text(encoding="utf-8"))


class TestAplicarCambios(unittest.TestCase):
    def setUp(self):
        self.estado = _estado()
        self.codigo = self.estado["subjects"][0]["code"]
        self.manual = {"cursadas": {self.codigo: "1C-2030"}, "finales": {self.codigo: "dic-2030"}}

    def test_no_muta_los_originales_y_suelta_cursadas(self):
        esc = {"id": "x", "titulo": "x", "cambios": {"estado": {self.codigo: {"intentosFinal": 3}}}}
        estado, manual = aplicar_cambios(self.estado, self.manual, esc)
        self.assertEqual(manual["cursadas"], {})
        self.assertEqual(self.manual["cursadas"], {self.codigo: "1C-2030"})
        self.assertEqual(next(m for m in estado["subjects"] if m["code"] == self.codigo)["intentosFinal"], 3)
        self.assertNotEqual(self.estado["subjects"][0].get("intentosFinal"), 3)

    def test_reacomodar_false_conserva_pins_y_null_suelta_uno(self):
        esc = {"id": "x", "titulo": "x", "reacomodar": False, "cambios": {"finales": {self.codigo: None}}}
        _, manual = aplicar_cambios(self.estado, self.manual, esc)
        self.assertEqual(manual["cursadas"], {self.codigo: "1C-2030"})
        self.assertEqual(manual["finales"], {})

    def test_promociones_con_comodin_y_tope(self):
        esc = {"id": "x", "titulo": "x", "cambios": {"promociones": [self.codigo[:1] + "*"], "maxMaterias": 3}}
        _, manual = aplicar_cambios(self.estado, self.manual, esc)
        self.assertIn(self.codigo, manual["promociones"])
        self.assertEqual(manual["maxMateriasPorCuatrimestre"], 3)

    def test_materia_inexistente_es_error(self):
        esc = {"id": "x", "titulo": "x", "cambios": {"estado": {"NO_EXISTE": {"status": "bloqueada"}}}}
        with self.assertRaises(ErrorDeDatos):
            aplicar_cambios(self.estado, self.manual, esc)


class TestPayload(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        for archivo in FIXTURES.glob("*.json"):
            shutil.copy(archivo, self.tmp)

    def _definir(self, escenarios):
        (self.tmp / "escenarios.json").write_text(json.dumps({"escenarios": escenarios}), encoding="utf-8")

    def test_falta_el_archivo(self):
        with self.assertRaises(ErrorDeDatos):
            leer_definiciones(self.tmp)

    def test_ids_repetidos(self):
        self._definir([{"id": "a", "titulo": "A"}, {"id": "a", "titulo": "B"}])
        with self.assertRaises(ErrorDeDatos):
            leer_definiciones(self.tmp)

    def test_menos_carga_no_adelanta_la_graduacion(self):
        self._definir(
            [
                {"id": "base", "titulo": "Base", "reacomodar": False, "cambios": {}},
                {"id": "lento", "titulo": "Lento", "cambios": {"maxMaterias": 1}},
            ]
        )
        payload = construir_payload(self.tmp)
        base, lento = payload["escenarios"]
        self.assertEqual(payload["meta"]["base"], "base")
        self.assertEqual(lento["maxMaterias"], 1)
        self.assertTrue(base["periodos"])
        if base["graduacion"] and lento["graduacion"]:
            self.assertGreaterEqual(lento["graduacion"], base["graduacion"])

    def test_html_embebe_los_datos(self):
        self._definir([{"id": "base", "titulo": "Plan <base>", "cambios": {}}])
        html = a_escenarios_html(self.tmp)
        self.assertNotIn("__DATOS__", html)
        self.assertIn('"id": "base"', html)


if __name__ == "__main__":
    unittest.main()
