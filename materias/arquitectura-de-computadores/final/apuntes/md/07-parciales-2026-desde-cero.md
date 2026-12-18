# Los dos parciales de 2026, resueltos, y la teoría que faltaba

> Fuentes: `final/examenes/INDICE.md`, sección "Parciales de 2026" (segundo parcial del 2026-11-26 y su recuperatorio del 2026-12-01, comisión K1001: 32 preguntas). `fuentes/clases/u12-paralelismo/`: `2026 U12.1 Paralelismo Introducción Flynn ILP.pptx`, `2026 U12.3 Paralelismo Threads.pptx`, `2026 U12.4 Paralelismo Arquitecturas paralelas.pptx` (presentaciones de la cátedra de noviembre de 2026) y `EVALUACIONES PARA DOCENTES PROCESADORES AVANZADOS.doc`. `fuentes/clases/u05-u07-logica-reloj/C14.pdf` (Quiroga, cap. 14). `fuentes/clases/u11-entrada-salida/`: `UnidadXI_EntradaSalida 2024.pptx` y `C13.pdf` (Quiroga, cap. 13). `fuentes/clases/u10-memorias/`: `C9.pdf` (Quiroga, cap. 9, §9.6), `Copia de Capítulo 08-MEM-SEGM.doc` y `Copia de Capítulo 09-PAGINACION.doc` (Angulo, caps. 8 y 9). `fuentes/clases/u08-u09-cpu-assembler/`: `Capítulo 07-MMPA.doc`, `Capítulo 14-INTERRUPCIONES.doc (1).docx`, `Capítulo 17.doc` (Angulo, caps. 7, 14 y 17) y `Resumen de las Instrucciones que debo conocer del Capitulo 17 de Angulo.pdf` (hoja de instrucciones). Cuentas verificadas con Python. Generado 2026-12-18.
>
> **Cómo usarla:** primero la Parte A (25 min de lectura: es teoría que las guías 01 a 06 casi no tienen). Después la Parte B **como simulacro**: cada pregunta está en un desplegable con el enunciado a la vista y la resolución adentro; contestá en papel y recién ahí abrí. Cerrá con el "Resumen en una página". Tiempo total: ≈ 1 h 30.
>
> **Qué es de la cátedra y qué es mío:** las definiciones de la Parte A están con las palabras de las presentaciones de 2026 y de los capítulos que da la cátedra, con la cita al lado. Son agregados míos las frases "en criollo", las cuentas intermedias y lo marcado como **agregado propio**. Lo que **no sale de ninguna fuente bajada** está con ⚠ (son dos cosas: el protocolo MESI y la frase "punto a punto").
>
> **Sobre las correcciones:** del parcial del 26/11 solo hay la hoja en blanco. Del recuperatorio hay una hoja corregida (nota 6): sé qué respuestas le marcaron bien y cuáles mal, pero **no hay respuesta oficial escrita**. En las tres que le marcaron mal (R-4, R-7 y R-9) la respuesta de acá sale de la fuente de la cátedra, no de una clave de corrección.

---

> **🧭 Ruta corta (≈ 1 h 30)**
>
> - **Orden:** Parte A completa (25 min) → Parte B, recuperatorio primero (es el que tiene corrección; 30 min) → Parte B, parcial (25 min) → Resumen (10 min).
> - **Si solo tenés 40 minutos:** §A.1 a §A.5 (paralelismo) y §A.8 a §A.10 (las tres que le marcaron mal al alumno), y el Resumen.
> - **Lo que ya sabés hacer** (cuentas de las guías 02, 03 y 04) acá está resuelto corto y con la referencia a la receta; no lo releas si te salió.
> - En el final **no hay ayudamemoria**: todo va de memoria.

## Por qué existe esta guía

Son el **segundo parcial** (2026-11-26) y su **recuperatorio** (2026-12-01) de una comisión de la cursada 2026. Tienen el mismo formato que el final (16 preguntas cortas, se aprueba con 9) y un alumno que rindió el final en diciembre de 2026 contó que "tomaron casi todo del segundo parcial". Por eso vale la pena saberlos de memoria.

**La advertencia honesta:** son parciales de **una** comisión, no finales, y no entran en las frecuencias de `estrategia.md`. El dato de que el final se les parece viene de **un solo alumno** y de un solo llamado. Tomalos como un simulacro muy bien apuntado, no como una garantía: las guías 02, 03 y 04 siguen siendo el núcleo. Lo que estos parciales agregan de verdad es que **10 de las 32 preguntas** son de las unidades 11 y 12 (entrada/salida y paralelismo), que en los finales viejos casi no aparecían.

---

# Parte A. Teoría que las otras guías no tienen

## A.1 Taxonomía de Flynn

Clasifica las arquitecturas según **dos dimensiones independientes: flujo de instrucciones y flujo de datos**; cada una puede ser **simple o múltiple** (U12.1, diapositiva 5; Quiroga §14.3.1). Salen 4 clases:

| Sigla | Significa | La cátedra dice (U12.1, diap. 6 a 9) |
|---|---|---|
| **SISD** | Instrucción única, datos únicos | Un flujo de instrucciones sobre un flujo de datos. PC de un solo núcleo, von Neumann |
| **SIMD** | Instrucción única, datos múltiples | Varias operaciones de cálculo con una sola instrucción (paralelismo a nivel de datos). Procesadores vectoriales y matriciales, GPU |
| **MISD** | Instrucciones múltiples, datos únicos | "No hay implementaciones" (Quiroga la llama paralelismo redundante) |
| **MIMD** | Instrucciones múltiples, datos múltiples | Supercomputadoras, clústeres, SMP, PC multinúcleo |

