# Interrupciones y excepciones desde cero

> Fuentes: `fuentes/clases/u08-u09-cpu-assembler/Capítulo 14-INTERRUPCIONES.doc (1).docx` (Angulo, cap. 14: la fuente principal), `Capítulo 07-MMPA.doc` (Angulo, cap. 7: flag IF), `Capítulo 17.doc` (Angulo, cap. 17: instrucciones `INT`, `INTO`, `IRET`, `CLI`), `Guia capitulo17 y MMPA.doc v5.docx` (guía de la cátedra: "instrucción de salto por interrupción"), `fuentes/clases/u10-memorias/Copia de Capítulo 08-MEM-SEGM.doc` y `Copia de Capítulo 09-PAGINACION.doc` (Angulo, cap. 8 y 9: excepciones de memoria virtual), `fuentes/clases/u05-u07-logica-reloj/C7 modificado.pdf` (Quiroga, cap. 7: flag I), `examenes/INDICE.md` (24 finales) y `estrategia.md`. Generado 2026-12-10.
>
> **Cómo usarla:** esto no es un resumen del capítulo. Es **una tabla de definiciones para memorizar** (§1 a §5) más **dos cuentas** (§4). Leé cada sección (5 a 10 min), tapá la tabla y contestá los "Tu turno" en voz alta o en papel, **con una frase**, que es lo que entra en el renglón del final. La respuesta está plegada. Tiempo total: ≈ 2 h 30.
>
> **Qué es de la cátedra y qué es mío:** las definiciones salen de los capítulos de Angulo que da la cátedra, con sus palabras ("patita", "señalizador", "falta", "rutina"). Las respuestas marcadas `(R: …)` son las **oficiales** de los finales. Son agregados míos las frases "en criollo", el orden de lectura, las reglas mnemotécnicas y lo que esté marcado como **agregado propio**. Donde la fuente no alcanza para decidir una respuesta hay un **⚠** que dice qué dice la fuente y qué no.

---

> **🧭 Ruta corta (si vas contra reloj)** — núcleo ≈ 1 h 30
>
> - **Leyenda:** 🔴 familia reciclada (se repite casi textual: obligatoria) · 🟠 cayó una o dos veces · ⚪ rareza o pregunta ambigua (leé la respuesta y seguí).
> - **Leé en este orden:** §0 → **§1** (la tabla de los 4 tipos) → **§2** (IF, INTR, INTA, APIC) → **§5** (falta, trampa, aborto y los vectores 0, 2, 14) → **§4** (la cuenta de IRET) → §3 → "Resumen en una página".
> - **"Tu turno" obligatorios (🔴):** todos los de §2 y §5, más 4.A, 4.B y 3.A.
> - **Para sumar las 2 preguntas del bloque alcanza con** saber de memoria el Resumen en una página: son 12 renglones.
> - En el final **no hay ayudamemoria**: todo esto va de memoria.

## 0. Qué te toman: unas 2 preguntas por final, casi todas de definición

El bloque aparece en **19 de los 24 finales** indexados (`#Interrupciones` en 17, `#Excepciones` en 12), con 37 preguntas en total. Agrupadas en familias:

| Familia | Qué te preguntan | Preguntas | Finales | Sección |
|---|---|---|---|---|
| **Bandera IF, enmascarable, NMI** | Qué flag habilita las interrupciones y con qué valor; qué flag habilita las **internas** (ninguna); si la NMI consulta el IF; en qué estado está IF mientras se atiende | 8 | 2023-12 (1er), 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-18, 2025-07-29 | §1, §2 |
| **Señales y rutina** | INTR, INTA, PIC/APIC; cómo se llama el programa que atiende; dónde vive | 8 | 2021-12-09, 2023-12-19, 2024-07-23, 2025-02-10, 2025-02-11, 2025-07-29, sin-fecha, sin-fecha-2 | §2, §3 |
| **Tipos de excepción** | Falta, trampa, aborto; "la que se detecta y se corrige"; a qué instrucción retorna; clasificar la división por cero | 7 | 2021-12-09, 2023-03-07 (×2), 2024-07-30, 2025-02-11, 2025-12-02, sin-fecha-2 | §5 |
| **Vectores y memoria virtual** | Vectores 0, 2 y 14; 2 excepciones de memoria virtual; quién detecta el fallo de página; `INT 0A` → vector 10 | 6 | 2022-05 (×2), 2023-12-19, 2024-12-10, 2025-02-11, sin-fecha-3 | §5 |
| **La cuenta de INT + IRET** | IP (y CS) al volver; qué queda en la pila | 4 | 2023-07, 2023-12 (1er), 2024-12-10, sin-fecha-3 | §4 |
| Cantidad de interrupciones | 256 | 2 | 2022-09, 2023-12 (1er) | §3 |
| La instrucción `INT n` | Qué es, para qué sirve, cómo se escribe | 2 | 2023-12-19, 2026-02-24 | §1, §3 |

**Lectura rápida:** de 37 preguntas, solo 4 llevan una cuenta (y es una suma de dos números en hexa). El resto se contesta con una palabra o una frase. Las tres familias de arriba se llevan 23 de las 37.

> Los ítems de los finales 2024-07-23, 2024-07-30 y 2025-07-29 cuentan para las frecuencias pero **no están resueltos acá**: quedan reservados para los simulacros a ciegas.

