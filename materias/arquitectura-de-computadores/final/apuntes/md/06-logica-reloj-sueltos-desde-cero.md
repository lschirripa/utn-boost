# Lógica digital, reloj y definiciones sueltas desde cero

> Fuentes: `fuentes/clases/u05-u07-logica-reloj/C6.pdf` (Quiroga, cap. 6 "Lógica digital": semisumador, codificador, decodificador, MUX/DEMUX, biestables, contadores), `Preguntas de Circuitos lógicos.pdf` (preguntas de desarrollo resueltas de la Unidad VI), `Ejercicios Resueltos_MUX_DEMUX.pdf`, `Ejercicios Resueltos_ Decodificadores.pdf`, `C7 modificado.pdf` (Quiroga, cap. 7: unidad de control, ciclo de instrucción, §7.4.5 reloj y ciclo de máquina), `C14.pdf` (Quiroga, cap. 14: pipeline, taxonomía de Flynn, predicación y predicción de saltos), `final/examenes/INDICE.md` (24 finales) y `final/estrategia.md`. Cuentas verificadas con Python. Generado 2026-12-10.
>
> **Cómo usarla:** es el bloque de **menor prioridad** del final (caen 1 o 2 preguntas de 16). Leé cada sección, hacé los **Tu turno** en papel sin mirar (el enunciado está en el título desplegable y la respuesta en el desplegable de adentro) y cerrá con el Checkpoint. Tiempo total: ≈ 2 h 30.
>
> **Qué es de la cátedra y qué es mío:** definiciones, tablas de verdad y vocabulario salen de las fuentes de arriba. Son agregados míos las explicaciones "en criollo", los atajos de cuenta (GHz ↔ ns) y los ejemplos numéricos nuevos. Lo que las fuentes bajadas **no** cubren está marcado con ⚠ y dice "agregado propio": full adder, maxitérmino, XNOR, codificador con prioridad, módulo de un contador (están en el cap. 5 de Quiroga o no están en el cap. 6) y todo entrada/salida (no hay fuente bajada).
>
> **Respuestas del INDICE:** `(R: …)` es respuesta oficial; lo que contestó un alumno no tiene garantía. Acá cada ítem está respondido con la fuente de cátedra y, si difiere de lo que puso el alumno, se avisa.

---

> **🧭 Ruta corta (≈ 2 h 30)**
>
> - **Leyenda:** 🔴 familia reciclada (obligatorio) · 🟠 salió una o dos veces · ⚪ definición suelta (leerla una vez).
> - **Orden:** §1 reloj (40 min, es **la** cuenta del bloque) → §2 "qué circuito es" (40 min) → §3 flip-flops y contadores (30 min) → §4 a §6 definiciones (25 min) → Resumen + Checkpoint (15 min).
> - **Si solo tenés 1 hora:** §1 y §2 completas y el "Resumen en una página".
> - **Fuera de esta guía (no se preguntó nunca):** simplificación con álgebra de Boole, mapas de Karnaugh, diseño de circuitos secuenciales, y de entrada/salida y paralelismo todo lo que no sean las definiciones de §5 y §6.
> - En el final **no hay ayudamemoria**: todo va de memoria. Son 3 fórmulas y 2 tablas.
> - Los ítems de los finales 2024-07-23, 2024-07-30 y 2025-07-29 no aparecen en los "Tu turno": quedan para los simulacros a ciegas. Sí están contados en las frecuencias.

## 0. Qué te toman

33 preguntas en los 24 finales indexados (`#LogicaDigital` 16, `#Reloj` 8, `#Pipeline` 4, `#Paralelismo` 3, `#ES` 3, `#UC` 2; algunas llevan dos tags). Agrupadas en familias:

| Familia | Qué te piden | Finales | Frecuencia | Sección |
|---|---|---|---|---|
| 🔴 **Cuenta del reloj** | De los GHz al período en ns; ciclo de máquina de 8 ciclos de reloj; cuánto tarda una instrucción; frecuencia desde el período | 2021-12-09, 2023-12-19, 2024-02-27, 2024-07-23, 2025-12-16, sin-fecha-3 | **6 de 24** | §1 |
| 🔴 **Qué circuito es y qué dimensión tiene** | MUX / DEMUX / decodificador / display de 7 segmentos: nombre, entradas, selección, salidas. Preguntas "de situación" (trenes, supermercado, ascensor) | 2024-02-27, 2024-12-10, 2025-02-18, 2025-07-29 (×2), 2025-12-16 (×2), 2026-02-24 | **8 ítems en 6 finales** | §2 |
| 🟠 Flip-flops | Qué hace el D; qué biestable reemplaza a otro; verdadero o falso del JK | 2022-09, 2023-12-19, 2025-07-29 | 3 | §3 |
| 🟠 Contadores | Contador con biestables T + reloj; módulo de un contador | 2025-12-16, sin-fecha-3 | 2 | §3 |
| 🟠 Sueltos de lógica | Half adder vs full adder; un maxitérmino de 4 variables; compuerta para "dos entradas iguales" | 2023-12 (1er), 2024-12-03, 2025-12-02 | 3 | §4 |
| 🟠 Pipeline | Definición; 2 obstáculos; qué pasa si el salto se cumple; técnica que ejecuta todo "aun cuando depende del predicado" | 2022-05, 2022-09, 2024-07-30, sin-fecha-3 | 4 | §5 |
| ⚪ Paralelismo (Flynn) | Qué quiere decir SIMD; "paralelismo redundante / vectorial" | 2022-05, sin-fecha-3 | 2 | §5 |
| ⚪ Reloj y UC: definiciones | Qué es un hercio; en qué se mide el ciclo de instrucción; quién trata las instrucciones | 2021-12-09, sin-fecha, sin-fecha-2 | 3 | §1 y §6 |
| ⚪ Entrada/salida | Driver residente; sector del disco; velocidad de transferencia | 2021-12-09, 2024-12-10, sin-fecha | 3 | §6 |