**Qué dejar escrito:** "Clasifica según flujo de instrucciones y flujo de datos, simple o múltiple: SISD, SIMD, MISD y MIMD", con el significado de cada sigla. Truco (agregado propio): S/M de instrucciones primero, S/M de datos después.

## A.2 Pipeline (segmentado) y superescalar

- **Pipeline o procesador segmentado:** la ejecución de la instrucción se divide en etapas y se superponen las etapas de instrucciones distintas. Con segmentación el CPI (ciclos por instrucción) baja "idealmente hasta 1" (U12.1, diap. 39). Hay **una** unidad por etapa.
- **Superescalar:** procesadores "con **múltiples unidades funcionales de un mismo tipo** que se pueden usar a la vez" (U12.1, diap. 4). Quiroga §14.2: "si por cada etapa se **duplica** la cantidad de unidades de ejecución, el diseño es superescalar, o sea que se crean **múltiples vías de procesamiento paralelo a nivel instrucción**"; así se duplica "la cantidad de instrucciones por ciclo de reloj". O sea: **ejecutan más de una instrucción por ciclo** (CPI menor que 1, diap. 39).
- Dato extra (diap. 40): superescalar = explotación **dinámica** (el procesador decide qué instrucciones se procesan en cada ciclo, en orden o fuera de orden; número **variable** por ciclo). VLIW = explotación **estática** (decide el compilador; número fijo).

**Qué dejar escrito:** "Tienen varias unidades funcionales del mismo tipo (varios cauces o pipelines en paralelo), por lo que ejecutan más de una instrucción por ciclo de reloj". Lo de "dinámica" va **después**, como agregado: solo eso no alcanzó (ver R-9).

## A.3 Predicción de saltos: estática y dinámica

Los saltos son el "obstáculo de control" del pipeline y se atacan con predicción y especulación (U12.1, diap. 32). Clasificación de la diapositiva 34:

- **Estática:** es **en tiempo de compilación**; se basa en **reglas fijas**. Ejemplos (diap. 35): "siempre tomado / nunca tomado"; "hacia atrás se toma (bucles), hacia adelante no (if-else)".
- **Dinámica:** es **en tiempo de ejecución**; analiza el **comportamiento de los saltos previos** (la historia) para anticipar el resultado actual. Más rendimiento, más compleja de implementar (diap. 36). Usa el BTB, *Branch Target Buffer*, que guarda direcciones y resultados de saltos anteriores (diap. 37).
- Híbrida: mezcla varios predictores.

Quiroga §14.4.1.10 dice lo mismo: estática "a nivel compilación"; dinámica "durante la ejecución, en la que se construye una tabla de saltos".

**Qué dejar escrito:** "Estática: la hace el compilador con reglas fijas, no cambia. Dinámica: la hace el procesador en ejecución, según la historia de los saltos anteriores".

## A.4 Procesos e hilos (threads)

- **Proceso:** un programa en ejecución, con su propia zona de memoria, código, registros y pila (U12.3, diap. 3 y 4).
- **Hilo:** un proceso se divide en flujos de instrucciones más pequeños. "Los threads viven dentro de los procesos. […] **Un thread le pertenece a un proceso** y, a su vez, un proceso puede poseer múltiples threads" (U12.3, diap. 5).
- Los hilos **comparten** recursos y memoria del proceso; cada uno tiene **su propio contador de programa, pila y variables locales**. Cambiar entre hilos del mismo proceso es más rápido que cambiar de proceso (diap. 6).

**Qué dejar escrito:** "No. Un hilo pertenece a un solo proceso (se crea, ejecuta y termina dentro de él); es el proceso el que puede tener varios hilos".

## A.5 Coherencia de caché con varios núcleos: MESI

Lo que **sí** dice la cátedra (U12.4, diap. 3): "La coherencia de caché significa que si un procesador actualiza una ubicación en la memoria compartida, **todos los demás procesadores lo saben**. Se logra a nivel de hardware". Quiroga §14.3 agrega que "el controlador de caché es el encargado de mantener la coherencia".

⚠ **El nombre MESI no está en ninguna fuente bajada** (ni en las cuatro presentaciones de la unidad 12 ni en los caps. 9 y 14). Al alumno se lo corrigieron **bien**, así que la respuesta vale. **Agregado propio** (respuesta estándar): MESI son los cuatro estados que puede tener cada línea de caché: **M**odified (modificada, solo acá), **E**xclusive (igual a memoria, solo acá), **S**hared (igual a memoria, copiada en varias cachés) e **I**nvalid (no válida).

**Qué dejar escrito:** "MESI". Si piden más: los cuatro estados.

## A.6 DMA (acceso directo a memoria)

"El módulo de E/S y la memoria principal **intercambian datos directamente, sin la intervención del procesador**" (Unidad XI, diap. 19). El controlador DMA "posibilita una transferencia entre un dispositivo de entrada/salida y la memoria interna sin intervención de la CPU, **solo necesita el permiso** de la misma"; mientras tiene el bus es **maestro**. La CPU solo le pasa los parámetros (cantidad de palabras, posición inicial en memoria, dirección del dispositivo) "y queda liberada para realizar otra actividad" (Quiroga §13.4.3). Al terminar avisa con una **interrupción** (diap. 20). La forma más común de tomar el bus es el **robo de ciclo** (diap. 21). Se usa con dispositivos rápidos que transfieren por bloques.

**Qué dejar escrito:** "Transfiere datos directamente entre un dispositivo de E/S y la memoria principal sin que intervenga la CPU, que queda libre; la CPU solo cede el bus".