---

## 1. La idea y la tabla de los cuatro tipos

**En criollo.** La CPU ejecuta instrucciones una atrás de la otra. Una interrupción o una excepción es un **acontecimiento que la desvía**: deja lo que estaba haciendo, salta a un programita que atiende el acontecimiento y, cuando ese programita termina, vuelve a donde estaba.

Lo que dice la fuente (Angulo 14.1):

- **Interrupciones:** se originan por acontecimientos **externos** (la activación de una patita del procesador) o por la ejecución de una **instrucción específica** para generarlas.
- **Excepciones:** se generan **automáticamente** como consecuencia de un acontecimiento **anormal**, producido y detectado durante la ejecución del programa en curso.

La tabla para memorizar:

| Tipo | Quién la provoca | Por dónde llega | ¿Mira el IF? | Ejemplo |
|---|---|---|---|---|
| **Externa enmascarable** | Un componente de hardware externo (un periférico) | Patita **INTR** | **Sí**: con IF=1 se atiende, con IF=0 se ignora | Un dispositivo pide atención |
| **Externa no enmascarable (NMI)** | Un problema de hardware **serio**: error de paridad de memoria, error del bus | Patita **NMI** (vector 2) | **No**: se atiende siempre | Error de paridad |
| **Interna o de software** | El programa, con la instrucción `INT n` (o `INTO`) | No hay patita: es una instrucción | **No**: `INT n` es no enmascarable | `INT 21` para pedir un servicio del sistema operativo |
| **Excepción** | La propia CPU, al detectar una anomalía | No hay patita | **No**: se atiende siempre | División por cero, fallo de página |

Tres frases de la fuente que se toman tal cual:

- "INTR […] es una interrupción **enmascarable** y su aceptación depende del estado del señalizador IF. Si IF=1 se atiende; si IF=0 no se tiene en cuenta la petición" (14.2.1).
- "NMI: es una interrupción **NO enmascarable** y por lo tanto es **siempre atendida** por la CPU" (14.2.1).
- Las internas "se provocan a través del software. Su desarrollo funcional es igual al que corresponde a una excepción" (14.2.2). Por eso en el final "interrupción interna" y "excepción" se contestan igual: **no las habilita ninguna bandera**.

**`INT n` y `INTO`:** `INT n` salta a la rutina que indique el valor `n` en la tabla. `INTO` salta al vector 4 **solo si** el bit OF (overflow) vale 1. La guía de la cátedra agrega que `INT número` sirve para "convocar los servicios de atención de interrupción provistos por el sistema operativo o […] por la BIOS", y que por ser programadas **no son asíncronas** (el programador sabe dónde ocurren).

### Tu turno 1

<details>
<summary>🔴 <strong>1.A (2023-12 1er llamado, P12)</strong> — ¿Qué es una interrupción enmascarable?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Es la interrupción **externa** que llega por la patita **INTR** y cuya atención **depende del flag IF**: con IF=1 la CPU la atiende; con IF=0 no tiene en cuenta la petición (queda "enmascarada"). Fuente: Angulo 14.2.1.

</details>
</details>

<details>
<summary>🟠 <strong>1.B (2023-12-19, P13)</strong> — ¿Qué sucede con las INT? Tipo, para qué sirven, qué hacen. ¿Qué hace la interrupción INT 0?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

- **Tipo:** interrupción **interna o de software**, **no enmascarable** (no depende de IF). La provoca el programa al ejecutar la instrucción.
- **Para qué sirven:** para llamar a los servicios de atención de interrupción del sistema operativo o de la BIOS indicando solo el número de servicio (guía de la cátedra).
- **Qué hacen:** guardan en la pila los flags y la dirección de retorno (CS e IP) y saltan a la rutina cuya dirección está en la entrada `n` de la tabla de vectores (IDT). Se vuelve con `IRET`.
- **`INT 0`:** llama a la entrada **0** de la tabla, que es la rutina del **error de división**.

⚠ El final está reconstruido de memoria: si la pregunta original decía **`INTO`** (con la letra O), la respuesta es otra: salta al **vector 4** (sobrepasamiento) **solo si OF=1**. La propia tabla 14.2 del capítulo tiene esa errata: en el vector 4 dice "INT 0" donde corresponde `INTO`. Con una frase cubrís las dos: "`INT 0` va al vector 0 (error de división); `INTO` va al vector 4 si OF=1".

</details>
</details>

<details>
<summary>🟠 <strong>1.C (2026-02-24, P15)</strong> — Comando assembler para llamar a la interrupción número 21 en hexadecimal.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`INT 21` (en el DEBUG los números ya son hexadecimales; en un ensamblador se escribe `INT 21h`). Formato de la guía de la cátedra: `INT número`.

</details>
</details>

---

## 2. IF, INTR, INTA y el PIC/APIC

**En criollo.** Un periférico no le habla directo a la CPU. Le avisa a un módulo intermedio (el controlador de interrupciones), que levanta la patita INTR. La CPU mira su flag IF: si está en 1, acepta, contesta "te escuché" y pregunta "¿qué número de vector?".

La secuencia, con los nombres que se toman:

1. El dispositivo externo solicita atención. La señal de **solicitud** es **INTR** (R oficial, sin-fecha-2 A8).
2. La CPU consulta el flag **IF** (*interrupt flag*, bit del registro de estado EFLAGS). **IF=1 habilita** la atención de las enmascarables; **IF=0** las prohíbe.
3. Si acepta, la CPU **responde** con la señal **INTA** (R oficial, sin-fecha A8). En la fuente: "responde con dos ciclos de reconocimiento de interrupción".
4. Durante esos ciclos el componente externo pone el **número de vector** en las 8 líneas de menos peso del bus de datos (D0 a D7). Con 8 bits hay $2^8 = 256$ números posibles.
5. El **módulo que gestiona** esas señales es el **PIC** (controlador de interrupciones programable) o, en el Pentium y sucesores, el **APIC** (controlador de interrupciones programable **avanzado**).

**Quién hace qué (la trampa del V o F):**

| Elemento | Qué es | Qué hace |
|---|---|---|
| **INTR** | Una **señal** (patita de entrada) | **Solicita** la interrupción. No habilita nada |
| **IF** | Un **flag** del registro de estado | **Habilita** (1) o prohíbe (0) la atención de las enmascarables |
| **INTA** | Una **señal** de salida de la CPU | **Responde**: reconoce la interrupción |
| **NMI** | Una **señal** (patita de entrada) | Pide una interrupción que **no** consulta el IF |
| **PIC / APIC** | Un **módulo** | Gestiona las solicitudes de los dispositivos y entrega el número de vector |

**El flag IF:**

- Lo maneja el programador de sistemas con `CLI` (lo pone en 0: "inhabilita interrupciones enmascarables") y `STI` (lo pone en 1). ⚠ El cap. 17 dice "SEI y CLI"; el cap. 7 las nombra `CLI` y `STI`, que es el nombre en x86.
- "La señal IF **no afecta** a la generación de excepciones o interrupciones no mascarables como por ejemplo la interrupción NMI" (Angulo 7).
- **Mientras se atiende una interrupción, IF vale 0:** al atenderla la CPU guarda los flags en la pila y pone a 0 los bits TF e IF, "prohibiendo la aceptación de nuevas interrupciones enmascarables hasta que se complete la que se halla en curso" (14.7 y 14.8). Al volver con `IRET` se recuperan los flags y IF vuelve a 1.

> **Ojo con las dos preguntas parecidas.** "¿Qué valor toma IF para **habilitar** la atención?" → **1**. "¿En qué estado está IF **mientras se atiende** una interrupción?" → **0**.

⚠ **Sobre INTA y PIC:** el capítulo 14 no usa la sigla INTA (dice "ciclos de reconocimiento de interrupción") ni la palabra PIC (solo APIC). Las dos salen de las respuestas oficiales de los finales. El significado de la sigla PIC es **agregado propio**, deducido del nombre que la fuente le da al APIC.

### Tu turno 2

<details>
<summary>🔴 <strong>2.A (2025-02-10, P2)</strong> — V o F, justifique: la señal INTR es la que avisa o habilita la llegada de una interrupción externa hacia la CPU.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**Falso** (R oficial: "eso lo hace el flag IF"). INTR es la señal con la que el dispositivo **solicita** la interrupción; lo que **habilita** que la CPU la atienda es el flag IF en 1.

</details>
</details>

<details>
<summary>🔴 <strong>2.B (2025-02-10, P16)</strong> — ¿Cuál es la bandera que habilita las interrupciones internas?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**Ninguna** (R oficial: "ninguna; son excepciones y siempre se atienden. Poner IF está mal"). IF solo enmascara las **externas** que llegan por INTR.

</details>
</details>

<details>
<summary>🔴 <strong>2.C (2025-02-18, P7)</strong> — Qué flag y en qué estado está cuando se está atendiendo una interrupción.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

El flag **IF**, en **0**. Al atender la interrupción la CPU salva los flags en la pila y pone IF (y TF) en 0 para que no entren nuevas interrupciones enmascarables hasta terminar; `IRET` restaura el valor anterior (Angulo 14.8).

⚠ La pregunta es de memoria y admite la otra lectura ("qué flag permite que se atienda": IF en 1). Si el enunciado dice "mientras se está atendiendo", es 0. Una respuesta que cubre las dos: "IF: tiene que estar en 1 para que se acepte y la CPU lo pone en 0 mientras la atiende".

</details>
</details>

<details>
<summary>🟠 <strong>2.D (2025-02-18, P10)</strong> — Opción múltiple: cuáles se relacionan con "una interrupción que debe ser atendida y es crítico atenderla": Externa / Excepción / NMI / INTR / INT #.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**Externa** y **NMI.** La NMI es una interrupción **externa**, no enmascarable, "siempre atendida por la CPU", resultado de "un problema hardware serio" (14.2.1). No van **INTR** (es la enmascarable: puede no atenderse) ni **INT #** (es de software, la pone el programador).

⚠ **Excepción** es dudosa: la fuente dice que las excepciones también se atienden siempre, pero lo de "problema serio" lo dice solo de la NMI. No hay respuesta oficial. Yo marcaría Externa y NMI.

</details>
</details>

<details>
<summary>🔴 <strong>2.E (sin-fecha, A8)</strong> — Señal de respuesta de la CPU a la solicitud de atención de un dispositivo externo y módulo que gestiona esas señales.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**INTA** y el **APIC** (R oficial).

