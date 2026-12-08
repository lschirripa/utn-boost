"""Tests del circuito manual: pins del tablero, promociones, recursadas y tablero.html."""

from __future__ import annotations

import json
import unittest
from dataclasses import replace
from datetime import date

from .. import correr
from ..finales import planificar
from ..modelo import PlanManual, parsear_materias, parsear_plan_manual
from ..proyeccion import proyectar
from ..salidas import a_json, a_markdown, finales_ocultos
from ..tablero import a_tablero_html, construir_payload
from ..visual import a_html
from .base import FIXTURES, CasoConDatos


def con_plan_manual(datos, **kwargs):
    return replace(datos, plan_manual=PlanManual(**kwargs))


def con_intentos(datos, codigo: str, intentos: int):
    crudo = json.loads((FIXTURES / "estado.json").read_text(encoding="utf-8"))
    for item in crudo["subjects"]:
        if item["code"] == codigo:
            item["intentosFinal"] = intentos
    return replace(datos, materias=parsear_materias(crudo, datos.config))


class TestParseoPlanManual(unittest.TestCase):
    def test_parseo_completo(self):
        manual = parsear_plan_manual(
            {
                "generado": "2026-08-11",
                "cursadas": {"CD": "1C-2027"},
                "finales": {"AM2": "sep-2026"},
                "promociones": ["GG"],
                "intentosFinal": {"SySL": 2},
                "maxMateriasPorCuatrimestre": 4,
            }
        )
        self.assertEqual(manual.cursadas["CD"], "1C-2027")
        self.assertEqual(manual.max_materias, 4)
        self.assertFalse(manual.vacio)

    def test_vacio(self):
        self.assertTrue(parsear_plan_manual(None).vacio)
        self.assertTrue(parsear_plan_manual({}).vacio)


class TestNombreDelArchivo(unittest.TestCase):
    """El export guardado con guion bajo se lee igual, pero avisando."""

    def _copiar_datos(self, nombre: str) -> "Path":
        import shutil
        import tempfile
        from pathlib import Path

        destino = Path(tempfile.mkdtemp())
        for archivo in FIXTURES.glob("*.json"):
            shutil.copy(archivo, destino / archivo.name)
        (destino / nombre).write_text(
            json.dumps({"finales": {"AM2": "dic-2026"}}), encoding="utf-8"
        )
        self.addCleanup(shutil.rmtree, destino)
        return destino

    def test_alias_con_guion_bajo_se_lee(self):
        from ..modelo import cargar

        datos = cargar(self._copiar_datos("plan_manual.json"))
        self.assertEqual(datos.plan_manual.finales, {"AM2": "dic-2026"})
        self.assertEqual(datos.plan_manual.archivo, "plan_manual.json")

    def test_alias_genera_aviso(self):
        from ..grafo import validar
        from ..modelo import cargar

        validacion = validar(cargar(self._copiar_datos("plan_manual.json")))
        aviso = next(p for p in validacion.avisos if p.codigo == "plan-manual")
        self.assertIn("plan-manual.json", aviso.mensaje)

    def test_nombre_canonico_no_avisa(self):
        from ..grafo import validar
        from ..modelo import cargar

        datos = cargar(self._copiar_datos("plan-manual.json"))
        self.assertEqual(datos.plan_manual.archivo, "plan-manual.json")
        validacion = validar(datos)
        self.assertEqual([p for p in validacion.avisos if p.codigo == "plan-manual"], [])


class TestPinsDeFinales(CasoConDatos):
    def test_final_fijado_cambia_de_mesa(self):
        """AM2 fijado a dic-2026: deja sep libre y aparece en diciembre como 'fijado'."""
        datos = con_plan_manual(self.datos, finales={"AM2": "dic-2026"})
        plan = planificar(datos)
        am2 = next(f for f in plan.finales if f.codigo == "AM2")
        self.assertEqual(am2.ventana_clave, "dic-2026")
        self.assertEqual(am2.origen, "fijado")
        self.assertEqual(plan.violaciones, [])
        # Y no quedó también en septiembre.
        self.assertEqual([f for f in plan.finales if f.codigo == "AM2"], [am2])

    def test_pin_imposible_se_reporta(self):
        """BD fijada a sep-2026 con AN cursando… BD está regularizada, puede. Usamos GG
        (cursando hasta fin de 2C): en sep todavía no cerró la cursada → violación."""
        datos = con_plan_manual(self.datos, finales={"GG": "sep-2026"})
        plan = planificar(datos)
        violacion = next(v for v in plan.violaciones if v["codigo"] == "GG")
        self.assertEqual(violacion["tipo"], "final-fijado-imposible")
        self.assertIn("cursada cierra", violacion["motivo"])
        self.assertNotIn("GG", [f.codigo for f in plan.finales if f.ventana_clave == "sep-2026"])

    def test_pin_a_mesa_inexistente(self):
        datos = con_plan_manual(self.datos, finales={"AM2": "enero-2027"})
        proy = proyectar(datos)
        violacion = next(v for v in proy.violaciones if v["donde"] == "enero-2027")
        self.assertEqual(violacion["tipo"], "mesa-desconocida")