**Lectura rápida:** la mitad del bloque son dos cosas: **la cuenta del reloj** (un alumno anotó en 2024-02-27 que la profesora dijo que "entra en todos los finales") y **reconocer un MUX o un DEMUX y decir cuántas líneas tiene**. Tendencia 2025–2026: más lógica digital y más preguntas "de situación".

---

## 1. El reloj: de los GHz a los nanosegundos 🔴

### 1.1 La idea en criollo

La CPU hace una cosa por vez, al ritmo de un metrónomo: el **reloj**. Cada "tic" completo es un **ciclo de reloj**. La **frecuencia** dice cuántos tics entran en un segundo; el **período** dice cuánto dura un tic. Uno es el inverso del otro.

Vocabulario de la cátedra (Quiroga §7.4.5):

- **Ciclo de reloj**, **período de reloj** o **ciclo menor**: el intervalo entre dos pulsos consecutivos de reloj.
- **Hercio (Hz):** unidad de **frecuencia**. 1 Hz = 1 ciclo por segundo.
- **Computadora sincrónica:** la que está controlada por un sistema de reloj.
- **Ciclo de máquina**, **ciclo de la computadora** o **ciclo mayor:** una secuencia repetitiva de señales de tiempo (4, 8 o 16; en la computadora "X" del libro son 8: $t_0$ a $t_7$). En los finales siempre es "un ciclo de máquina de **8** ciclos de reloj".
- En "X" esas 8 señales las genera un **registro de desplazamiento circular** cargado con `10000000`: con cada pulso el único 1 se corre un lugar, así que el registro **vuelve a su estado inicial cada 8 pulsos**, o sea, cada ciclo de máquina.
- **Ciclo de instrucción:** la secuencia búsqueda + ejecución (fetch + execute) de una instrucción. Según la respuesta oficial de un final, **se mide en ciclos de reloj**.

### 1.2 Las tres fórmulas

Período a partir de la frecuencia (y al revés):

$$
T=\frac{1}{f}\qquad\qquad f=\frac{1}{T}
$$

Ciclo de máquina de $N$ ciclos de reloj, e instrucción de $k$ ciclos de máquina:

$$
T_{\text{máquina}}=N\cdot T\qquad\qquad T_{\text{instrucción}}=k\cdot N\cdot T
$$

**El atajo que evita errores de exponentes (agregado propio):** giga es $10^{9}$ y nano es $10^{-9}$, así que **GHz y ns son inversos directos**:

$$
T\,[\text{ns}]=\frac{1}{f\,[\text{GHz}]}\qquad\qquad T\,[\text{ns}]=\frac{1000}{f\,[\text{MHz}]}
$$

Por lo mismo, un reloj de $X$ GHz hace **$X$ ciclos de reloj por nanosegundo**.

### 1.3 Receta

1. Pasá la frecuencia a período: $T=1/f$ (en ns si $f$ está en GHz).
2. Si piden el ciclo de máquina, multiplicá por la cantidad de ciclos de reloj que lo forman (8).
3. Si piden una instrucción, multiplicá además por la cantidad de ciclos de máquina que dura.
4. Mirá **en qué unidad** piden la respuesta (ns o segundos): $1\ \text{ns}=10^{-9}\ \text{s}$.
5. Dejá escrita la fórmula y la unidad: no hay puntaje parcial, pero la unidad equivocada es respuesta mal.

### Ejemplo guiado 1: el del libro (25 MHz)

Quiroga pregunta cuántos ns tarda un ciclo de reloj a 25 MHz.

$$
T=\frac{1}{25\,000\,000\ \text{Hz}}=0{,}04\cdot 10^{-6}\ \text{s}=40\cdot 10^{-9}\ \text{s}=40\ \text{ns}
$$

Con el atajo: $1000/25=40$ ns.

### Ejemplo guiado 2: la pregunta tipo completa (números propios)

*Reloj de 5 GHz, ciclo de máquina de 8 ciclos de reloj. a) Período de reloj. b) Período de un ciclo de máquina. c) Cuánto tarda una instrucción de 3 ciclos de máquina. d) Cuántos ciclos de reloj hay por nanosegundo.*

**Paso 1:** $T=1/5=0{,}2$ ns.

**Paso 2:** ciclo de máquina $=8\cdot 0{,}2=1{,}6$ ns $=1{,}6\cdot 10^{-9}$ s.

**Paso 3:** instrucción $=3\cdot 1{,}6=4{,}8$ ns (son $3\cdot 8=24$ ciclos de reloj).

**Paso 4:** 5 GHz son 5 ciclos por ns.

### Tu turno 1

<details>
<summary>🔴 1.A — 2021-12-09 P18: reloj de 21 GHz, ciclo de máquina de 8 ciclos de clock. Período de un ciclo de máquina.</summary>

<details>
<summary>Respuesta</summary>

$$
T=\frac{1}{21}\ \text{ns}=0{,}0476\ \text{ns}\qquad T_{\text{máquina}}=8\cdot\frac{1}{21}=0{,}3810\ \text{ns}
$$

Coincide con la respuesta oficial `(R: 0,3810 ns)`. Conviene no redondear el período antes de multiplicar: $8\cdot 0{,}0476=0{,}3808$ ya no da la opción correcta.

</details>
</details>

<details>
<summary>🔴 1.B — 2024-02-27 P1: ¿cuántos ciclos de reloj por nanosegundo se hacen con X GHz?</summary>

<details>
<summary>Respuesta</summary>

**X ciclos por nanosegundo.** $X$ GHz $=X\cdot 10^{9}$ ciclos por segundo, y un segundo tiene $10^{9}$ ns. Ejemplo: 3 GHz son 3 ciclos de reloj por ns (cada ciclo dura $1/3=0{,}33$ ns). El enunciado está reconstruido de memoria, sin el número.

</details>
</details>

<details>
<summary>🔴 1.C — 2023-12-19 P14: ciclo de reloj de menos de 1 ns (≈) y ciclo de máquina de 8 unidades de tiempo. ¿Cuánto tarda una instrucción de 2 ciclos de máquina y cuál es la frecuencia?</summary>