</details>
</details>

<details>
<summary>🔴 <strong>2.F (sin-fecha-2, A8)</strong> — Señal que indica la solicitud de atención de un dispositivo externo.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**INTR** (R oficial).

</details>
</details>

<details>
<summary>⚪ <strong>2.G (2025-02-11, P6)</strong> — ¿Qué señal se activa en la CPU si un mensaje del programa avisa "conecte el dispositivo a una fuente de alimentación"?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**INTR.** El aviso lo origina un componente de hardware externo a la CPU (la batería) que pide atención: es una interrupción externa, y la señal de solicitud de un dispositivo externo es INTR.

⚠ La fuente no trae este caso y no hay respuesta oficial. Elijo INTR y no NMI porque la NMI queda para "un problema hardware serio, como el error de paridad de la memoria o un error del bus", y acá el equipo sigue funcionando y solo muestra un aviso. Si el enunciado hablara de un corte de energía inminente, la candidata sería NMI.

</details>
</details>

---

## 3. Del número al servicio: 256 vectores, la tabla y la rutina

**En criollo.** Cada interrupción o excepción tiene un **número** (el vector), de 0 a 255. Ese número es el índice de una tabla; en esa posición de la tabla está guardada la **dirección de comienzo** del programita que la atiende.

- **Cantidad:** la tabla tiene **256 entradas** (vectores 0 a 255).
- **Reparto (14.4):** 0 a 19 reservadas por Intel (las excepciones), 20 a 31 reservadas, **32 a 255 a disposición del usuario** (interrupciones externas o `INT n`).
- **El programa que atiende** se llama **subrutina (o rutina) de atención de interrupción** (R oficial). La fuente también dice "rutina de servicio", "manipulador" y "servicio de interrupción"; en inglés, *interrupt handler*. Termina siempre con `IRET`.
- Es un programa del sistema operativo o de la BIOS (o el *driver* del dispositivo) y tiene que estar **residente en memoria** para poder ejecutarse (R oficial, 2021-12-09 P13).

**Cómo se llega del número a la rutina:**

| | Modo real | Modo protegido |
|---|---|---|
| Nombre de la tabla | **Tabla de vectores de interrupción** | **IDT** (tabla de descriptores de interrupciones) |
| Dónde está | Al principio de la memoria: base 0000 0000h | En cualquier lugar; la ubica el registro **IDTR** (base de 32 bits + límite de 16 bits) |
| Qué hay en cada entrada | La dirección de la rutina: **CS e IP** (4 bytes) | Un **descriptor de puerta** (8 bytes): de tarea, de interrupción o de excepción |
| Tamaño máximo | 256 × 4 bytes = **1 KB** | 256 × 8 bytes = **2 KB** |
| Cómo se llega | Entrada número `n` → se cargan CS e IP con lo que hay ahí | Entrada número `n` → la puerta lleva al segmento de código de la rutina |

En modo real, como cada entrada ocupa 4 bytes y la tabla empieza en 0, la entrada del vector $n$ está en la dirección física

$$
\text{dirección de la entrada} = 4 \cdot n
$$

Para `INT 2`: $4\cdot 2 = 8$, o sea los bytes 00008h a 0000Bh. (La fórmula no está escrita en el capítulo: sale de "entradas de 32 bits" y "base 0000 0000H".)

⚠ **Errata del capítulo (14.6):** dice "En Modo Real, la tabla contiene descriptores, que son de 64 bits. En cambio las entradas en Modo Real son de 32 bits". La primera frase se refiere al Modo **Protegido** (lo confirma 14.7: descriptores de 8 bytes).

**De dónde sale el número de vector:**

| Origen | Quién da el número |
|---|---|
| Excepción | Está **predefinido** (división por cero es siempre el 0) |
| NMI | Predefinido: el **2** |
| Externa por INTR | Lo entrega el **dispositivo/APIC** por el bus de datos (D0 a D7) |
| `INT n` | Es el **operando** de la instrucción |

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2022-09, P7 y 2023-12 1er llamado, P3)</strong> — ¿Qué cantidad de interrupciones hay disponibles en el procesador?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**256** (vectores 0 a 255: la tabla tiene 256 entradas). La respuesta del alumno en 2022-09 (256) coincide con la fuente.

</details>
</details>

<details>
<summary>🔴 <strong>3.B (2025-02-10, P4)</strong> — ¿Cómo se denominan los programas que se ejecutan en la CPU cuando se atiende una interrupción?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**Subrutina de atención de interrupción** (R oficial). También: rutina de servicio de interrupción.

</details>
</details>

<details>
<summary>🟠 <strong>3.C (2021-12-09, P13)</strong> — La atención de un dispositivo es posible cuando se ejecuta su driver o controlador…</summary>

<details>
<summary><strong>Respuesta</strong></summary>

"…y ese programa es **residente en memoria**" (R oficial, opción múltiple).

</details>
</details>

<details>
<summary>⚪ <strong>3.D (2023-12-19, P1)</strong> — a) ¿En qué área de almacenamiento se encuentra un interrupt handler cuando la PC está apagada? b) ¿Qué apunta al interrupt handler cuando la PC está prendida?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**b)** La **entrada (vector) de la tabla de vectores de interrupción / IDT** que corresponde a su número: ahí está guardada la dirección de comienzo de la rutina. La respuesta del alumno ("vector de interrupción en la IDT") coincide con la fuente.

