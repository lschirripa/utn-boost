"""Tests del hueco entre cuatrimestres (diciembre-febrero, julio).

Parados en diciembre el 2C ya cerró pero sus mesas de finales recién empiezan:
el motor tiene que seguir viendo esas mesas, dar por cerrada la cursada que
venía y no asignar llamados que ya pasaron.
"""

from __future__ import annotations

import unittest
from datetime import date

from .. import correr
from ..finales import asignar_ventana, planificar
from ..grafo import Grafo
from ..modelo import Cuatrimestre
from ..proyeccion import proyectar
from ..reglas import cuatrimestre_de_cursada, fechas_de_examen
from ..tablero import construir_payload
from .base import CasoConDatos

HUECO = date(2026, 12, 2)  # 2C cerrado el 30/11, mesa de diciembre en curso


class TestCuatrimestreDeCursada(CasoConDatos):
    def test_dentro_del_dictado(self):
        self.assertEqual(
            cuatrimestre_de_cursada(date(2026, 8, 11), self.datos.config), Cuatrimestre(2026, 2)
        )

    def test_hueco_de_diciembre_mira_hacia_atras(self):
        """En diciembre lo que figura cursando es del 2C que acaba de cerrar."""
        self.assertEqual(cuatrimestre_de_cursada(HUECO, self.datos.config), Cuatrimestre(2026, 2))

    def test_hueco_de_enero_sigue_siendo_el_2c_anterior(self):
        self.assertEqual(
            cuatrimestre_de_cursada(date(2027, 1, 20), self.datos.config), Cuatrimestre(2026, 2)
        )

    def test_hueco_de_julio_mira_al_1c(self):
        self.assertEqual(
            cuatrimestre_de_cursada(date(2026, 7, 20), self.datos.config), Cuatrimestre(2026, 1)
        )


class TestLlamadosVencidos(CasoConDatos):
    def test_no_se_asigna_un_llamado_que_ya_paso(self):
        """La mesa de dic (01→22) sigue abierta, pero el llamado del 01 pasó."""
        datos = self.datos.con_hoy(HUECO)
        ventana = datos.calendario.ventana("dic")
        self.assertEqual(ventana.fechas_de_llamados()[0], date(2026, 12, 1))
        disponibles = fechas_de_examen(ventana, datos.config, desde=HUECO)
        self.assertEqual(disponibles, [date(2026, 12, 11), date(2026, 12, 22)])

        finales = asignar_ventana(datos, Grafo(datos), datos.estado_inicial(), ventana)
        for final in finales:
            self.assertGreaterEqual(final.fecha, HUECO)

    def test_mesa_enteramente_vencida_no_asigna_nada(self):
        datos = self.datos.con_hoy(date(2026, 12, 23))
        ventana = datos.calendario.ventana("dic")
        self.assertEqual(
            asignar_ventana(datos, Grafo(datos), datos.estado_inicial(), ventana), []
        )


class TestPlanEnElHueco(CasoConDatos):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.en_hueco = cls.datos.con_hoy(HUECO)

    def test_cursando_puede_rendir_en_la_mesa_del_hueco(self):
        """AN/GG cursaban el 2C: en diciembre su cursada ya cerró y pueden rendir."""
        plan = planificar(self.en_hueco)
        codigos = {f.codigo for f in plan.finales}
        self.assertTrue(codigos, "la mesa de diciembre tiene que asignar finales")
        for final in plan.finales:
            self.assertGreaterEqual(final.fecha, HUECO)

    def test_la_proyeccion_no_pierde_las_mesas_del_hueco(self):
        """Antes el primer período era 1C 2027 y las mesas de dic/feb se perdían."""
        proy = proyectar(self.en_hueco)
        primero = proy.periodos[0]
        self.assertEqual(primero.cuatrimestre.clave, "2C-2026")
        self.assertFalse(primero.inscripcion_abierta)  # el 2C ya arrancó (y cerró)
        self.assertTrue(primero.finales, "diciembre tiene que seguir teniendo finales")
        for final in primero.finales:
            self.assertGreaterEqual(final.fecha, HUECO)

    def test_la_carrera_se_completa_igual(self):
        proy = proyectar(self.en_hueco)
        self.assertTrue(proy.completa, f"quedaron pendientes: {proy.pendientes}")
        self.assertIsNotNone(proy.graduacion)

    def test_la_cursada_que_venia_cierra_en_el_2c(self):
        proy = proyectar(self.en_hueco)
        primero = proy.periodos[0]
        cerradas = set(primero.regulariza) | set(primero.promociona)
        self.assertTrue({"AN", "GG"}.issubset(cerradas | set(primero.cursa)))
        # y nadie se inscribe a materias nuevas en un cuatrimestre ya cerrado
        self.assertEqual(primero.nuevas, ())


class TestTableroEnElHueco(CasoConDatos):
    """El tablero también arrancaba en el cuatrimestre que viene: sin columna para
    lo que se está cerrando y con la cursada actual 'terminando' en julio."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.payload = construir_payload(correr(cls.datos.con_hoy(HUECO)))

    def test_la_primera_columna_es_el_cuatrimestre_que_cerro(self):
        primera = self.payload["cuatrimestres"][0]
        self.assertEqual(primera["clave"], "2C-2026")
        self.assertTrue(primera["actual"])
        self.assertTrue(primera["cerrada"])
        self.assertFalse(primera["abierta"])
        self.assertFalse(primera["enCurso"])
        self.assertTrue(self.payload["cuatrimestres"][1]["abierta"])

    def test_lo_que_figura_cursando_cierra_con_ese_cuatrimestre(self):
        cursando = [m for m in self.payload["materias"] if m["estado"] == "cursando"]
        self.assertTrue(cursando)
        for materia in cursando:
            self.assertEqual(materia["cierreActual"], "2026-11-30")

    def test_no_se_ofrecen_llamados_vencidos(self):
        for mesa in self.payload["mesas"]:
            self.assertTrue(mesa["fechas"])
            self.assertEqual(mesa["llamados"], len(mesa["fechas"]))
            for fecha in mesa["fechas"]:
                self.assertGreaterEqual(fecha, HUECO.isoformat())
        dic = next(m for m in self.payload["mesas"] if m["clave"] == "dic-2026")
        self.assertEqual(dic["fechas"], ["2026-12-11", "2026-12-22"])
        self.assertEqual(dic["cuatrimestre"], "2C-2026")


if __name__ == "__main__":
    unittest.main()


class TestMesaEnCurso(CasoConDatos):
    """Una mesa que arrancó ayer y sigue abierta no se pierde."""

    def test_la_mesa_en_curso_entra_en_la_proyeccion(self):
        # dic va del 01 al 22; hoy es el 02: arrancó, pero le quedan llamados.
        proy = proyectar(self.datos.con_hoy(HUECO))
        de_diciembre = [
            f for f in proy.finales if f.fecha.year == 2026 and f.fecha.month == 12
        ]
        self.assertTrue(de_diciembre, "la mesa de diciembre sigue abierta: tiene que usarse")
        for final in de_diciembre:
            self.assertGreaterEqual(final.fecha, HUECO)

    def test_cada_mesa_se_procesa_una_sola_vez(self):
        proy = proyectar(self.datos.con_hoy(HUECO))
        vistas = [(f.ventana_clave, f.fecha) for f in proy.finales]
        self.assertEqual(len(vistas), len(set(vistas)), "hay llamados repetidos")
        por_materia = [f.codigo for f in proy.finales]
        self.assertEqual(len(por_materia), len(set(por_materia)), "una materia rinde dos veces")