<details>
<summary>Respuesta</summary>

El número exacto no quedó en el relato (≈). En general, con período $T$:

$$
T_{\text{instrucción}}=2\cdot 8\cdot T=16\,T\qquad\qquad f=\frac{1}{T}
$$

Con un valor supuesto $T=0{,}5$ ns: la instrucción tarda $16\cdot 0{,}5=8$ ns y la frecuencia es $1/0{,}5=2$ GHz. (El 0,5 es un supuesto mío para tener una cuenta; la receta es la misma con cualquier valor.)

</details>
</details>

<details>
<summary>🔴 1.D — sin-fecha-3 P13: tiempo de ciclo de reloj correspondiente a 0,5 GHz; cuánto tarda en reiniciarse el registro luego de la primera instrucción (≈).</summary>

<details>
<summary>Respuesta</summary>

**Ciclo de reloj:** $T=1/0{,}5=2$ ns.

**Segunda parte** (⚠ enunciado dudoso en el relato): "el registro" es el registro de desplazamiento circular que genera las señales de tiempo $t_0$ a $t_7$ (Quiroga §7.4.5). Vuelve a su estado inicial cada 8 pulsos, o sea cada ciclo de máquina:

$$
T_{\text{máquina}}=8\cdot 2=16\ \text{ns}
$$

Si el enunciado real decía que la instrucción dura $k$ ciclos de máquina, la respuesta es $k\cdot 16$ ns.

</details>
</details>

<details>
<summary>⚪ 1.E — sin-fecha-2 A7: ¿qué es un hercio o Hz?</summary>

<details>
<summary>Respuesta</summary>

Es la unidad de medida de la **frecuencia**: ciclos por segundo (`R` oficial). 1 Hz = 1 ciclo / 1 segundo.

</details>
</details>

<details>
<summary>⚪ 1.F — sin-fecha A7: ¿en qué unidad se mide el ciclo completo de una instrucción?</summary>

<details>
<summary>Respuesta</summary>

En **ciclos de reloj** (`R` oficial). El ciclo de instrucción (fetch + execute) dura una cantidad entera de ciclos de reloj; para pasarlo a tiempo se multiplica por el período.

</details>
</details>

---

## 2. Qué circuito es: MUX, DEMUX, decodificador, codificador y display 🔴

### 2.1 La idea en criollo

Son todos **circuitos combinacionales**: la salida depende **únicamente** de los valores de las entradas en ese momento (no recuerdan nada). La pregunta de final es siempre la misma en dos sabores: "¿cómo se llama el circuito que hace tal cosa?" y "¿cuántas entradas, líneas de selección y salidas tiene?".

La clave: con **$n$ líneas de selección** se eligen **$2^{n}$** caminos.

### 2.2 La tabla

| Circuito | Qué hace (definición de la cátedra) | Entradas | Selección | Salidas |
|---|---|---|---|---|
| **Multiplexor (MUX)** | Encamina la información de **1 de $2^{n}$ líneas de entrada** a **una única salida**. Convierte paralelo a serie. "El MUX envía". | $2^{n}$ de datos | $n$ | 1 |
| **Demultiplexor (DEMUX)** o distribuidor | Encamina la información de **una sola línea de entrada** a **1 de $2^{n}$ líneas de salida**. Convierte serie a paralelo; transfiere bits de una línea de bus a un registro determinado. "El DEMUX recibe". | 1 de datos | $n$ | $2^{n}$ |
| **Decodificador $n\times 2^{n}$** (binario) | Señala en **una** de sus salidas qué combinación binaria hay en la entrada: una sola salida en 1, las demás en 0. Puede tener entrada de habilitación. | $n$ | (las entradas hacen de selección) | $2^{n}$ |
| **Codificador** | Al revés: de señales sueltas a un código. Ejemplo del libro: teclado de 10 teclas a un dígito BCD. | 10 teclas | no tiene | 4 (dígito BCD) |
| **Decodificador BCD a 7 segmentos** | Recibe un dígito **BCD** y genera los 0 y 1 que "dibujan" el número en el display. Una función por segmento: a, b, c, d, e, f, g. | 4 (dígito BCD) | no tiene | 7 |

Tres relaciones que preguntan o sirven para no confundirse:

- Un **DEMUX es un decodificador** en el que la entrada de habilitación lleva el bit a encaminar (por eso "decodificador/demultiplexor").
- Si las líneas no son potencia de 2, se toma la potencia de 2 que alcanza: para 3 entradas hace falta un MUX de 4 ($n=2$); para 100 salidas, un DEMUX de 128 ($n=7$).
- **Bus de varios bits:** hace falta **un MUX (o DEMUX) por cada línea del bus**. Ejemplo del libro: 4 registros de 4 bits vuelcan al bus con 4 multiplexores de 4 entradas y 2 líneas de selección cada uno; las líneas de selección llevan el número del registro.

⚠ **Codificador con prioridad** (agregado propio: no está en el cap. 6 bajado): es un codificador que, si se activan varias entradas a la vez, codifica solo la de mayor prioridad. El codificador del libro supone, "por simplicidad", que no se aprietan dos teclas a la vez.

### 2.3 Cómo leer una pregunta de situación

1. Contá **de cuántos a cuántos**: muchos → uno es **MUX**; uno → muchos es **DEMUX**.
2. Si no hay dato que viaja sino "avisar cuál de las combinaciones se dio", es **decodificador**.
3. Si te hablan de un display o de mostrar un dígito, es **decodificador BCD a 7 segmentos** (4 entradas, 7 salidas).
4. Dimensión: $n$ = cantidad de bits para numerar los caminos ($2^{n}\ge$ caminos).

### Ejemplo guiado 3: función de salida de un DEMUX de 4 salidas

Tabla del DEMUX con selección $C_0$, $C_1$ y dato $D$ (resueltos de cátedra): cada salida es el dato multiplicado por la combinación de selección que la elige.