**a)** ⚠ La fuente no lo dice en forma directa. Lo que sí dice: los servicios de interrupción los provee "el sistema operativo o […] la BIOS", y para ejecutarse el programa tiene que estar residente en memoria. **Agregado propio:** con la PC apagada la RAM está vacía (es volátil), así que el handler solo puede estar en almacenamiento **no volátil**: la **ROM** (los servicios de la BIOS) o el **disco** (los del sistema operativo y los drivers). Al encender se carga a memoria principal y se arma la tabla de vectores.

</details>
</details>

---

## 4. Qué se apila al atender y qué hace IRET (la única cuenta)

**En criollo.** `INT n` es como un `CALL` que además guarda los flags. `IRET` es como un `RET` que además los recupera. La dirección de retorno que se guarda es la de **la instrucción siguiente** a la `INT`.

Pasos de la CPU al atender (Angulo 14.8):

1. Si hay más de una pendiente, elige la de mayor prioridad.
2. **Salva en la pila** el registro de estado (**flags**), **CS** e **IP**, y pone a 0 los bits TF e IF.
3. Busca el vector en la tabla y carga CS e IP con la dirección de la rutina.
4. La rutina termina con **`IRET`**, que **saca de la pila IP, CS y los flags** "para continuar con lo que antes estaba haciendo la CPU".

**Qué queda en la pila:** el registro de estado (FLAGS), CS e IP de retorno. En modo protegido, si hay cambio de nivel de privilegio, también SS y ESP (14.7). Orden de apilado: flags, CS, IP (el orden es **agregado propio**; la fuente solo los enumera).

**La cuenta.** Para una interrupción de software, la dirección de retorno es la de la instrucción que sigue a la `INT`:

$$
\text{IP}_{\text{retorno}} = \text{IP}_{\text{de la INT}} + \text{tamaño de la instrucción en bytes}
$$

`INT n` ocupa **2 bytes** (código de máquina `CD nn`: `CD` es el código de operación y `nn` el número de vector en hexa). **CS no cambia**: `IRET` lo recupera tal cual estaba. La suma se hace en hexadecimal.

Fuente: para `INT 3` e `INTO` el capítulo dice que "los contenidos guardados de CS y EIP apuntan a la instrucción **siguiente**". Las interrupciones de software se comportan como **trampas** (§5).

### Ejemplo guiado: `0C98:010C CD20 INT 20` (guía de la cátedra)

**Paso 1.** La instrucción está en CS:IP = 0C98:010C y su código de máquina es `CD20`: 2 bytes.

**Paso 2.** Al ejecutarse se apilan los flags, CS = 0C98 e IP de retorno = 010C + 2 = **010E**.

**Paso 3.** El `20` es el número de vector (20h = 32 decimal): se salta a la dirección guardada en la entrada 32 de la tabla, que en modo real está en la dirección 4 × 20h = 80h.

**Paso 4.** `IRET` desapila: se vuelve a **0C98:010E**.

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2023-07, P8)</strong> — Se ejecuta INT 32, el IP apunta a 0500 y la instrucción pesa 2 bytes: ¿a dónde apunta IP al ejecutarse IRET?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

IP = 0500 + 2 = **0502**: la instrucción siguiente a la `INT`. La respuesta del alumno (0502) es correcta.

</details>
</details>

<details>
<summary>🔴 <strong>4.B (sin-fecha-3, P15)</strong> — INT # alojado en 3245:0020 y ocupa 2 bytes: valor de CS e IP luego de la ejecución de IRET.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**CS = 3245**, **IP = 0022** (0020 + 2). `IRET` recupera de la pila el CS original y el IP de la instrucción siguiente.

</details>
</details>

<details>
<summary>🔴 <strong>4.C (2024-12-10, B3, 3 puntos)</strong> — AB55:0103 INT 2 genera el código de máquina CD02. a) ¿Con qué se asocia el número (el 2) en relación con la IDT o tabla de vectores? Inferir el código de INT 3. b) Expresar verbalmente a qué dirección se salta. c) Con la cantidad de bytes del código de máquina, dirección segmentada de la instrucción a la que se retorna luego del IRET.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**a)** El 2 es el **número de vector**: el índice de la **entrada 2** de la tabla de vectores (IDT), que es la de la NMI. En `CD02`, `CD` es el código de operación de `INT` y `02` el número de vector; entonces `INT 3` → **`CD03`**.

**b)** Se salta a la **dirección de comienzo de la rutina de atención** que está guardada en la entrada 2 de la tabla: la CPU toma de ahí los nuevos CS e IP. En modo real esa entrada está en la dirección 4 × 2 = 00008h.

**c)** `CD02` son 2 bytes: se retorna a **AB55:0105** (0103 + 2; CS no cambia).

Agregado propio: existe además una forma corta de `INT 3` de un solo byte (el punto de ruptura de los depuradores); el capítulo lo insinúa al decir que `INT n` con n = 3 "es ligeramente diferente que la instrucción INT 3". Lo que pide el ítem es inferir del patrón: `CD03`.

</details>
</details>