## A.7 Topología bus contra punto a punto

Lo que dice la fuente sobre el **bus**: "es un enlace de comunicación que permite la transferencia entre dos o más dispositivos (**alternadamente**); es un **recurso hardware compartido**" (Quiroga §13.5). Como es compartido, hay que decidir quién lo usa (**arbitraje**, §13.3.6) y, con muchos dispositivos, se produce "la **espera de pedidos**" y "el alto tráfico del bus" no deja a la CPU acceder a memoria tan rápido "como lo haría si no lo compartiese".

⚠ **La expresión "punto a punto" no aparece en las fuentes bajadas** (cap. 13, presentación y TP de la Unidad XI). **Agregado propio:** en una conexión punto a punto cada par de dispositivos tiene su enlace **dedicado**, así que no hay que turnarse.

**Qué dejar escrito:** "El bus es un medio compartido: transmite un solo dispositivo por vez, hace falta arbitraje y los demás esperan (cuello de botella). En punto a punto el enlace es dedicado y no se comparte".

## A.8 Los 3 componentes de un sistema de memoria caché

"Una caché es un subsistema constituido por **una memoria de etiquetas, una memoria de datos y un controlador**" (Quiroga §9.6, p. 217; es lo mismo que la guía 03 §7.2).

- **Memoria de datos:** las líneas, cada una con un bloque copiado de la memoria principal.
- **Memoria de etiquetas** (tags): una etiqueta por línea; dice qué bloque de la RAM está en esa línea.
- **Controlador:** "el cerebro"; captura la dirección física, la mapea y verifica si hay acierto.

**No confundir** con "etiqueta / línea / palabra", que son los **campos de la dirección física** (guía 03 §8). Esa confusión es la que le marcaron mal al alumno.

**Qué dejar escrito:** "Memoria de etiquetas, memoria de datos y controlador".

## A.9 PIC: por dónde llega el número de interrupción

Los dispositivos piden por sus líneas IRQ al **PIC** (controlador de interrupciones programable; APIC en el Pentium), que decide cuál pasa y levanta **INTR**. Si IF = 1 la CPU acepta y "responde con **dos ciclos de reconocimiento** de interrupción [INTA]. Durante dichos ciclos, el componente externo que haya solicitado la interrupción deberá introducir el valor de la entrada de la tabla IDT […] por las **8 líneas de menos peso del bus de datos (D0-D7)**" (Angulo §14.2.1; guía 05 §2).

El orden importa: **primero** llega el número (el tipo o vector) **por el bus de datos**; **después** la CPU usa ese número como índice en la tabla de vectores (IDT) para encontrar la rutina. La tabla no "entrega" el número: se consulta con él.

**Qué dejar escrito:** "Por el bus de datos (líneas D0 a D7): el PIC pone el número de vector durante el ciclo de reconocimiento INTA".

## A.10 MMU: dónde está y qué la compone

"La MMU [está] **integrada en el hardware del Pentium**" (Angulo cap. 8): está **dentro del procesador**. La componen la **unidad de segmentación** (funciona siempre) y la **unidad de paginación** (optativa, bit PG de CR0). Convierte la dirección virtual de 46 bits en física de 32 (guía 04 §1).

**Qué dejar escrito:** "Dentro del microprocesador. Unidad de segmentación y unidad de paginación".

## A.11 Registros de segmento: tamaño en modo real y en protegido

Son **de 16 bits en los dos modos** (Angulo cap. 8; guía 02 §1). Lo que cambia es **qué guardan**: en modo real, la **base** del segmento (se multiplica por 16); en modo protegido, el **selector** (índice de 13 bits + TI + RPL de 2 bits). En modo protegido cada uno tiene asociado un **registro caché "invisible" de 64 bits** donde se carga el descriptor (Angulo cap. 8).

**Qué dejar escrito:** "16 bits en ambos. En real contienen la base; en protegido, el selector (más un registro oculto de 64 bits con el descriptor)".

## A.12 PUSH, y cuándo se actualiza SP

`PUSH` "transfiere un registro a la pila" (Angulo §17.8). La hoja de instrucciones de la cátedra lo escribe `DEC SP, [SP] := Source`: **primero decrementa SP y después escribe** el dato en la nueva cima. Angulo cap. 7: "el procesador decrementa el puntero ESP y escribe el elemento en la cima de la pila". En 16 bits resta 2. `POP` es al revés: lee y **después** incrementa (`Dest := [SP], INC SP`).

**Qué dejar escrito:** "Guarda el operando en la cima de la pila. SP se actualiza **antes**: primero SP = SP − 2 y luego se escribe en SS:SP".

## A.13 PUSHA, POPA, PUSHF y POPF

La guía 02 no las tiene. Angulo §17.8 y la hoja de instrucciones:

| Instrucción | Qué hace (Angulo §17.8) | Orden (hoja de instrucciones) |
|---|---|---|
| `PUSHA` | Transfiere a la pila los **ocho registros generales de 16 bits** | `AX, CX, DX, BX, SP, BP, SI, DI` |
| `POPA` | Transfiere desde la pila ocho palabras que se cargan en los ocho registros generales | `DI, SI, BP, SP, BX, DX, CX, AX` (orden inverso) |
| `PUSHF` | Transfiere a la pila el **registro de los señalizadores** (flags) | |
| `POPF` | Transfiere desde la cima de la pila una palabra al registro de señalizadores | **Modifica todos los flags** |