$$
D_0=\overline{C_0}\cdot\overline{C_1}\cdot D\qquad D_1=\overline{C_0}\cdot C_1\cdot D\qquad D_2=C_0\cdot\overline{C_1}\cdot D\qquad D_3=C_0\cdot C_1\cdot D
$$

Si una lámpara $L$ se prende con las salidas 1 y 3: $L=D_1+D_3=C_1\cdot D\cdot(\overline{C_0}+C_0)=C_1\cdot D$. Ese es todo el álgebra que hace falta en este bloque.

### Tu turno 2

<details>
<summary>🔴 2.A — 2024-12-10 A9: ¿cómo se denomina el bloque de lógica que permite encauzar la información de una única vía de entrada en 2ⁿ líneas de salida?</summary>

<details>
<summary>Respuesta</summary>

**Demultiplexor** (DEMUX), con $n$ entradas de selección. Es casi textual la definición de la cátedra.

</details>
</details>

<details>
<summary>🔴 2.B — 2024-02-27 P2: el ejercicio de los trenes que van de 1 vía a n vías. ¿Qué circuito es?</summary>

<details>
<summary>Respuesta</summary>

De **una** vía a **n** vías es un **demultiplexor** (una entrada, $2^{n}$ salidas; las líneas de selección son la palanca del cambio de vías).

⚠ El alumno que lo reconstruyó lo anotó como "Multiplexor". Con la definición de la cátedra, 1 → n es DEMUX; sería MUX si los trenes vinieran de n vías y salieran por una sola. Como el relato es de memoria, en el examen leé el sentido y contestá según eso.

</details>
</details>

<details>
<summary>🔴 2.C — 2025-12-16 P4: si se debe demultiplexar un bus de 4 bits para almacenar en 8 posibles registros, ¿cuántas salidas de datos y de selección se requieren en cada demux?</summary>

<details>
<summary>Respuesta</summary>

Hace falta un DEMUX por cada línea del bus (4 en total). **Cada uno:** 1 entrada de dato, **8 salidas de datos** (una hacia cada registro) y **3 líneas de selección** ($2^{3}=8$), que llevan el número del registro destino.

Es el esquema del libro (bus asociado a multiplexor-demultiplexor) con 8 registros en lugar de 4.

</details>
</details>

<details>
<summary>🟠 2.D — 2025-12-16 P1: un único display de 7 segmentos identifica el piso del ascensor. ¿Qué código binario usaría para los bits de entrada de este tipo de circuito y cuántas funcionalidades y salidas tiene?</summary>

<details>
<summary>Respuesta</summary>

El circuito es un **decodificador BCD a 7 segmentos**. Código de entrada: **BCD** (BCD 8421 o BCD puro), **4 bits** por dígito. Tiene **7 funciones** (una por segmento: a, b, c, d, e, f, g) y por lo tanto **7 salidas**; un 1 prende el LED del segmento.

Con un único display se muestran los pisos 0 a 9.

</details>
</details>

<details>
<summary>🟠 2.E — 2026-02-24 P12: ¿qué circuito combinacional equivale a un supermercado con una sola caja que atiende 3 colas (prioridad por discapacidad, prioridad por tarjeta y el resto)?</summary>

<details>
<summary>Respuesta</summary>

Varias entradas (3 colas) hacia **una única salida** (la caja), eligiendo cuál pasa: por la definición de la cátedra es un **multiplexor**. Dimensión: MUX de 4 entradas (se usan 3), 2 líneas de selección, 1 salida.

⚠ La fuente no alcanza para cerrar esta respuesta: el enunciado remarca las **prioridades**, que es la idea del *codificador con prioridad* (agregado propio, no está en el cap. 6 bajado), y el final es un relato de memoria sin respuesta oficial. Respuesta sugerida que cubre las dos lecturas: "multiplexor de 3 colas a 1 caja, donde la selección la decide la prioridad (codificador con prioridad)".

</details>
</details>

<details>
<summary>🟠 2.F — 2025-02-18 P4: demux de 3×8 con salidas 0 a 7; en L se juntan las salidas 1, 2 y 3. ¿Cuál es la función de L? (opciones recordadas: A·(B+~C), A·(~B+C), A·(B+C)…)</summary>

<details>
<summary>Respuesta</summary>

Con selección $A\,B\,C$ ($A$ el bit más pesado), las salidas 1, 2 y 3 son las combinaciones 001, 010 y 011:

$$
L=\overline{A}\,\overline{B}\,C+\overline{A}\,B\,\overline{C}+\overline{A}\,B\,C=\overline{A}\cdot(B+C)
$$

(multiplicado por el dato $D$ de entrada, si el enunciado lo incluye). Verificado con la tabla de verdad completa: $\overline{A}(B+C)$ vale 1 exactamente en 1, 2 y 3.

⚠ Ninguna de las tres opciones que recordó el alumno es exactamente esa: lo más probable es que la correcta fuera la que tenía la $A$ **negada** y la barra se haya perdido en el relato. Idea para el examen: las salidas 0 a 3 tienen todas $A=0$, así que la respuesta tiene que empezar con $\overline{A}$; y de 1, 2, 3 solo queda afuera el 0 ($B=0$ y $C=0$), por eso $(B+C)$.

</details>
</details>

---

## 3. Flip-flops (biestables) y contadores 🟠

### 3.1 La idea en criollo

Un **circuito secuencial** tiene memoria: sus salidas dependen de las entradas **y del estado anterior** (tiene lazos de realimentación). El ladrillo es el **biestable** o flip-flop: una celda binaria que **almacena un bit**. Tiene dos salidas: $Q$ (el bit guardado) y su complemento.

En los biestables **sincrónicos** (temporizados) las entradas solo actúan cuando llega el pulso de reloj $Ck$. Así, varios biestables conectados al mismo $Ck$ cambian en el mismo instante.

### 3.2 La tabla de los cuatro

$Q_t$ es lo guardado antes del pulso y $Q_{t+1}$ lo que queda después.