class TestPinsDeCursadas(CasoConDatos):
    def test_cursada_fijada_se_respeta(self):
        """CD fijada a 1C-2027 (podría cursarse ya en 2C-2026 si hubiera cupo): espera."""
        datos = con_plan_manual(self.datos, cursadas={"CD": "1C-2027"})
        proy = proyectar(datos)
        periodo = next(p for p in proy.periodos if "CD" in p.nuevas)
        self.assertEqual(periodo.cuatrimestre.clave, "1C-2027")
        self.assertIn("CD", periodo.fijadas)
        self.assertEqual([v for v in proy.violaciones if v["codigo"] == "CD"], [])

    def test_cursada_fijada_sin_correlativas_se_reporta(self):
        """RD en 1C-2027 es ilegal (CD no estaría aprobada): se ejecuta pero se avisa."""
        datos = con_plan_manual(self.datos, cursadas={"RD": "1C-2027"})
        proy = proyectar(datos)
        violacion = next(v for v in proy.violaciones if v["codigo"] == "RD")
        self.assertEqual(violacion["tipo"], "cursada-fijada-sin-correlativas")
        periodo = next(p for p in proy.periodos if "RD" in p.nuevas)
        self.assertEqual(periodo.cuatrimestre.clave, "1C-2027")

    def test_max_materias_del_tablero(self):
        datos = con_plan_manual(self.datos, max_materias=3)
        proy = proyectar(datos)
        self.assertEqual(proy.max_materias, 3)
        for periodo in proy.periodos:
            self.assertLessEqual(len(periodo.cursa), 3)


class TestPromocion(CasoConDatos):
    def test_promocion_evita_el_final(self):
        """GG marcada promoción: aprueba al cerrar la cursada, sin final en ninguna mesa."""
        datos = con_plan_manual(self.datos, promociones=("GG",))
        proy = proyectar(datos)
        self.assertNotIn("GG", [f.codigo for f in proy.finales])
        periodo = next(p for p in proy.periodos if "GG" in p.promociona)
        self.assertEqual(periodo.cuatrimestre.clave, "2C-2026")
        self.assertTrue(proy.completa)

    def test_promocion_en_estado_json(self):
        """asumirPromocion en estado.json equivale a la marca del tablero."""
        crudo = json.loads((FIXTURES / "estado.json").read_text(encoding="utf-8"))
        for item in crudo["subjects"]:
            if item["code"] == "AN":
                item["asumirPromocion"] = True
        datos = replace(self.datos, materias=parsear_materias(crudo, self.datos.config))
        self.assertTrue(datos.promocion_asumida("AN"))
        plan = planificar(datos)
        self.assertNotIn("AN", [f.codigo for f in plan.finales])

    def test_regularizada_no_promociona(self):
        """La promoción se gana cursando: una ya regularizada (F2) no puede promocionar."""
        datos = con_plan_manual(self.datos, promociones=("F2",))
        self.assertFalse(datos.promocion_asumida("F2"))
        plan = planificar(datos)
        self.assertIn("F2", [f.codigo for f in plan.finales])


class TestRecursada(CasoConDatos):
    def test_agotada_no_rinde_y_se_recursa(self):
        """SySL con 4 intentos: no puede rendir; la proyección la recursa y después aprueba."""
        datos = con_intentos(self.datos, "SySL", 4)
        proy = proyectar(datos)
        recursada = next(p for p in proy.periodos if "SySL" in p.recursa)
        finales_sysl = [f for f in proy.finales if f.codigo == "SySL"]
        self.assertEqual(len(finales_sysl), 1)
        self.assertGreater(finales_sysl[0].fecha, recursada.fin)
        self.assertTrue(proy.completa)

    def test_agotada_queda_fuera_del_plan_de_finales(self):
        datos = con_intentos(self.datos, "SySL", 4)
        plan = planificar(datos)
        self.assertNotIn("SySL", [f.codigo for f in plan.finales])
        motivo = next(d for d in plan.descartadas if d["codigo"] == "SySL")
        self.assertIn("RECURSAR", motivo["motivo"])