**Agregado propio** (se deduce de que cada PUSH resta 2): `PUSHA` apila 8 palabras, así que SP baja 16 = `10h`; `POPA` lo sube `10h`; `PUSHF` resta 2 y `POPF` suma 2. Ejemplo: SP = `FFFE`; después de `PUSHA`, SP = `FFEE`; después de `PUSHF`, SP = `FFEC`. No apilan los registros de segmento ni IP. Las versiones de 32 bits son `PUSHAD`, `POPAD`, `PUSHFD`, `POPFD`.

**Qué dejar escrito:** "PUSHA/POPA: guardan/recuperan los 8 registros generales. PUSHF/POPF: guardan/recuperan el registro de flags". Sirven para resguardar el contexto al entrar a una rutina.

---

# Parte B. Los dos parciales resueltos

Hacelos como simulacro: 16 preguntas, 9 para aprobar. La grilla del parcial: 16 → 10, 15 → 9, 14 o 13 → 8, 12 → 7, 11 a 9 → 6, 8 → 5.

## B.1 Recuperatorio del 2026-12-01 (el que tiene corrección)

<details>
<summary><strong>R-1</strong> — Clasificación de las arquitecturas de computadoras según la taxonomía de Flynn. (Alumno: en blanco.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

Según flujo de instrucciones y flujo de datos, cada uno simple o múltiple: **SISD** (una instrucción, un dato: von Neumann, un núcleo), **SIMD** (una instrucción, muchos datos: vectoriales, GPU), **MISD** (muchas instrucciones, un dato: sin implementaciones) y **MIMD** (muchas instrucciones, muchos datos: multinúcleo, clústeres). Teoría en §A.1.

</details>

</details>

<details>
<summary><strong>R-2</strong> — Si se tiene un bus de direcciones de 36 bits, ¿cuál es el tamaño máximo de memoria física que se puede direccionar?</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
2^{36} = 2^{6}\cdot 2^{30} = 64\ \text{G posiciones} = 64\ \text{GB}
$$

Al alumno le aceptaron "2³⁶ posiciones"; conviene dar las dos formas. Receta en guía 03 §2 y §4.

</details>

</details>

<details>
<summary><strong>R-3</strong> — Indique en hexadecimal la dirección inicial y final de la memoria del punto anterior.</summary>

<details>
<summary><strong>Resolución</strong></summary>

36 bits son 36 / 4 = **9 dígitos hexadecimales**. Inicial: `000000000h`. Final: `FFFFFFFFFh` (nueve F). Receta en guía 03 §3.

</details>

</details>

<details>
<summary><strong>R-4</strong> — Mencione los 3 componentes de un sistema de memoria caché. (Alumno, MAL: "etiqueta / línea / palabra".)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Memoria de etiquetas, memoria de datos y controlador** (Quiroga §9.6: "un subsistema constituido por una memoria de etiquetas, una memoria de datos y un controlador").

Por qué estaba mal lo del alumno: etiqueta / línea / palabra son los **campos en que se divide la dirección física**, no las partes de la caché. Teoría en §A.8 y guía 03 §7.2.

</details>

</details>

<details>
<summary><strong>R-5</strong> — Mencione un protocolo de coherencia de caché cuando trabajamos con más de un núcleo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**MESI** (corregido como bien). ⚠ No figura en las fuentes bajadas; los estados son Modified, Exclusive, Shared, Invalid (agregado propio). Ver §A.5.

</details>

</details>

<details>
<summary><strong>R-6</strong> — ¿Cómo se denomina el módulo que recibe los IRQ de los dispositivos de entrada y decide cuál enviarle al procesador para pedir la interrupción?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El **PIC** (controlador de interrupciones programable); en el Pentium y sucesores, el **APIC**. Guía 05 §2.

</details>

</details>

<details>
<summary><strong>R-7</strong> — Si el procesador acepta el pedido de interrupción del punto anterior, ¿por dónde le llega la identificación del tipo de interrupción? (Alumno, MAL: "de la tabla de vectores de interrupción".)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Por el bus de datos**: el PIC pone el número de vector (8 bits) en las líneas **D0 a D7** durante los ciclos de reconocimiento (**INTA**) con que responde la CPU (Angulo §14.2.1).

Por qué estaba mal: la tabla de vectores es el **paso siguiente**. Con el número que llegó por el bus de datos, la CPU entra a la tabla para sacar la dirección de la rutina. Teoría en §A.9 y guía 05 §2.

</details>

</details>

<details>
<summary><strong>R-8</strong> — ¿Cuál es el modo de direccionamiento de la instrucción MOV CX,0005?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Inmediato**: el operando (0005) está en la propia instrucción. Guía 02 §6.

</details>

</details>

<details>
<summary><strong>R-9</strong> — ¿Qué característica presentan los procesadores llamados superescalares? (Alumno, MAL: "su ejecución es dinámica y el procesador decide qué instrucciones pasan; su hardware es más complejo".)</summary>

<details>
<summary><strong>Resolución</strong></summary>

Tienen **múltiples unidades funcionales de un mismo tipo que se usan a la vez** (se duplican las unidades de cada etapa: varios pipelines en paralelo), por lo que **ejecutan más de una instrucción por ciclo de reloj** (U12.1, diap. 4 y 39; Quiroga §14.2).

Sobre la corrección: lo que puso el alumno se parece a la diapositiva 40 ("explotación dinámica; las instrucciones que se procesan en cada ciclo las decide el procesador"), pero le pusieron 0. No hay clave oficial; lo más probable es que faltara la característica que **define** al superescalar: varias instrucciones a la vez por tener unidades repetidas. Escribí eso primero y lo de "dinámico" como agregado. Teoría en §A.2.

</details>

</details>

<details>
<summary><strong>R-10</strong> — Se accede a una instrucción cuya dirección física es A002E7C0. Si la dirección segmentada virtual es A003:0001D6B0, indicar el valor del campo base del descriptor de segmento, sabiendo que trabaja en modo segmentado puro.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Segmentado puro (sin paginación): la dirección lineal **es** la física. Lineal = base + desplazamiento, así que base = física − desplazamiento:

```
  A002E7C0
− 0001D6B0
----------
  A0011110
```

**Base = `A0011110h`.** Control: `A0011110 + 0001D6B0 = A002E7C0`. Receta en guía 04 §4.2 (al revés).

</details>

</details>

<details>
<summary><strong>R-11</strong> — Para el ejercicio anterior, indicar en qué tabla se encuentra el descriptor de segmento y su justificación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Selector `A003h` = `1010 0000 0000 0|0|11`. Bit TI (bit 2) = **0** → **GDT** (tabla global de descriptores). De yapa: índice = `1 0100 0000 0000` = `1400h` = 5120; RPL = `11` = 3. Receta en guía 04 §3.2.

</details>

</details>

<details>
<summary><strong>R-12</strong> — Para el ejercicio 10, si ahora se activa la unidad de paginación con páginas de 4 KB y la página está presente en memoria, ¿cuál será la dirección física si el campo base del descriptor de la tabla de páginas es igual a C800F? (Alumno: en blanco.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** La dirección lineal es la que antes era la física: `A002E7C0` (base + desplazamiento, R-10).

**Paso 2.** Páginas de 4 KB → los **12 bits bajos** (3 dígitos hexa) son el desplazamiento dentro de la página: `7C0`.

**Paso 3.** El campo base de la entrada de la tabla de páginas (20 bits, 5 dígitos hexa) es el número de marco: `C800F`. Se **concatena**, no se suma:

```
C800F | 7C0  →  C800F7C0
```

**Dirección física = `C800F7C0h`.** Receta en guía 04 §7.3. Error típico: sumar `C800F` a la lineal, o usar el desplazamiento de la segmentada (`6B0`) en vez del de la lineal (`7C0`).

</details>

</details>

<details>
<summary><strong>R-13</strong> — Memoria principal de 8 GB direccionada al byte. La caché tiene 1 K líneas, con bloques de 64 bytes, en correspondencia directa. Indique el nombre y la cantidad de bits de los campos en que dividimos la dirección física.</summary>

<details>
<summary><strong>Resolución</strong></summary>

- Dirección física: 8 GB = 2³³ → **33 bits**.
- Palabra (byte dentro del bloque): 64 = 2⁶ → **6 bits**.
- Línea: 1 K = 2¹⁰ → **10 bits**.
- Etiqueta: 33 − 10 − 6 = **17 bits**.

**Etiqueta 17 / línea 10 / palabra 6.** Receta en guía 03 §8.2.

</details>

</details>

<details>
<summary><strong>R-14</strong> — Para el ejercicio anterior, indique la capacidad de la memoria caché.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Líneas × bytes por línea = 1 K × 64 B = 2¹⁰ × 2⁶ = 2¹⁶ B = **64 KB**. Es el tamaño de la memoria de datos (las etiquetas no se cuentan). Guía 03 §8.4.

</details>

</details>

<details>
<summary><strong>R-15</strong> — CS=B500 DS=A000 SS=073F IP=0200 SP=FA00 AX=000A BX=BCDE; la siguiente instrucción a ejecutar es ADD [BX],AX. Indicar la dirección física a partir de donde se guarda el dato y cuántos bytes ocupa. (Alumno, MAL: C0CDEh, 2 bytes.)</summary>

<details>
<summary><strong>Resolución</strong></summary>

`[BX]` es un **dato en memoria**: el segmento es **DS** y el desplazamiento es BX.

```
DS × 10h = A0000
+ BX     =  BCDE
----------------
           ABCDE
```

**Dirección física = `ABCDEh`. Ocupa 2 bytes** (`ABCDE` y `ABCDF`), porque el otro operando es AX, de 16 bits.

Por qué estaba mal: `C0CDE` es `B5000 + BCDE`, o sea, usó **CS** en vez de DS. CS va con IP (instrucciones), SS con SP y BP (pila), DS con todo lo demás. Receta en guía 02 §2.

</details>

</details>

<details>
<summary><strong>R-16</strong> — En modo real, ¿cómo se activa la unidad de paginación? Justifique.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**No se puede.** La paginación se habilita poniendo en 1 el bit **PG** de **CR0**, y "a dicho bit solo se le puede modificar en modo protegido" (Angulo cap. 9). Primero hay que pasar a modo protegido con el bit **PE** de CR0 y recién ahí activar PG. Guía 04 §2.2.

</details>

</details>

## B.2 Segundo parcial del 2026-11-26 (sin corrección)

<details>
<summary><strong>2P-1</strong> — ¿Qué tamaño en bits tienen los registros de segmento en modo real y qué tamaño en modo protegido?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**16 bits en los dos modos.** En modo real contienen la base del segmento; en modo protegido, el selector (13 bits de índice + TI + 2 de RPL), y tienen asociado un registro caché invisible de 64 bits con el descriptor. Teoría en §A.11.

</details>

</details>

<details>
<summary><strong>2P-2</strong> — ¿Se atiende una interrupción no enmascarable (NMI) si el flag IF es cero? Justifique.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Sí.** El flag IF solo habilita o prohíbe las **enmascarables** (las que entran por INTR). "La señal IF no afecta a la generación de excepciones o interrupciones no mascarables como la NMI" (Angulo cap. 7); la NMI "es siempre atendida" y usa el vector 2. Guía 05 §1 y §2.

</details>

</details>

<details>
<summary><strong>2P-3</strong> — ¿Qué operación realiza la instrucción PUSH y cuándo actualiza el SP, antes o después del PUSH?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Guarda el operando (un registro) en la cima de la pila. El SP se actualiza **antes**: primero se decrementa (SP = SP − 2) y después se escribe el dato en `SS:SP` (hoja de instrucciones: `DEC SP, [SP] := Source`). Teoría en §A.12 y guía 02 §3.

</details>

</details>

<details>
<summary><strong>2P-4</strong> — ¿Dónde está ubicada la MMU y qué unidades la componen?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Dentro del microprocesador** (integrada en su hardware). La componen la **unidad de segmentación** y la **unidad de paginación**. Teoría en §A.10 y guía 04 §1.

</details>

</details>

<details>
<summary><strong>2P-5</strong> — El código de una aplicación ocupa 26000 bytes, sus datos 10000 bytes y la pila 2400 bytes; la memoria se gestiona en forma paginada con páginas de 4 KB. ¿Cuántas páginas utiliza de memoria?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Criterio de la guía 04 §9.2: **cada segmento se pagina por separado** y se redondea hacia arriba.

| Segmento | Bytes | Bytes / 4096 | Páginas |
|---|---|---|---|
| Código | 26 000 | 6,35 | **7** |
| Datos | 10 000 | 2,44 | **3** |
| Pila | 2400 | 0,59 | **1** |
| **Total** | | | **11** |

**Respuesta: 11 páginas.**

Aclaración: si se suma todo antes de dividir (38 400 / 4096 = 9,375) dan **10**. No hay corrección de este parcial; 11 es lo coherente con la guía de paginación de la cátedra (una página pertenece a un solo segmento). Dejá la tablita escrita para que se vea el criterio.

</details>

</details>

<details>
<summary><strong>2P-6</strong> — Si la CPU pide un dato de una página que no se encuentra en memoria, ¿qué tipo de interrupción se produce?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Una **excepción** (interrupción interna, la genera la propia CPU): el **fallo de página**, vector 14, de clase **falta**. La detecta la unidad de paginación (bit P = 0); la resuelve el sistema operativo trayendo la página del disco, y se reintenta la instrucción. Guía 05 §5 y guía 04 §8.

</details>

</details>

<details>
<summary><strong>2P-7</strong> — ¿Un hilo/thread puede pertenecer a varios procesos? Justifique.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**No.** Los hilos "viven dentro de los procesos": se crean, ejecutan y finalizan dentro de un proceso. Un thread le pertenece a **un** proceso, y un proceso puede tener **múltiples** threads, que comparten su memoria y recursos (U12.3, diap. 5). Teoría en §A.4.

</details>

</details>

<details>
<summary><strong>2P-8</strong> — Se accede a una instrucción a través de la dirección virtual segmentada 0056:0000DFBA. Indique a qué tabla de descriptores se accede y cuál es el índice.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Selector `0056h` = `0000 0000 0101 0|1|10`.

- RPL (2 bits bajos) = `10` = 2.
- **TI (bit 2) = 1 → LDT** (tabla local de descriptores).
- **Índice** (13 bits altos) = `0000000001010` = **10** (`Ah`).

Atajo: índice = selector / 8 = 56h / 8 = 86 / 8 = 10 (sobran 6 = `110` → TI = 1, RPL = 2). Receta en guía 04 §3.2.

</details>

</details>

<details>
<summary><strong>2P-9</strong> — ¿Qué problema presenta la topología de conexión del tipo bus con respecto a la de punto a punto?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El bus es un **recurso compartido**: todos los dispositivos usan las mismas líneas, así que solo uno puede transmitir por vez, hace falta **arbitraje** y se producen **esperas** (el alto tráfico lo vuelve un cuello de botella). En punto a punto cada conexión es dedicada.

⚠ La parte del bus sale de Quiroga §13.5; "punto a punto" no está en las fuentes bajadas (agregado propio). Ver §A.7.

</details>

</details>

<details>
<summary><strong>2P-10</strong> — Para solucionar los problemas de saltos en la técnica de pipeline se usa predicción. ¿Qué diferencia hay entre predicción estática y predicción dinámica?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Estática:** en tiempo de **compilación**, con **reglas fijas** (siempre tomado, nunca tomado, hacia atrás sí y hacia adelante no). **Dinámica:** en tiempo de **ejecución**; el procesador mira el **comportamiento de los saltos anteriores** (historia) para predecir el actual; rinde más y es más compleja (U12.1, diap. 34 a 36). Teoría en §A.3.

</details>

</details>

<details>
<summary><strong>2P-11</strong> — Estado inicial: AX=FFFF BX=00F0 CX=000A DX=0000 DS=1000 ES=0900 SP=FFFE CS=0500 SS=0700 IP=0100. Código: 0500:0100 MOV AX,0004 / 0500:0102 MOV BX,0002 / 0500:0104 ADD AX,BX / 0500:0106 SHR AX,2. Dirección física de la primera instrucción.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Instrucción → `CS:IP` = `0500:0100`.

```
CS × 10h = 05000
+ IP     =  0100
----------------
           05100
```

**Dirección física = `05100h`.** Receta en guía 02 §2.

</details>

</details>

<details>
<summary><strong>2P-12</strong> — Mismo código: modo de direccionamiento de la tercera instrucción (ADD AX,BX).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**De registro** (directo por registro): los dos operandos están en registros de la CPU; no hay corchetes ni constantes. Guía 02 §6.

</details>

</details>

<details>
<summary><strong>2P-13</strong> — Mismo código: ¿qué valor queda en AX y en BX?</summary>

<details>
<summary><strong>Resolución</strong></summary>

| Instrucción | AX | BX |
|---|---|---|
| (inicial) | `FFFF` | `00F0` |
| `MOV AX,0004` | `0004` | `00F0` |
| `MOV BX,0002` | `0004` | `0002` |
| `ADD AX,BX` | `0006` | `0002` |
| `SHR AX,2` | `0001` | `0002` |

`SHR AX,2` corre **dos** lugares a la derecha (divide por 4, sin resto): `0110` → `0011` → `0001`. El último bit que salió es 1, así que queda carry = 1.

**AX = `0001h`, BX = `0002h`.** Errores típicos: correr un solo lugar (daría `0003`) o creer que el 2 se le suma. Recetas en guía 02 §8 y §9.

</details>

</details>

<details>
<summary><strong>2P-14</strong> — ¿Para qué se utiliza el bit G de los atributos de un descriptor de segmento?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es el bit de **granularidad**: indica en qué unidad está expresado el campo **límite** (20 bits). G = 0: en **bytes** (segmento de hasta 1 MB). G = 1: en **páginas de 4 KB** (hasta 4 GB). Angulo cap. 8; guía 04 §4.

</details>

</details>

<details>
<summary><strong>2P-15</strong> — Caché de correspondencia directa de 1 MB, memoria principal de 8 GB y bloque de 32 bytes. Indique cuántos bits identifican la etiqueta y cuántos bits tiene la dirección física.</summary>

<details>
<summary><strong>Resolución</strong></summary>

- Dirección física: 8 GB = 2³³ → **33 bits**.
- Byte dentro del bloque: 32 = 2⁵ → 5 bits.
- Líneas: 1 MB / 32 B = 2²⁰ / 2⁵ = 2¹⁵ → 15 bits.
- Etiqueta: 33 − 15 − 5 = **13 bits**.

Atajo en correspondencia directa: etiqueta = bits de la memoria principal − bits de la caché = 33 − 20 = 13.

**Dirección física de 33 bits; etiqueta de 13 bits** (línea 15, byte 5). Receta en guía 03 §8.2.

</details>

</details>

<details>
<summary><strong>2P-16</strong> — ¿Qué función cumple la DMA?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Permite transferir datos **directamente entre un dispositivo de E/S y la memoria principal, sin intervención de la CPU**: la CPU solo programa al controlador DMA (cantidad de datos, dirección de memoria, dispositivo) y le cede el bus; queda libre para otra cosa y al final recibe una interrupción (Unidad XI, diap. 19 a 21; Quiroga §13.4.3). Teoría en §A.6.

</details>

</details>

---

# Parte C. El "Cuestionario Assembler #1" del aula

Es la autoevaluación que la cátedra tiene colgada en la Unidad 9 del aula general (5 preguntas de opción múltiple sobre un mismo código, 2 puntos cada una). Las respuestas y los comentarios de abajo son los **oficiales** que muestra el aula al terminar el intento del 2026-12-18 (10 de 10). Hacelo tapado después de la guía 02: son las mismas cinco familias del final.

**Código en memoria** (lectura en *little endian*; en la hoja los operandos entre corchetes no se ven, se deducen del código de máquina):

| Dirección | Código de máquina | Instrucción |
|---|---|---|
| `0C9B:0100` | `90` | `NOP` |
| `0C9B:0101` | `A10002` | `MOV AX,[0200]` |
| `0C9B:0104` | `BB3000` | `MOV BX,0030` |
| `0C9B:0107` | `01D8` | `ADD AX,BX` |
| `0C9B:0109` | `A30003` | `MOV [0300],AX` |
| `0C9B:010C` | `CD20` | `INT 20` |

**Estado inicial:** `AX=10A1 BX=0F48 CX=95CD DX=0000 SP=FFEE BP=0000 SI=0000 DI=0000 DS=ES=SS=CS=0C9B IP=0100`. Flags: `NV UP EI PL NZ NA PO NC`. En memoria de datos: `32h` en la dirección `0200` y `A1h` en la `0201`.

<details>
<summary>C.1 ¿Cuál es el tamaño total del código en memoria? a) 14 · b) 12 · c) 10</summary>

