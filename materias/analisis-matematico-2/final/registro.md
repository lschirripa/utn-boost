# Registro de práctica y errores — Final · Análisis Matemático II

> Acá se anota **cada sesión de práctica** (con `/registrar` o a mano con este mismo
> formato). `/plan` y `/estrategia` leen este archivo para reponderar prioridades:
> lo que falla sube, lo que sale bien baja.

## Tablero (lo mantiene `/registrar`)

| Tema | Practicado | Último resultado | Tendencia |
|---|---|---|---|
| #Flujo | 4× | 🟡 | → |
| #Divergencia | 2× | 🟡 | → |
| #Circulacion | 5× | 🟡 | → |
| #Green | (parte de las 5) | 🟡 | → |
| #Stokes | (parte de las 5) | 🟡 | → |
| #EDOSegundoOrden | 3× | 🟡 | → |
| Teóricos T-A…T-D | 0× | — | — |
| **Final real 2026-09-29** | 1× (rendido) | ❌ desaprobado | — |
| **Final real 2026-12-16** | 1× (rendido) | ✅ **aprobado con 6** | ↑ |

**Errores recurrentes detectados:** _(sin detalle: las sesiones del 20 al 22 se informaron sólo con cantidades)_

**Inseguridad declarada (2026-09-23):** en flujo, circulación y EDO «tengo más noción que del resto, pero no me siento seguro». Se trata con simulacros cronometrados, no con más ejercicios sueltos.

---

## Sesiones

## 2026-12-16 — Final rendido: **aprobado con 6** (informado el 2026-12-18)

- **Material:** el final real del 2026-12-16 (3ª mesa de diciembre, 2º intento). El enunciado no está en el dataset: Lucho no lo pasó y no se indexó.
- **Temas:** _(sin detalle: no se informó qué ítems tomaron ni cuáles eligió)_
- **Resultado:** ✅ **aprobado con 6**. Materia aprobada; `carrera/datos/estado.json` actualizado el 2026-12-18.
- **Errores puntuales:** no especificados.
- **Nota:** cierra la preparación del final. Guías, machete, simulacros y estrategia quedan de archivo.

## 2026-09-29 — Final rendido: **desaprobado** (informado el 2026-12-07)

- **Material:** el final real del 2026-09-29 (indexado el 2026-12-07 en `examenes/INDICE.md`). Lo que tomaron: **T1** definir derivada direccional + relación con el gradiente, y calcularla por definición en `x³/(x²+y²)`; **T2** dos V/F (plano tangente paralelo al `xy`; campo conservativo en `R² − {(0,0)}`); **P1** composición + plano tangente dado → dirección de derivada direccional máxima; **P2** masa entre paraboloide y cono (1er cuadrante en `x,y`); **P3** flujo por la semiesfera abierta `z = √(4 − x² − y²)` (Gauss con tapa); **P4** Green sobre una región cuyo borde es la solución de una EDO de 2º orden.
- **Temas:** #DerivadaDireccional #Gradiente #PlanoTangente #Conservativo #ReglaCadena #MasaCuerpo #Flujo #Divergencia #Circulacion #Green #EDOSegundoOrden
- **Resultado:** ❌ desaprobado. **Sin detalle** de qué ítems se intentaron ni dónde falló cada uno.
- **Errores puntuales:** no especificados. _Pendiente: anotar con `/registrar` qué 3 ítems se eligieron y qué pasó en cada uno; es el dato que más reordena el plan de diciembre._
- **Nota:** lectura sobre el enunciado (no sobre la hoja de Lucho): el teórico **no** fue ninguno de los cuatro preparados (independencia de la trayectoria, Green, Stokes, Gauss) sino del bloque de varias variables, que el plan de septiembre había dejado afuera. Es el primer final desaprobado de AM2 (`intentosFinal: 1` en `carrera/datos/estado.json`). Próxima mesa: **2026-12-16**.

## 2026-09-20 a 2026-09-22 — Circulación, un flujo más y EDO (informado el 2026-09-23)

- **Material:** 1 flujo (el 4º; no se indicó cuál), 5 circulaciones entre Green y Stokes, 3 EDO de 2º orden. Sin detalle de exámenes ni de errores.
- **Temas:** #Flujo #Circulacion #Green #Stokes #EDOSegundoOrden
- **Resultado:** 🟡 en los tres temas (declarado: «no me siento seguro»)
- **Errores puntuales:** no especificados.
- **Nota:** los teóricos (T-A…T-D), B6, varias variables y el cilindro `2025-07-15 P4` del plan del 20/9 no se hicieron (o no se informaron). Plan recalculado el 2026-09-23 a 5 días + víspera, con el 1P de AG el 28.

## 2026-09-17 a 2026-09-19 — sin sesiones

- **Nota:** no se estudió. El 2026-09-20 se confirma que la mesa pasa al **2026-09-29**; plan recalculado a 9 días con AG el 28.

## 2026-09-16 — Flujo (D1 del plan, terminado 3 días tarde)

- **Material:**
  - P1 de 2026-07-28 (Gauss, cilindro `x²+z²≤4`, `0≤y≤2`) → 🟡
  - P4 de 2025-07-29 (Gauss, `3≤z≤7−x²−y²`) → 🟡
  - P2 de 2025-09-25 (flujo directo, paraboloide abierto orientado `z⁺`) → 🟡
- **Temas:** #Flujo #Divergencia
- **Resultado:** 🟡 salieron con ayuda / dudas (sin detalle del error)
- **Errores puntuales:** no especificados; queda sin practicar el flujo directo por **cilindro** (`2025-07-15 P4` ≡ `2025-12-02 P4`) y las variantes de superficie abierta que no entraron en el D1.
- **Nota:** el D1 (planificado para el 2026-09-13) se completó recién el 2026-09-16: el plan va 3 días atrasado. Próximo: 2026-09-17 Green + Stokes en el mismo día (D2 + D3), intentando llegar también a D4.


<!-- Formato de cada entrada (una por sesión de práctica):

## AAAA-MM-DD — <qué se practicó>

- **Material:** P3 de 2022-07-15 / apunte 15 / simulacro 01…
- **Temas:** #Tag #Tag
- **Resultado:** ✅ bien | 🟡 con ayuda / dudas | ❌ mal
- **Errores puntuales:** (ej.: olvidé un caso borde; me equivoqué en un paso
  intermedio; no supe arrancar la demostración)
- **Tiempo:** 25 min
- **Nota:** libre.
-->