| Biestable | Entradas | Qué hace |
|---|---|---|
| **R-S** | R (reset), S (set) | 00 **mantiene** · S=1 pone un **1** · R=1 pone un **0** · **11 es inválida** (salida indeterminada, X en la tabla) |
| **J-K** | J, K | Igual que el R-S (J hace de set, K de reset: 00 mantiene, 10 pone 1, 01 pone 0), pero con **11 complementa** la salida: no tiene combinación inválida |
| **T** | T | **0 mantiene**, **1 complementa**. Es un J-K con las entradas J y K **iguales** (unidas): "solo recuerda y complementa" |
| **D** | D | La salida **copia la entrada**: $Q_{t+1}=D$. Es un J-K (o un R-S) con las entradas **distintas**: J = D y K = D negada |

De acá salen las tres preguntas que se tomaron:

- **D con entrada en 0** → la salida queda en **0** (con el pulso de reloj).
- **Quién reemplaza al D:** un **J-K** con $J=D$ y $K=\overline{D}$ (o un R-S sincrónico con $S=D$ y $R=\overline{D}$).
- **Verdadero o falso del J-K:** la salida **no** "sigue a J" (eso es el D); **sí** puede sincronizarse por reloj; **sí** admite en sus entradas la combinación que en el R-S es inválida (11, y la usa para complementar); **no** es equivalente al T "sin excepción" (el T es un caso particular del J-K, con J = K; el J-K además puede poner 0 o 1).

### 3.3 Contadores con biestables T

Un **registro** es un conjunto de biestables que retiene información. Un **contador progresivo** es un registro que cuenta eventos en orden ascendente: con $n$ biestables cuenta de $0$ a $2^{n}-1$ y **después vuelve a 0**. El **regresivo** cuenta de $2^{n}-1$ a $0$ y después vuelve a $2^{n}-1$.

El ejemplo del libro: contador de 8 eventos con **3 biestables T**, sincrónico (los tres reciben el mismo $Ck$; $T_0$ siempre vale 1, y los otros se arman con compuertas AND de las salidas anteriores). Cuenta 000, 001, …, 111 y con el octavo pulso vuelve a 000.

**Lo que hay que saber hacer:** cada evento de clock es **un ciclo de reloj**. Entonces el tiempo es (cantidad de pulsos) × (período de §1).

⚠ **Módulo de un contador** (agregado propio: la palabra no aparece en el cap. 6): es la cantidad de estados distintos por los que pasa antes de repetirse. Con $n$ biestables el módulo máximo es $2^{n}$; el contador "de 8 eventos" del libro es de módulo 8.

### Ejemplo guiado 4 (números propios)

*Contador progresivo sincrónico de 3 biestables T, reloj de 4 GHz, cargado con 101. ¿Cuánto tarda en llegar a 000?*

**Paso 1:** período $T=1/4=0{,}25$ ns.

**Paso 2:** secuencia desde 101 (5): 110, 111, 000. Son **3 pulsos** ($8-5=3$).

**Paso 3:** tiempo $=3\cdot 0{,}25=0{,}75$ ns.

### Tu turno 3

<details>
<summary>🟠 3.A — 2022-09 P15: en el flip-flop de tipo D, ¿en qué valor queda la salida si la entrada se coloca en "0"?</summary>

<details>
<summary>Respuesta</summary>

En **0**: en el biestable D la salida copia la entrada ($Q_{t+1}=D$). El complemento queda en 1. El alumno contestó 0 y se lo dieron por bien.

</details>
</details>

<details>
<summary>🟠 3.B — 2023-12-19 P10: ¿qué flip-flop puede reemplazar al flip-flop D por sus entradas? ¿Qué entradas son?</summary>

<details>
<summary>Respuesta</summary>

El **J-K**, con las entradas unificadas de modo que **J = D y K = D negada** (así J y K siempre son distintas: 10 pone un 1 y 01 pone un 0, que es copiar D). El libro también lo arma con un **R-S sincrónico** con $S=D$ y $R=\overline{D}$.

El alumno puso "JK con entradas negadas": va en la dirección correcta pero es impreciso. Lo que se niega es **una** entrada respecto de la otra (K es la negación de J), no las dos.

</details>
</details>

<details>
<summary>🔴 3.C — 2025-12-16 P5: contador sincrónico con 3 biestables T que cuenta eventos de clock de un reloj de 2 GHz. ¿Cuántos nanosegundos tarda en llegar a 0 si se carga 110 (binario)?</summary>

<details>
<summary>Respuesta</summary>

Período: $T=1/2=0{,}5$ ns.

**Contador progresivo** (el que el libro presenta primero): desde 110 (6) pasa a 111 y a 000. Son 2 pulsos:

$$
2\cdot 0{,}5=1\ \text{ns}
$$

⚠ El relato no dice si es progresivo o regresivo. Si fuera **regresivo**, de 110 a 000 hay 6 pulsos: $6\cdot 0{,}5=3$ ns. En el examen, fijate qué dice el enunciado y aclará cuál tomaste.

</details>
</details>

<details>
<summary>🟠 3.D — sin-fecha-3 P1: un contador regresivo debe ser 0 luego de contar 3554 eventos de clock. ¿De cuánto es su módulo?</summary>

<details>
<summary>Respuesta</summary>

**Módulo 3554:** un contador de módulo $M$ pasa por $M$ estados y vuelve al mismo valor cada $M$ eventos, así que para volver a estar en 0 después de 3554 eventos tiene que ser de módulo 3554 (estados 3553 a 0). Necesita **12 biestables**, porque $2^{11}=2048<3554\le 2^{12}=4096$.

⚠ La fuente no alcanza: "módulo" no está definido en el cap. 6 bajado (la definición es agregado propio) y el enunciado es un relato de memoria. Otra lectura posible: si el contador se **carga** con 3554 y cuenta hacia abajo hasta 0, pasa por 3555 estados. Me quedo con 3554 porque sigue la convención del libro (el contador "de 8 eventos" tiene 8 estados, de 7 a 0).

</details>
</details>

---

## 4. Tres sueltos de lógica 🟠

### 4.1 Half adder y full adder