<details>
<summary>Resolución</summary>

**14 bytes.** Se cuentan los bytes del código de máquina de cada instrucción: 1 + 3 + 3 + 2 + 3 + 2 = 14. Otra forma: el código va de `0100` a `010D` inclusive.

⚠ El comentario del aula dice "90 → 2 bytes", pero `90` es un solo byte: con 2 la suma daría 15 y la respuesta marcada como correcta es 14. Receta en guía 02 §5.

</details>
</details>

<details>
<summary>C.2 Valor de AX y BX hasta la instrucción 3 inclusive. a) AX = A132h, BX = 0030h · b) AX = 0030h, BX = A132h · c) AX = 0000h, BX = A132h</summary>

<details>
<summary>Resolución</summary>

**AX = A132h, BX = 0030h.** `MOV AX,[0200]` trae 2 bytes de memoria en little endian: el byte de la dirección más baja (`32h`) es la parte baja y el de la más alta (`A1h`) la parte alta, o sea `A132h`. `MOV BX,0030` es una carga en modo inmediato. Receta en guía 01 §6 y guía 02 §8.

</details>
</details>

<details>
<summary>C.3 ¿Cuál es la dirección física de la instrucción MOV [0300],AX (línea 5)? a) 0CAB9h · b) 89FGAh · c) 765A3h</summary>