class TestTablero(CasoConDatos):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.resultado = correr(cls.datos)
        cls.payload = construir_payload(cls.resultado)

    def test_payload_completo(self):
        claves = {"meta", "config", "materias", "correlativas", "cuatrimestres", "mesas", "parciales", "plan", "sugerencia", "pins"}
        self.assertTrue(claves.issubset(self.payload))
        self.assertEqual(len(self.payload["materias"]), 41)

    def test_sugerencia_consistente_con_proyeccion(self):
        """La sugerencia embebida ubica AM2 en sep-2026 y a CD en algún cuatrimestre."""
        self.assertEqual(self.payload["sugerencia"]["finales"]["AM2"], "sep-2026")
        self.assertIn("CD", self.payload["sugerencia"]["cursadas"])

    def test_mesas_tienen_fechas_de_llamados(self):
        dic = next(m for m in self.payload["mesas"] if m["clave"] == "dic-2026")
        self.assertEqual(len(dic["fechas"]), 3)
        oct_ = next(m for m in self.payload["mesas"] if m["clave"] == "oct-2026")
        self.assertTrue(oct_["especial"])

    def test_html_autocontenido(self):
        html = a_tablero_html(self.resultado)
        self.assertNotIn("__DATOS__", html)
        self.assertNotIn("__PLAN__", html)
        self.assertIn("AM2", html)
        self.assertIn("plan-manual.json", html)
        self.assertNotIn("http://", html)
        self.assertNotIn("https://cdn", html)

    def test_payload_es_json_serializable(self):
        texto = json.dumps(self.payload, ensure_ascii=False)
        self.assertIn("sep-2026", texto)

    def test_cada_mesa_cuelga_de_una_columna(self):
        """El tablero dibuja una columna por cuatrimestre: cada mesa va en la del
        último cuatrimestre que ya arrancó (feb/mar cuelga del 2C anterior)."""
        columnas = {c["clave"] for c in self.payload["cuatrimestres"]}
        por_clave = {m["clave"]: m for m in self.payload["mesas"]}
        for mesa in por_clave.values():
            self.assertIn(mesa["cuatrimestre"], columnas)
        for clave in ("sep-2026", "oct-2026", "dic-2026", "feb-mar-2027"):
            self.assertEqual(por_clave[clave]["cuatrimestre"], "2C-2026")
        for clave in ("abril-2027", "mayo-2027", "jul-1-2027", "jul-2-2027"):
            self.assertEqual(por_clave[clave]["cuatrimestre"], "1C-2027")
        self.assertEqual(por_clave["sep-2027"]["cuatrimestre"], "2C-2027")

    def test_la_columna_actual_es_la_primera(self):
        primera, *resto = self.payload["cuatrimestres"]
        self.assertEqual(primera["clave"], "2C-2026")
        self.assertTrue(primera["actual"])
        self.assertTrue(primera["enCurso"])
        self.assertFalse(primera["cerrada"])
        self.assertFalse(any(c["actual"] for c in resto))

    def test_horizonte_un_anio_despues_de_la_graduacion(self):
        """Antes ofrecía 4 años fijos: columnas y mesas vacías hasta 2030."""
        graduacion = self.resultado.proyeccion.graduacion
        self.assertIsNotNone(graduacion)
        self.assertEqual(self.payload["cuatrimestres"][-1]["clave"], f"2C-{graduacion.year + 1}")
        self.assertTrue(all(m["desde"][:4] <= str(graduacion.year + 1) for m in self.payload["mesas"]))

    def test_abre_con_el_plan_oficial_no_con_la_sugerencia(self):
        """Con pins, el tablero arranca con lo mismo que dice plan-carrera.md."""
        datos = con_plan_manual(self.datos, finales={"SySL": "feb-mar-2027"}, cursadas={"Sim": "2C-2027"})
        resultado = correr(datos)
        payload = construir_payload(resultado)
        self.assertEqual(payload["plan"]["finales"]["SySL"], "feb-mar-2027")
        self.assertEqual(payload["plan"]["cursadas"]["Sim"], "2C-2027")
        oficiales = {}
        for final in resultado.proyeccion.finales:
            oficiales.setdefault(final.codigo, final.fecha.isoformat())
        self.assertEqual(payload["plan"]["fechas"], oficiales)
        self.assertEqual(set(payload["sugerencia"]), {"cursadas", "finales", "fechas"})

    def test_plantilla_en_columnas(self):
        html = a_tablero_html(self.resultado)
        self.assertIn('id="tablero"', html)
        self.assertIn("m.cuatrimestre === q.clave", html)