- **Half adder (semisumador):** suma **2 bits** ($a$ y $b$). Dos entradas y dos salidas: **suma** y **acarreo** (Quiroga §6.3).
- ⚠ **Full adder (sumador completo)** (agregado propio: no está en el cap. 6 bajado): suma **3 bits**, los dos operandos más el **acarreo de entrada** que viene de la columna anterior. Tres entradas y dos salidas (suma y acarreo de salida).

**La diferencia en una frase:** el half adder no tiene entrada de acarreo, así que solo sirve para la columna menos significativa; el full adder sí la tiene, y por eso se pueden encadenar para sumar números de varios bits.

### 4.2 Minitérmino y maxitérmino

- **Minitérmino:** el **producto** (AND) de **todas** las variables de la función, cada una negada o sin negar (Quiroga lo usa así en §6.3.4). Una función escrita como suma de minitérminos está en "suma de productos" (forma normal disyuntiva).
- ⚠ **Maxitérmino** (agregado propio: la definición está en el cap. 5, que no está entre las fuentes bajadas): la **suma** (OR) de **todas** las variables, cada una negada o sin negar. Una función escrita como producto de maxitérminos está en "producto de sumas" (forma normal conjuntiva, que el cap. 6 sí nombra).

Ejemplos para 4 variables $A$, $B$, $C$, $D$:

$$
\text{minitérmino: }\ A\cdot\overline{B}\cdot C\cdot\overline{D}\qquad\qquad\text{maxitérmino: }\ A+\overline{B}+C+\overline{D}
$$

Lo que no puede faltar: **las 4 variables, una sola vez cada una**. Si falta una, no es mini ni maxitérmino.

### 4.3 Compuertas para "iguales" y "distintas"

⚠ Agregado propio (el cap. 6 solo nombra la XOR como "disyunción excluyente o suma exclusiva"; las compuertas están en el cap. 5):

- **XOR (OR exclusiva):** salida 1 cuando las dos entradas son **distintas**.
- **XNOR (NOR exclusiva):** salida 1 cuando las dos entradas son **iguales**. Es la que sirve para verificar igualdad.

### Tu turno 4

<details>
<summary>🟠 4.A — 2023-12 (1er llamado) P13: diferencia entre un full adder y un half adder.</summary>

<details>
<summary>Respuesta</summary>

El **half adder** (semisumador) suma 2 bits: 2 entradas, salidas suma y acarreo. El **full adder** (sumador completo) suma 3 bits: los dos operandos y el **acarreo de entrada**; salidas suma y acarreo. La diferencia es la entrada de acarreo. (⚠ La parte del full adder es agregado propio; el cap. 6 bajado solo desarrolla el semisumador.)

</details>
</details>

<details>
<summary>🟠 4.B — 2024-12-03 P14: escriba un maxitérmino cualquiera para una función de 4 variables.</summary>

<details>
<summary>Respuesta</summary>

Cualquier **suma** que tenga las 4 variables, negadas o no. Por ejemplo:

$$
A+B+C+D\qquad\text{o}\qquad A+\overline{B}+C+\overline{D}
$$

Error que la deja mal: escribir un producto ($A\cdot B\cdot C\cdot D$ es un **mini**término) u omitir una variable. (⚠ Definición de maxitérmino: agregado propio, ver §4.2.)

</details>
</details>

<details>
<summary>🟠 4.C — 2025-12-02 P2: nombre de la compuerta que permite verificar que 2 entradas son iguales (en el otro relato: nombrar 2 compuertas según si sus entradas son iguales o distintas).</summary>

<details>
<summary>Respuesta</summary>

**XNOR**: da 1 cuando las dos entradas son iguales. La que da 1 cuando son **distintas** es la **XOR**. Coincide con lo que anotó el alumno. (⚠ Agregado propio, ver §4.3.)

</details>
</details>

---

## 5. Pipeline y paralelismo 🟠 ⚪

### 5.1 Pipeline

**Pipelining** o **segmentación de instrucciones:** la ejecución de una instrucción se divide en **etapas**, cada una a cargo de una unidad física independiente, de modo que se procesan a la vez distintas etapas de distintas instrucciones (Quiroga §14.2). El ejemplo del libro es la línea de embotellado: llenar, tapar, etiquetar. No tiene nada que ver con la segmentación de memoria.

Si además se **duplican** las unidades de cada etapa (varias líneas en paralelo), el diseño es **superescalar**.

**Obstáculos** (lo que frena la secuencia), con el nombre que les da el libro:

1. **Dependencia de datos:** el resultado de una instrucción depende del de la anterior, y hay que terminar la instrucción $n$ para ejecutar la $n+1$. Se resuelve retrasando etapas o reordenando instrucciones (**ejecución fuera de orden**).
2. **Saltos** (condicionales o "inesperados"): recién cuando se ejecuta el salto se sabe por dónde sigue el programa.

**Qué pasa si el salto se cumple:** las instrucciones que ya habían entrado al pipeline detrás del salto **no sirven** y se desechan; la ejecución arranca de nuevo desde la instrucción destino. Eso es la **penalización del salto** (en el ejemplo del libro, la misma secuencia pasa de 10 etapas a 16).

### 5.2 Técnicas para los saltos

| Técnica | Qué hace |
|---|---|
| **Predicción de saltos** (de bifurcación) | Procura predecir qué camino va a tomar el salto condicional. **Estática:** la hace el compilador. **Dinámica:** en ejecución, con una tabla de saltos |
| **Ejecución especulativa** (flujos múltiples) | Ejecuta **todas las trayectorias posibles**, aunque después del salto haya que desechar alguna |
| **Predicación** | "Todas las instrucciones se ejecutan aun cuando dependen del valor de su predicado": las dos ramas se ejecutan en paralelo y el resultado se guarda recién cuando el registro de predicado queda definido. El salto se evita |

Ojo con los nombres: **predicción** (adivinar una rama) no es **predicación** (ejecutar las dos marcadas con un predicado).

### 5.3 Taxonomía de Flynn