<details>
<summary>Resolución</summary>

**0CAB9h.** La instrucción está en `0C9B:0109`:

$$
\text{0C9B0h} + \text{0109h} = \text{0CAB9h}
$$

Receta en guía 02 §2.

</details>
</details>

<details>
<summary>C.4 ¿Cuántos accesos a memoria de datos se producen y cuántos modifican el registro eflags? a) 2 y ninguno · b) 0 y 0 · c) 1 y 1</summary>

<details>
<summary>Resolución</summary>

**2 accesos, y ninguno modifica las banderas.** Acceden a memoria de datos `MOV AX,[0200]` (lectura) y `MOV [0300],AX` (escritura). `MOV` no toca los flags; la única instrucción del código que los modifica es `ADD AX,BX`, que no accede a memoria de datos.

</details>
</details>

<details>
<summary>C.5 ¿Cuál es el valor final de AX? a) A162h · b) B2C8h · c) A165h</summary>

<details>
<summary>Resolución</summary>

**A162h.** `ADD AX,BX`:

$$
\text{A132h} + \text{0030h} = \text{A162h}
$$

Después `MOV [0300],AX` guarda `62h` en `0300` y `A1h` en `0301` sin cambiar AX.

</details>
</details>

---

## Resumen en una página

| Si preguntan… | Se contesta… |
|---|---|
| Taxonomía de Flynn | Flujo de instrucciones × flujo de datos, simple o múltiple: SISD, SIMD, MISD, MIMD |
| Superescalar | Varias unidades funcionales del mismo tipo → más de una instrucción por ciclo |
| Predicción estática / dinámica | Compilación, reglas fijas / ejecución, historia de los saltos (BTB) |
| ¿Un hilo en varios procesos? | No: un hilo pertenece a un proceso; un proceso tiene varios hilos |
| Protocolo de coherencia de caché | MESI (⚠ sin fuente): Modified, Exclusive, Shared, Invalid |
| DMA | E/S ↔ memoria directo, sin la CPU; avisa por interrupción |
| Bus contra punto a punto | Bus compartido: uno por vez, arbitraje, esperas (⚠ en parte sin fuente) |
| 3 componentes de la caché | Memoria de etiquetas, memoria de datos, controlador |
| Campos de la dirección (caché directa) | Etiqueta / línea / palabra; etiqueta = bits de MP − bits de caché |
| Capacidad de la caché | Líneas × bytes por línea |
| Quién recibe los IRQ | PIC (APIC) |
| Por dónde llega el tipo de interrupción | Bus de datos, D0 a D7, en el ciclo INTA |
| NMI con IF = 0 | Sí se atiende: IF solo afecta a las enmascarables |
| Página ausente | Excepción de fallo de página (vector 14, falta) |
| MMU | Dentro del procesador; unidad de segmentación + unidad de paginación |
| Registros de segmento | 16 bits en real (base) y en protegido (selector) |
| PUSH | Decrementa SP **antes** y después escribe en SS:SP |
| PUSHA / POPA | 8 registros generales (SP ∓ 10h) |
| PUSHF / POPF | Registro de flags (SP ∓ 2) |
| Selector → tabla e índice | TI (bit 2): 0 GDT, 1 LDT; índice = 13 bits altos = selector / 8 |
| Base del descriptor | Lineal − desplazamiento |
| Física con paginación | Marco (5 hexa) pegado a los 3 hexa bajos de la **lineal** |
| Páginas de un programa | Redondear hacia arriba **por segmento** y sumar |
| Bit G | Granularidad del límite: 0 bytes, 1 páginas de 4 KB |
| Paginación en modo real | No se puede: PE y después PG, en CR0 |
| Dirección física de un dato `[BX]` | DS × 10h + BX (CS es solo para IP) |
| Bus de 36 bits | 2³⁶ = 64 GB; `000000000h` a `FFFFFFFFFh` (9 dígitos) |
| `SHR AX,2` | Dos lugares a la derecha: divide por 4 |