<details>
<summary>🟠 <strong>4.D (2023-12 1er llamado, P4)</strong> — Cuando se llama a una INT, ¿qué queda almacenado en la pila?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

El **registro de estado (flags)** y la **dirección de retorno: CS e IP** de la instrucción siguiente a la `INT` (Angulo 14.8). `IRET` los saca para volver.

</details>
</details>

<details>
<summary>⚪ <strong>4.E (2023-03-07, P8; tag #Pila)</strong> — ¿Cómo se denomina la estructura de datos que se usa para resguardar la dirección de retorno cuando se ejecuta RET o IRET?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

La **pila** (*stack*), apuntada por SS:SP. Es del bloque de CPU y assembler, pero se contesta con lo de esta sección.

</details>
</details>

---

## 5. Excepciones: falta, trampa, aborto y los vectores que se preguntan

**En criollo.** La CPU detecta sola que algo anda mal. Lo que cambia entre los tres tipos es **cuándo** lo detecta y **a dónde vuelve** después.

| Tipo | Cuándo se detecta | A qué instrucción retorna | Frase del final | Ejemplo |
|---|---|---|---|---|
| **Falta** (*fault*) | Al **intentar** ejecutar la instrucción | A la **misma** instrucción que la provocó: se corrige la causa y se **reintenta** | "Se detecta y **se corrige**" | Fallo de página, segmento no presente, división por cero |
| **Trampa** (*trap*) | **Después** de terminar la instrucción | A la instrucción **siguiente** | "Tras la finalización de la instrucción" | `INT 3` (punto de ruptura), `INTO`, interrupciones definidas por el usuario |
| **Aborto** (*abort*) | **Sin poder localizar** la instrucción que lo originó | No se puede retornar con precisión: errores muy graves | "Se detecta sin localizar la instrucción que lo provoca" | Doble falta (vector 8), comprobación de máquina (vector 18) |

Definiciones de la fuente (14.3):

- **Falta:** "se encargan de corregir el error o la falta al intentar ejecutar una instrucción, retornando al lugar donde la CPU la dejó […]. De esta forma la instrucción que la había provocado, se puede realizar". En cada vector de clase falta el capítulo repite: "CS y EIP apuntan a la instrucción que ha generado la excepción".
- **Trampa:** "se generan tras la finalización de la instrucción".
- **Aborto:** "no permiten la localización exacta de la instrucción que la originó. Se suele usar para indicar errores muy graves".

**Los vectores que se preguntan** (tabla 14.2; los que están en negrita son los que hay que saber sí o sí):

| Vector | Qué es | Clase | Lo provoca |
|---|---|---|---|
| **0** | **Error de división** | Falta | `DIV` o `IDIV` con divisor 0, o cociente que no entra en el destino |
| 1 | Depuración (paso a paso) | Falta o trampa | Flag TF |
| **2** | **NMI**: interrupción externa no enmascarable | Interrupción | Patita NMI |
| 3 | Punto de ruptura | Trampa | `INT 3` |
| 4 | Sobrepasamiento (overflow) | Trampa | `INTO` con OF=1 |
| 8 | Doble falta | Aborto | Una excepción mientras se llama a la rutina de otra |
| 10 (0Ah) | TSS no válida | Falta | Conmutación de tareas |
| **11** | **Segmento no presente** | Falta | Bit P=0 en el descriptor |
| 12 | Excepción en la pila | Falta | Límite del segmento de pila o pila no presente |
| **13** | **Protección general** | Falta | Violación de protección: exceso del límite del segmento, escribir en solo lectura, privilegios |
| **14** | **Fallo de página** | Falta | Bit P=0 en la tabla de páginas, privilegio insuficiente, escribir en página de solo lectura |
| 32 a 255 | Definidas por el usuario | Interrupción | INTR o `INT n` |

Regla para ubicar un número: **0 a 31 → excepción** (o reservado; la única interrupción ahí es la NMI, el 2); **32 a 255 → interrupción** externa o `INT n`.

**Excepciones ligadas a la memoria virtual** (Angulo 8 y 9):

- **Fallo de página (vector 14).** Lo **detecta la Unidad de Paginación** cuando la página no está en memoria principal (bit P=0 en la entrada de la tabla de páginas). Lo **resuelve una rutina del sistema operativo**, que trae la página del disco a la RAM, pone P=1 y actualiza la entrada; después la CPU **vuelve a acceder** (por eso es una falta). La **dirección lineal que lo provocó queda guardada en el registro de control CR2**, y la excepción deja un código de error en la pila.
- **Segmento no presente (vector 11).** Lo **detecta la Unidad de Segmentación** cuando el descriptor tiene P=0. Una rutina del sistema operativo trae el segmento, actualiza la tabla de segmentos "y se da curso al acceso".
- **Protección general (vector 13).** Entre muchas causas: "exceso del segmento límite cuando se accede a los segmentos CS, DS, ES, FS o GS" (si es el segmento de pila, vector 12).
- En **modo real** estos vectores (8 a 15) no se usan: "no dispone de los mecanismos de protección y funcionamiento de la memoria virtual" (14.6).

**`XOR BX,BX` + `DIV`:** `XOR` de un registro consigo mismo lo deja en **0**. `DIV` por BX es entonces una división por cero: la CPU genera la **excepción de error de división, vector 0**, de clase **falta**. No hay resultado en AX: se salta a la rutina del vector 0.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2021-12-09, P2)</strong> — Un aborto es un tipo de excepción…</summary>