| Sigla | Significa | Instrucciones / datos | Nombre que le da la tabla del libro |
|---|---|---|---|
| SISD | Single Instruction Single Data | 1 / 1 | von Neumann (secuencial clásica) |
| **MISD** | Multiple Instruction Single Data | muchas / 1 | **Paralelismo redundante** |
| **SIMD** | Single Instruction Multiple Data | 1 / muchos | **Vectorial** (computadoras vectoriales, arreglos de procesadores) |
| MIMD | Multiple Instruction Multiple Data | muchas / muchos | Memoria compartida o distribuida |

**SIMD:** una sola instrucción (la misma secuencia de instrucciones) opera en simultáneo sobre muchos datos; el caso típico es sumar dos vectores elemento a elemento.

### Tu turno 5

<details>
<summary>🟠 5.A — 2022-05 A5: técnica empleada en el diseño de procesadores, basada en la división de la ejecución de las instrucciones en etapas.</summary>

<details>
<summary>Respuesta</summary>

**Pipeline** (pipelining o segmentación de instrucciones). El alumno contestó pipeline y estuvo bien.

</details>
</details>

<details>
<summary>🟠 5.B — 2022-09 P6: en la técnica de pipeline mencione por lo menos 2 obstáculos que producen demoras en la secuencia.</summary>

<details>
<summary>Respuesta</summary>

**Dependencia de datos** (una instrucción necesita el resultado de la anterior) y **saltos** (condicionales o inesperados, que obligan a desechar lo ya cargado).

⚠ El alumno puso "interrupciones, excepciones" y se lo corrigieron **mal**: no son los obstáculos que nombra la cátedra.

</details>
</details>

<details>
<summary>🟠 5.C — sin-fecha-3 P16: ¿cuál es la técnica que hace que se ejecuten todas las instrucciones aun cuando dependen del valor del predicado?</summary>

<details>
<summary>Respuesta</summary>

La **predicación** (predication). El enunciado es casi la frase literal del libro: "Cuando se aplica la técnica de predicación, todas las instrucciones se ejecutan aún cuando dependen del valor de su predicado". No es "predicción de saltos". (La ejecución especulativa es la idea general de ejecutar todas las trayectorias; la palabra "predicado" apunta a predicación.)

</details>
</details>

<details>
<summary>⚪ 5.D — 2022-05 A6: en la clasificación de arquitecturas paralelas, ¿qué quiere decir SIMD?</summary>

<details>
<summary>Respuesta</summary>

**Single Instruction Multiple Data:** una instrucción, múltiples datos. La misma secuencia de instrucciones se ejecuta en sincronismo sobre distintos flujos de datos (computadoras vectoriales). El alumno la dejó en blanco.

</details>
</details>

<details>
<summary>⚪ 5.E — sin-fecha-3 P2: completar: paralelismo redundante / paralelismo vectorial.</summary>

<details>
<summary>Respuesta</summary>

Según la tabla de la taxonomía de Flynn del libro: **paralelismo redundante = MISD** (muchas instrucciones, un flujo de datos) y **vectorial = SIMD** (una instrucción, muchos datos). El relato no dice qué había que completar exactamente; lo que hay que llevar es ese par.

</details>
</details>

---

## 6. Unidad de control y entrada/salida ⚪

### 6.1 Unidad de control (UC o CU)

La función de la CPU se separa en dos: **tratamiento de instrucciones**, a cargo de la **unidad de control**, sincronizada por el generador de pulsos de reloj; y **operación de los datos**, a cargo de la **ALU** (Quiroga §7.4).

La UC lee la instrucción de memoria, la interpreta y genera las **microoperaciones** para ejecutarla. Siempre está en una de dos fases: **búsqueda (fetch)** o **ejecución (execute)**. La secuencia fetch + execute de una instrucción es el **ciclo de instrucción**, y se mide en ciclos de reloj (§1).

### 6.2 Entrada/salida

⚠ **Sin fuente de cátedra bajada** para esta unidad: solo valen las respuestas oficiales del INDICE.

- **Driver o controlador:** la atención de un dispositivo es posible cuando se ejecuta su driver, y ese programa es **residente en memoria** (`R` oficial).
- **Velocidad de transferencia:** parámetro que indica la cantidad de bits transmitidos por unidad de tiempo por un bus; se mide en **Megabit/s o Gigabit/s** (`R` oficial).
- **Sector** (⚠ agregado propio, sin respuesta oficial): la división del disco magnético que fija la mínima cantidad de bytes que se leen o escriben en un acceso.

### Tu turno 6

<details>
<summary>⚪ 6.A — 2021-12-09 P11: el tratamiento de las instrucciones de un computador es llevado a cabo de forma concreta por…</summary>

<details>
<summary>Respuesta</summary>

La **unidad de control** (UC). `R` oficial, y es la frase del libro: del tratamiento de instrucciones se encarga la unidad de control; de la operación de los datos, la ALU.

</details>
</details>

<details>
<summary>⚪ 6.B — 2021-12-09 P13: la atención de un dispositivo es posible cuando se ejecuta su driver o controlador…</summary>

<details>
<summary>Respuesta</summary>

"…y ese programa es **residente en memoria**" (`R` oficial). ⚠ Sin fuente de cátedra bajada para justificarlo más.

</details>
</details>

<details>
<summary>⚪ 6.C — sin-fecha A9: parámetro que indica la cantidad de bits transmitidos por unidad de tiempo por un bus, y sus unidades.</summary>

<details>
<summary>Respuesta</summary>

**Velocidad de transferencia**; se mide en **Megabit/s o Gigabit/s** (`R` oficial). ⚠ Sin fuente de cátedra bajada.

</details>
</details>

<details>
<summary>⚪ 6.D — 2024-12-10 A4: ¿cómo se denomina la división lógica de un disco magnético que establece la mínima cantidad de bytes que se acceden para leer o escribir?</summary>

<details>
<summary>Respuesta</summary>