## Errores que ya cometió alguien en estos parciales

1. **Dar los campos de la dirección como "componentes de la caché"** (R-4).
2. **Decir que el número de interrupción "viene de la tabla de vectores"** (R-7): viene por el bus de datos; la tabla se consulta después.
3. **Definir superescalar solo como "dinámico y complejo"** (R-9): falta "más de una instrucción por ciclo".
4. **Usar CS para un dato** (R-15): `[BX]` va con DS.
5. **Dejar en blanco Flynn y la dirección paginada** (R-1 y R-12): son una línea cada una.

---

*Guía generada el 2026-12-18. Fuentes: `final/examenes/INDICE.md` (sección "Parciales de 2026": 32 preguntas, todas resueltas acá; no se usó ningún ítem de los finales reservados 2024-07-23, 2024-07-30 y 2025-07-29); presentaciones de la cátedra U12.1, U12.3 y U12.4 de 2026 y la autoevaluación de procesadores avanzados; Quiroga caps. 9 (§9.6), 13 (§13.3.6, §13.4.3 y §13.5) y 14 (§14.2, §14.3 y §14.4.1.10); presentación de la Unidad XI (2024); Angulo caps. 7, 8, 9, 14 y 17 y la hoja de instrucciones del cap. 17. Sin fuente (⚠): el protocolo MESI y la expresión "punto a punto". Las correcciones "bien / mal" son las de una hoja de alumno del recuperatorio; no hay clave oficial. Cuentas en hexadecimal, potencias y selectores verificados con Python. Parte C agregada el 2026-12-18: "Cuestionario Assembler #1" del aula general, con las respuestas oficiales que muestra al terminar el intento.*