<details>
<summary><strong>Respuesta</strong></summary>

"…que se detecta **sin localizar la instrucción que lo provoca**" (R oficial, opción múltiple). Coincide con Angulo 14.3.

</details>
</details>

<details>
<summary>🔴 <strong>5.B (2023-03-07, P11)</strong> — Indique a qué instrucción retorna una excepción de tipo Falta.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

A la **misma instrucción que la provocó**: una vez corregida la causa, esa instrucción se vuelve a ejecutar (CS y EIP guardados apuntan a la instrucción que generó la excepción).

</details>
</details>

<details>
<summary>🔴 <strong>5.C (2023-03-07, P15)</strong> — Si decimos que una interrupción puede detectarse y corregirse, ¿a cuál interrupción nos referimos?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

A una **excepción de tipo falta**.

</details>
</details>

<details>
<summary>🔴 <strong>5.D (2022-05, A7 y C6)</strong> — Indique el nombre de 2 excepciones que se relacionan con la gestión de memoria virtual.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**Fallo de página** (vector 14) y **segmento no presente** (vector 11). También vale **protección general** (vector 13).

**La respuesta del alumno ("falta, aborto") está mal**, y así figura corregida en el final: falta y aborto son **tipos** (clases) de excepción, no nombres de excepciones. Piden nombres de la tabla de vectores.

</details>
</details>

<details>
<summary>🔴 <strong>5.E (2023-12-19, P12)</strong> — Vector 14: ¿qué unidad de la CPU lo detecta? ¿De dónde se saca la información para resolverla?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Es el **fallo de página**. Lo detecta la **Unidad de Paginación** (al encontrar P=0 en la entrada de la tabla de páginas).

La información para resolverlo: la **dirección lineal que provocó el fallo queda en el registro CR2** (Angulo 9), y la excepción apila un **código de error**. Con eso la rutina del sistema operativo sabe qué página traer del disco.

⚠ No hay respuesta oficial y la fuente no dice "la información se saca de…" con esas palabras. CR2 es lo más específico que da el capítulo 9; si te acordás de una sola cosa, que sea esa.

</details>
</details>

<details>
<summary>🔴 <strong>5.F (sin-fecha-3, P10)</strong> — Qué significan los vectores de interrupción 0, 2 y 14.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**0:** error de división (excepción, falta). **2:** NMI, interrupción externa no enmascarable. **14:** fallo de página (excepción, falta).

</details>
</details>

<details>
<summary>🔴 <strong>5.G (sin-fecha-2, A9)</strong> — ¿Cómo clasificaría una interrupción producida por una división por cero?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Como una **excepción** (R oficial). Para completar: vector 0, de clase falta.

</details>
</details>

<details>
<summary>🔴 <strong>5.H (2025-02-11, P7)</strong> — ¿Qué ocurre luego de ejecutar XOR BX,BX y DIV AX,BX?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`XOR BX,BX` deja **BX = 0**. La `DIV` divide por cero y la CPU genera una **excepción de error de división (vector 0)**: se interrumpe el programa y se salta a la rutina de atención de ese vector.

</details>
</details>

<details>
<summary>🟠 <strong>5.I (2025-12-02, P5)</strong> — ¿Qué tipo de interrupción es cuando no hay un segmento o una página?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Una **excepción**, de tipo **falta**: segmento no presente (vector 11) o fallo de página (vector 14). El sistema operativo trae el segmento o la página y la instrucción se reintenta.

</details>
</details>

<details>
<summary>🟠 <strong>5.J (2025-02-11, P9)</strong> — Si la instrucción es INT 0A, ¿en qué número de vector se aloja la dirección del servicio que atiende la interrupción? En decimal, e indique si corresponde a una excepción o a una interrupción externa.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

0Ah = **10** en decimal. Corresponde a una **excepción**: el vector 10 es "TSS no válida", y todos los vectores por debajo del 32 están reservados para excepciones (las interrupciones externas y las del usuario van del 32 al 255).

</details>
</details>

<details>
<summary>🟠 <strong>5.K (2024-12-10, A7)</strong> — Durante la traducción de dirección virtual a física la unidad de segmentación detecta que el desplazamiento supera el campo límite del descriptor. ¿Qué ocurre?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Se genera una **excepción** por violación de protección y el acceso no se realiza: es la **excepción de protección general (vector 13)**, cuya primera causa en el capítulo es "exceso del segmento límite cuando se accede a los segmentos CS, DS, ES, FS o GS". Si el segmento es el de pila, es la excepción de pila (vector 12).

⚠ No hay respuesta oficial. El esquema del capítulo 8 solo rotula esa salida como "EXCEPCIÓN / VIOLACIÓN", así que con "se produce una excepción de violación de protección (protección general)" alcanza.

</details>
</details>

---

## Resumen en una página