⚠ **Sin fuente de cátedra y sin respuesta oficial.** Respuesta probable (agregado propio): **sector**, que es la unidad mínima que el disco lee o escribe. La duda es la palabra "lógica" del enunciado: la unidad mínima que asigna el sistema de archivos (un grupo de sectores) se llama *cluster*. Si hay que jugarse por una, sector; conviene confirmarlo con el material de la unidad de entrada/salida.

</details>
</details>

---

## Resumen en una página

**Reloj** (🔴)

$$
T=\frac{1}{f}\qquad T\,[\text{ns}]=\frac{1}{f\,[\text{GHz}]}\qquad T_{\text{máquina}}=8\cdot T\qquad T_{\text{instrucción}}=k\cdot 8\cdot T
$$

- $X$ GHz = $X$ ciclos de reloj por ns. Hz = unidad de frecuencia = ciclos por segundo.
- Ciclo de reloj = ciclo menor. Ciclo de máquina = ciclo mayor = 8 ciclos de reloj (lo que tarda en reiniciarse el registro circular de tiempos). Ciclo de instrucción = fetch + execute, medido en ciclos de reloj.

**Circuitos combinacionales** (🔴), con $n$ líneas de selección:

| | Entradas de datos | Selección | Salidas |
|---|---|---|---|
| MUX (muchos → uno, "envía") | $2^{n}$ | $n$ | 1 |
| DEMUX (uno → muchos, "recibe") | 1 | $n$ | $2^{n}$ |
| Decodificador $n\times 2^{n}$ | $n$ | | $2^{n}$ (una sola en 1) |
| Decodificador BCD a 7 segmentos | 4 (BCD) | | 7 (funciones a…g) |
| Codificador (teclado a BCD) | 10 | | 4 |

- Bus de $b$ bits: un MUX/DEMUX por línea. Supermercado con prioridades: MUX + prioridad (⚠).

**Biestables** (🟠): R-S (11 inválida) · J-K (11 complementa) · T = J-K con J = K (0 mantiene, 1 complementa) · D = J-K con K = J negada (copia la entrada).

**Contadores:** $n$ biestables T cuentan de 0 a $2^{n}-1$ y vuelven a 0; tiempo = pulsos × período. Módulo = cantidad de estados.

**Sueltos:** half adder suma 2 bits; full adder suma 3 (con acarreo de entrada) · minitérmino = producto de todas las variables; maxitérmino = suma de todas · XNOR = iguales; XOR = distintas.

**Pipeline:** ejecución dividida en etapas. Obstáculos: dependencia de datos y saltos. Salto cumplido: se desecha lo cargado (penalización). Predicción (adivina una rama) · especulativa (ejecuta todas las trayectorias) · **predicación** (todas se ejecutan aun cuando dependen del predicado).

**Flynn:** SISD von Neumann · MISD paralelismo redundante · **SIMD** Single Instruction Multiple Data, vectorial · MIMD.

**UC:** trata las instrucciones (la ALU opera los datos). **E/S:** driver residente en memoria · velocidad de transferencia en Mbit/s o Gbit/s · sector (⚠).

## Errores típicos

1. **Confundir el período de reloj con el ciclo de máquina:** te dan los GHz y piden el ciclo de máquina; falta multiplicar por 8.
2. **Redondear antes de multiplicar:** con 21 GHz, $8/21=0{,}3810$; si redondeás $1/21$ a $0{,}0476$ te da $0{,}3808$.
3. **Contestar en ns cuando piden segundos** (o al revés): $2\ \text{ns}=2\cdot 10^{-9}\ \text{s}$.
4. **MUX por DEMUX:** mirá el sentido. Una entrada a muchas salidas es DEMUX, aunque el enunciado hable de "encauzar" o "encaminar".
5. **Dar la cantidad de líneas en vez de las de selección:** 16 entradas son 4 de selección ($2^{4}=16$), no 16.
6. **Olvidar que en un bus va un circuito por bit:** la pregunta dice "en cada demux".
7. **Decir que el J-K y el T son equivalentes:** el T es un caso particular del J-K.
8. **"Obstáculos del pipeline: interrupciones y excepciones":** está corregido como mal. Son dependencia de datos y saltos.
9. **Predicción por predicación:** si el enunciado dice "predicado", es predicación.
10. **Escribir un maxitérmino como producto**, o con una variable menos.

## Checkpoint

Cinco preguntas reales (son de las de arriba, las de familias más repetidas), para hacer **al día siguiente, con reloj: 10 minutos**, sin mirar. Como en el final, cada una está bien o mal. Objetivo: 4 de 5.

1. (2021-12-09 P18) Reloj de 21 GHz, ciclo de máquina de 8 ciclos de clock: período de un ciclo de máquina.
2. (2025-12-16 P4) Demultiplexar un bus de 4 bits para almacenar en 8 posibles registros: salidas de datos y de selección en cada demux.
3. (2025-12-16 P5) Contador sincrónico con 3 biestables T y reloj de 2 GHz: nanosegundos hasta llegar a 0 si se carga 110.
4. (2023-12-19 P10) ¿Qué flip-flop puede reemplazar al D por sus entradas, y qué entradas son?
5. (2022-09 P6) Dos obstáculos que producen demoras en un pipeline.

<details>
<summary>Respuestas</summary>

1. $8/21=0{,}3810$ ns.
2. 8 salidas de datos y 3 líneas de selección en cada uno de los 4 demux.
3. $T=0{,}5$ ns; progresivo: 2 pulsos, 1 ns (regresivo: 6 pulsos, 3 ns; aclarar cuál se tomó).
4. El J-K, con J = D y K = D negada.
5. Dependencia de datos y saltos.

</details>

---

*Generado el 2026-12-10 con la skill `/guia`. Fuentes: Quiroga caps. 6, 7 y 14 y los resueltos de cátedra de la Unidad VI (carpeta `fuentes/clases/u05-u07-logica-reloj/`), más `final/examenes/INDICE.md` (24 finales, 33 preguntas de este bloque; 28 incluidas en los "Tu turno" y 5 reservadas para simulacro). Entrada/salida no tiene fuente de cátedra bajada: sus respuestas son las oficiales del INDICE o están marcadas con ⚠.*