class TestVistaSoloFinalesAdeudados(CasoConDatos):
    """vista.finales_de_materias_sin_cursar=false: las vistas dejan de dibujar los
    finales de materias todavía sin cursar. Es presentación: el cálculo no cambia."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.completo = correr(cls.datos)
        config = cls.datos.config.con(vista={"finales_de_materias_sin_cursar": False})
        cls.filtrado = correr(cls.datos.con_config(config))

    def test_por_defecto_se_muestran_todos(self):
        self.assertTrue(self.datos.config.mostrar_finales_sin_cursar)
        self.assertEqual(finales_ocultos(self.datos, self.completo.proyeccion), 0)

    def test_el_calculo_no_cambia(self):
        self.assertEqual(self.filtrado.proyeccion.graduacion, self.completo.proyeccion.graduacion)
        self.assertEqual(
            json.dumps(self.filtrado.proyeccion.a_dict(), sort_keys=True),
            json.dumps(self.completo.proyeccion.a_dict(), sort_keys=True),
        )

    def test_cuenta_los_ocultos(self):
        """Se ocultan exactamente los finales de las materias `bloqueada` (sin cursar)."""
        sin_cursar = {m.codigo for m in self.datos.materias if m.estado == "bloqueada"}
        esperados = [f for f in self.completo.proyeccion.finales if f.codigo in sin_cursar]
        self.assertGreater(len(esperados), 0)
        self.assertEqual(finales_ocultos(self.filtrado.datos, self.filtrado.proyeccion), len(esperados))

    def test_markdown_lista_solo_los_adeudados(self):
        md = a_markdown(self.filtrado)
        tabla = md.split("## Proyección de cursada")[1].split("### Escenarios")[0]
        # CD todavía no se cursó: su final no se lista. AM2 (regularizada) y AN (cursando), sí.
        self.assertNotRegex(tabla, r"CD \(\d{4}-")
        self.assertRegex(tabla, r"AM2 \(\d{4}-")
        self.assertRegex(tabla, r"AN \(\d{4}-")
        self.assertIn("finales de materias todavía sin cursar", tabla)
        self.assertIn("CD", tabla)  # la cursada de CD sigue en la tabla

    def test_markdown_completo_no_lleva_la_nota(self):
        md = a_markdown(self.completo)
        self.assertRegex(md, r"CD \(\d{4}-")
        self.assertNotIn("finales de materias todavía sin cursar", md)

    def test_json_sigue_completo(self):
        periodos = a_json(self.filtrado)["proyeccion"]["periodos"]
        self.assertIn("CD", {f["codigo"] for p in periodos for f in p["finales"]})

    def test_html_no_dibuja_los_de_materias_sin_cursar(self):
        html = a_html(self.filtrado)
        self.assertNotIn("🎓 <b>CD</b>", html)
        self.assertIn("🎓 <b>AM2</b>", html)
        self.assertIn("🎓 <b>CD</b>", a_html(self.completo))

    def test_tablero_recibe_la_preferencia(self):
        payload = construir_payload(self.filtrado)
        self.assertFalse(payload["config"]["mostrarFinalesSinCursar"])
        self.assertTrue(construir_payload(self.completo)["config"]["mostrarFinalesSinCursar"])
        # El tablero conserva todos los finales en su estado: solo deja de dibujarlos.
        self.assertIn("CD", payload["plan"]["finales"])

    def test_plantilla_sabe_ocultar(self):
        html = a_tablero_html(self.filtrado)
        self.assertIn('id="chkFuturos"', html)
        self.assertIn("function acomodarOcultos()", html)
        self.assertIn('"mostrarFinalesSinCursar": false', html)


class TestDeterminismoConPins(CasoConDatos):
    def test_misma_entrada_mismo_plan(self):
        datos = con_plan_manual(
            self.datos, cursadas={"CD": "1C-2027"}, finales={"AM2": "dic-2026"}, promociones=("GG",)
        )
        primera = json.dumps(proyectar(datos).a_dict(), sort_keys=True)
        segunda = json.dumps(proyectar(datos).a_dict(), sort_keys=True)
        self.assertEqual(primera, segunda)


if __name__ == "__main__":
    unittest.main()