| Si te preguntan… | Contestás |
|---|---|
| Cantidad de interrupciones | **256** (vectores 0 a 255) |
| Bandera que habilita las interrupciones y con qué valor | **IF = 1** (solo las externas enmascarables, las de INTR) |
| Bandera que habilita las interrupciones **internas** | **Ninguna**: son excepciones, se atienden siempre |
| Estado de IF mientras se atiende una interrupción | **0** |
| ¿La NMI consulta el IF? | **No**: es no enmascarable, se atiende siempre. Vector 2 |
| Señal de solicitud de un dispositivo externo | **INTR** (solicita; no habilita) |
| Señal de respuesta de la CPU | **INTA** |
| Módulo que gestiona las interrupciones | **PIC / APIC** |
| Programa que atiende | **Subrutina (rutina) de atención de interrupción**, residente en memoria, termina con `IRET` |
| Qué apunta a la rutina | La entrada `n` de la **tabla de vectores** (modo real: CS e IP, 4 bytes, dirección 4·n) o de la **IDT** (modo protegido: descriptor de 8 bytes, ubicada por IDTR) |
| Qué queda en la pila | **Flags, CS e IP** de retorno |
| IP tras `IRET` | **IP de la INT + tamaño** (`INT n` = 2 bytes, `CD nn`); **CS igual** |
| Falta | Se detecta y **se corrige**; retorna a la **misma** instrucción |
| Trampa | Se genera **después** de la instrucción; retorna a la **siguiente** |
| Aborto | **No se localiza** la instrucción; error muy grave |
| Vectores | **0** división · **2** NMI · 3 punto de ruptura · 4 `INTO` · **11** segmento no presente · **13** protección general · **14** fallo de página · 32 a 255 usuario |
| 2 excepciones de memoria virtual | **Fallo de página** y **segmento no presente** |
| Quién detecta el fallo de página / dónde queda la dirección | **Unidad de Paginación** / registro **CR2** |
| `XOR BX,BX` + `DIV` | BX=0 → **excepción de división por cero, vector 0** |

## Errores típicos

1. **Contestar "IF" a "¿qué bandera habilita las interrupciones internas?".** Es la trampa más repetida del bloque. La respuesta es "ninguna".
2. **Decir que INTR "habilita".** INTR solicita; IF habilita; INTA responde.
3. **Confundir "valor de IF para habilitar" (1) con "valor de IF mientras se atiende" (0).**
4. **Nombrar tipos cuando piden nombres.** "2 excepciones de memoria virtual" no es "falta y aborto": es "fallo de página y segmento no presente".
5. **Hacer retornar la falta a la instrucción siguiente.** La falta vuelve a la **misma** (se reintenta); la que vuelve a la siguiente es la trampa, y por eso `INT n` + `IRET` da IP + 2.
6. **Sumar en decimal.** 0509 + 2 es 050B, no 0511. Y `INT 0A` es el vector 10, no "0A decimal".
7. **Cambiar CS en la cuenta de `IRET`.** CS vuelve igual; solo se le suma el tamaño al IP.
8. **Decir que la NMI es una excepción o una interrupción interna.** Es **externa** (llega por una patita); lo que la distingue de INTR es que no se puede enmascarar.
9. **Confundir `INT 0` con `INTO`.** Vector 0 (división) contra vector 4 si OF=1.

## Checkpoint

Cinco preguntas **reales**, mezcladas, para hacer con reloj (**8 minutos**, sin mirar nada). Son ítems que ya viste en los "Tu turno": la idea es comprobar al día siguiente que la respuesta sale sola. En el final cada una vale 1 punto y no hay puntaje parcial.

1. ¿Cuál es la bandera que habilita las interrupciones internas? (2025-02-10, P16)
2. `INT #` alojado en `3245:0020` y ocupa 2 bytes: valor de CS e IP luego de la ejecución de `IRET`. (sin-fecha-3, P15)
3. Indique a qué instrucción retorna una excepción de tipo Falta. (2023-03-07, P11)
4. Indique el nombre de 2 excepciones que se relacionan con la gestión de memoria virtual. (2022-05, A7)
5. Señal de respuesta de la CPU a la solicitud de atención de un dispositivo externo y módulo que gestiona esas señales. (sin-fecha, A8)

<details>
<summary><strong>Respuestas y puntaje</strong></summary>

1. Ninguna: son excepciones y se atienden siempre.
2. CS = 3245, IP = 0022.
3. A la misma instrucción que la provocó (se reintenta).
4. Fallo de página y segmento no presente.
5. INTA; el APIC (o PIC).

**Puntaje:** 5 de 5, el bloque está; 4 de 5, repasá la sección de la que fallaste; 3 o menos, releé el Resumen en una página y repetí mañana. Las preguntas del bloque en los finales 2024-07-23, 2024-07-30 y 2025-07-29 quedan para los simulacros.

</details>

---

*Guía generada el 2026-12-10. Fuentes: Angulo cap. 14 (interrupciones y excepciones), cap. 7 (flag IF), cap. 17 (instrucciones `INT`, `INTO`, `IRET`, `CLI`), cap. 8 y 9 (excepciones de segmentación y paginación), guía de la cátedra de los capítulos 7 y 17, Quiroga cap. 7 (flag I), `examenes/INDICE.md` (24 finales; 37 preguntas del bloque, 32 resueltas acá: 31 de los tags `#Interrupciones` y `#Excepciones` más una de `#Pila`) y `estrategia.md`. Las respuestas `(R: …)` son las oficiales de los finales; el resto se contestó con los capítulos de la cátedra, y lo que la fuente no decide está marcado con ⚠.*
