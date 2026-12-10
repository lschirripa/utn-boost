# Dimensionamiento de memoria y memoria caché desde cero

> Fuentes: `fuentes/clases/u10-memorias/C9.pdf` (Quiroga, *Arquitectura de computadoras*, cap. 9 "Memorias": §9.3 dimensión, §9.4 SRAM/DRAM y chips, §9.5 jerarquía, §9.6 caché; pp. 210–227 del libro), `fuentes/clases/u10-memorias/Memoria y Clasificacion de Memorias.pdf` (apunte de cátedra, 5 p.: posición, dirección, longitud, capacidad, clasificación, DRAM/SRAM), `fuentes/clases/u05-u07-logica-reloj/C7 modificado.pdf` (solo para la definición de MAR y MDR, que C9 no trae) y `final/examenes/INDICE.md` (24 finales, tags `#DimMemoria` y `#Cache`). Todos los números verificados con Python. Generado 2026-12-10.
>
> **Cómo usarla:** cada sección es una **familia de pregunta de final**: la idea en criollo, la receta, un ejemplo resuelto a la vista y lo que tenés que dejar escrito. Los **Tu turno** son las preguntas reales de los finales: hacelas en papel y **sin mirar**; la corrección está plegada. En el final no hay ayudamemoria ni calculadora que te salve: todo esto va de memoria, y es poco.
>
> **Qué es de la cátedra y qué es mío:** definiciones, organizaciones de caché, políticas y los ejemplos marcados "Quiroga" salen de las fuentes, con su notación (etiqueta / línea / posición o byte; "asociativa de una vía"; "vecindad espacial y temporal"). Son agregados míos: las explicaciones en criollo, las recetas numeradas, los ejemplos marcados "armado", la tabla de decisión del resumen y **la fórmula del tiempo de acceso promedio** (§12), que el capítulo no trae y está marcada con ⚠.
>
> **Sobre las respuestas:** en el índice de finales `(R: …)` es respuesta oficial y `(r. alumno: …)` no tiene garantía. Acá cada ítem está resuelto de nuevo; cuando mi resultado no coincide con el del alumno, o el enunciado reconstruido de memoria es ambiguo, está marcado con ⚠.

---

> **🧭 Ruta corta (≈ 5 h en total; núcleo ≈ 3 h)**
>
> - **Leyenda:** 🔴 familia que cae casi siempre (obligatorio) · 🟠 cae seguido · ⚪ cayó una vez o es extra.
> - **Orden:** §1 (20 min, la tabla de potencias: sin esto no sale nada) → **§2–§3** bits, capacidad y rango en hexa → **§8** partir la dirección en etiqueta / línea / byte → **§9** caché dibujada → **§10–§11** las dos preguntas de "completar" (sustitución y escritura) → §5 chips → §4, §6, §7 y §12 (lectura de 10 min cada una).
> - **"Tu turno" obligatorios (🔴):** 2.A, 2.B · 3.A, 3.B, 3.C, 3.F · 8.A, 8.B, 8.C, 8.D · 10.A, 10.B · 11.B. Después, el **Checkpoint** con reloj.
> - **Si solo tenés 1 hora:** §1, la receta de §3, la receta de §8 y los recuadros "Qué dejar escrito" de §10 y §11. Con eso contestás 2 o 3 de las 16 preguntas.
> - **No están acá** (van a ciegas en el simulacro): los ítems de este bloque de los finales 2024-07-23, 2024-07-30 y 2025-07-29. Y los de "frames = memoria / tamaño de página" son de la guía `04` (paginación).

## 0. Qué te toman

De los 24 finales del índice, `#DimMemoria` aparece en 19 y `#Cache` en 17. Entre los dos suman **2 a 4 de las 16 preguntas** de cada final. Son siempre las mismas familias con otros números:

| # | Familia | Qué te piden | Finales | Prio | Sección |
|---|---|---|---|---|---|
| F1 | **Rango de direcciones en hexa y capacidad de una memoria `m × n`** | "MP de `1M × 8`: rango en hexadecimal", "`64T × 16`: capacidad en TB y rango" | **10** (2022-05, 2022-09, 2023-07, 2023-12, 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-11, sin-fecha-2, sin-fecha-3) | 🔴 | §2, §3 |
| F2 | **Bits para direccionar / líneas del bus / espacio de direcciones** | "¿Cuántos bits para direccionar 8 GB?", "24 líneas: última dirección", "MAR y MDR" | **8** (2022-05, 2023-03-07, 2024-07-30, 2024-12-03, 2025-02-11, 2025-02-18, sin-fecha, sin-fecha-3) | 🔴 | §2, §4 |
| F3 | **Caché directa: bits de etiqueta / línea / byte** | "MP de 1 GB, caché de 256 KB, bloques de 8 bytes, una vía: bits de cada campo" | **7** (2022-05, 2022-09, 2024-02-21, 2025-02-18, 2025-07-29, 2025-12-02, 2026-02-24) | 🔴 | §8 |
| F4 | **Sinónimo "asociativa de una vía" y política de sustitución en directa** | "Mencione una política de sustitución para correspondencia directa" (no hay) | **5** (2023-03-07, 2024-02-27, 2024-07-23, 2025-02-10, 2025-12-02) | 🔴 | §10 |
| F5 | **Caché dibujada: dirección física del dato** | Te dibujan una línea con su etiqueta y un dato resaltado: armar la dirección en hexa (y el tamaño de la MP) | **3** (2024-07-30, 2025-02-10, 2025-02-11) | 🟠 | §9 |
| F6 | **Política de escritura / escritura inmediata** | "¿Qué política se implementó si se escribe a la vez en caché y en RAM?" | **3** (2024-02-21, 2025-02-11, sin-fecha) | 🟠 | §11 |
| F7 | **Cantidad de chips / pastillas** | "¿Cuántas pastillas de `512K × 4` para armar 8 MB?" | **3** (2024-07-23, 2025-02-10, sin-fecha) | 🟠 | §5 |
| F8 | **Capacidad de la caché** | "128 líneas de 32 bytes: tamaño de la caché", "¿es igual a la capacidad de una vía?" | **3** (2025-02-18, 2025-07-29, 2025-12-02) | 🟠 | §8.4 |
| F9 | **Caché de n vías y totalmente asociativa** | "Bits de la etiqueta en una asociativa de n vías", "¿qué identifica la etiqueta en una totalmente asociativa?" | **3** (2023-03-07, 2024-07-23, 2024-07-30) | 🟠 | §8.5, §8.6 |
| F10 | **Tiempo de acceso con % de aciertos** | "¿Cuántos ns tarda con 90 % de acierto?", "4 ns a caché, 200 ns a memoria" | **2** (2023-12, 2026-02-24) | 🟠 | §12 |
| F11 | Conceptos sueltos de caché | Principio para tener muchos aciertos; nombre de la técnica; ¿un registro de CPU direcciona la caché? | 3 (2022-05, 2025-02-11, 2025-12-02) | ⚪ | §7 |
| F12 | DRAM vs SRAM | "¿Qué significa DRAM? Ventaja respecto de la SRAM en capacidad" | 1 (2024-12-10) | ⚪ | §6 |

**Lectura rápida:** una pregunta de F1/F2 cae en casi todos los finales (es una cuenta de potencias de 2), y una de F3/F5 (partir o armar una dirección de caché) en uno de cada dos. F4 y F6 son frases que se contestan en diez segundos **si las sabés de memoria**. No hay puntaje parcial: el resultado tiene que estar bien, con su unidad.

---

## 1. La herramienta: potencias de 2 y prefijos

### 1.1 La idea

Todo este bloque es una sola cuenta: **pasar un tamaño a potencia de 2 y sumar o restar exponentes**. Con $n$ bits se pueden escribir $2^n$ combinaciones distintas; por eso "cuántos bits hacen falta para numerar tantas cosas" es siempre "a qué exponente tengo que elevar el 2".

En esta materia los prefijos son binarios (Quiroga §9.3):

| Prefijo | Vale | En bytes |
|---|---|---|
| **K** (kilo) | $2^{10}$ | 1 KB = 1024 bytes |
| **M** (mega) | $2^{20}$ = K · K | 1 MB = 1024 KB |
| **G** (giga) | $2^{30}$ = K · K · K | 1 GB = 1024 MB |
| **T** (tera) | $2^{40}$ = K · K · K · K | 1 TB = 1024 GB |

Y las potencias chicas, **de memoria**:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $2^n$ | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |

### 1.2 Receta: de un tamaño a su exponente (y vuelta)

1. Separá el **número** del **prefijo**: `256 K` es "256" y "K".
2. Pasá cada parte a potencia de 2 y **sumá los exponentes**: $256\ \text{K} = 2^{8}\cdot 2^{10} = 2^{18}$.
3. Para volver, cortá el exponente en "decenas + resto": $2^{33} = 2^{3}\cdot 2^{30} = 8\ \text{G}$.
4. Dividir es **restar** exponentes: $2^{20}/2^{5} = 2^{15}$. Multiplicar es **sumar**.

| Tamaño | Potencia | | Tamaño | Potencia |
|---|---|---|---|---|
| 64 K | $2^{16}$ | | 1 G | $2^{30}$ |
| 128 K | $2^{17}$ | | 2 G | $2^{31}$ |
| 256 K | $2^{18}$ | | 4 G | $2^{32}$ |
| 1 M | $2^{20}$ | | 8 G | $2^{33}$ |
| 32 M | $2^{25}$ | | 64 T | $2^{46}$ |

### 1.3 Bits y bytes, bits y dígitos hexadecimales

- **1 byte = 8 bits = $2^3$ bits.** Pasar de bits a bytes es restar 3 al exponente; de bytes a bits, sumar 3.
- **1 dígito hexadecimal = 4 bits.** Una dirección de 20 bits se escribe con 5 dígitos hexa; una de 32, con 8.
- Si los bits no son múltiplo de 4, el dígito de más a la izquierda queda "incompleto": con 1 bit vale como mucho `1`, con 2 bits `3`, con 3 bits `7`.

> **Qué dejar escrito:** siempre la potencia y el valor con unidad, por ejemplo `2³ · 2³⁰ = 2³³ → 33 bits`. Si el número va en hexadecimal, escribilo con **todos** sus dígitos (ceros a la izquierda incluidos).

---

## 2. Memoria `m × n`: posiciones, bits de dirección y capacidad (🔴 F1, F2)

### 2.1 La idea

Una memoria es una tabla: **`m` filas** (posiciones, palabras o localizaciones) de **`n` bits** cada una (la longitud de palabra). Se escribe `m × n`; Quiroga la llama matriz `p · q` y el apunte de cátedra la abrevia `1K8` (1 K posiciones de 8 bits).

- Cada posición tiene un número que la identifica: su **dirección** (dirección física), de `0` a `m − 1`.
- Para darle una dirección distinta a cada una de las $2^k$ posiciones hacen falta **$k$ bits**.
- La **capacidad** es el total de bits: posiciones × longitud.

$$
\text{Capacidad (bits)} = m \times n \qquad\qquad \text{Capacidad (bytes)} = \frac{m \times n}{8}
$$

Ejemplos de la cátedra: `1K8` = 1024 posiciones de 8 bits, 10 bits de dirección. `2K4` = 2048 posiciones de 4 bits, 11 bits de dirección.

### 2.2 Receta

1. Pasá `m` a potencia de 2: $m = 2^k$. **$k$ = bits de dirección.**
2. Capacidad en bits: $2^k \cdot n$. En bytes: dividí por 8. Con `n = 8` la capacidad en bytes es directamente `m` (`1M × 8` = 1 MB). Con `n = 16`, el doble; con `n = 32`, cuatro veces.
3. Volvé a prefijo (§1.2) y poné la unidad.

Si en lugar de `m × n` te dan la capacidad "en bytes" (una memoria de 8 GB), se entiende **direccionada al byte**: `m` = cantidad de bytes.

### Ejemplo guiado 1 (armado): memoria de `256K × 16`, variante con otros números de una pregunta de final

**Paso 1.** $m = 256\ \text{K} = 2^{8}\cdot 2^{10} = 2^{18}$ posiciones → **18 bits** de dirección.

**Paso 2.** Capacidad: $2^{18}\cdot 16$ bits $= 2^{22}$ bits. En bytes: $2^{22}/2^{3} = 2^{19}$ bytes.

**Paso 3.** $2^{19} = 2^{9}\cdot 2^{10} = 512\ \text{KB}$. (Atajo: 16 bits son 2 bytes por posición, 256 K × 2 = 512 KB.)

### Tu turno 2

<details>
<summary>🔴 <strong>2.A (2022-05 A2)</strong> — ¿Cuántos bits son significativos para direccionar una memoria de 8 Gigabytes?</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
8\ \text{G} = 2^{3}\cdot 2^{30} = 2^{33}
$$

**Respuesta: 33 bits.** Coincide con la del alumno (corregida como bien) y con la oficial del final sin-fecha B1 b.

</details>

</details>

<details>
<summary>🔴 <strong>2.B (2022-05 B6)</strong> — ¿Cuántas posiciones de memoria ocupa una organización de memoria de 1024 × 8?</summary>

<details>
<summary><strong>Resolución</strong></summary>

En `m × n` el primer número es la cantidad de posiciones: **1024 posiciones (1 K)** de 8 bits cada una. Se direccionan con 10 bits y la capacidad es $1024 \cdot 8$ bits = 1 KB.

⚠ El alumno contestó "1 KB". Numéricamente da lo mismo porque cada posición es de 1 byte, pero lo que se pregunta son **posiciones** (1024), no capacidad. Escribí las dos cosas: "1024 posiciones; capacidad 1 KB".

</details>

</details>

<details>
<summary>🟠 <strong>2.C (2025-02-18 P9)</strong> — Espacio de direcciones de la memoria física de n bits: ¿cómo se representa en potencia de 2?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Con $n$ bits de dirección hay $2^{n}$ direcciones distintas, de `0` a $2^{n}-1$. **Respuesta: $2^n$ posiciones** (bytes, si se direcciona al byte).

</details>

</details>

---

## 3. Rango de direcciones en hexadecimal (🔴 F1: la más tomada)

### 3.1 La idea

Las direcciones van de `0` a `m − 1`. Si $m = 2^k$, la última dirección es $2^k - 1$, que en binario son **$k$ unos**. Y cuatro unos son una `F`.

### 3.2 Receta

1. Sacá $k$ = bits de dirección (§2).
2. Dividí $k$ por 4: el cociente son las `F` y el resto decide el primer dígito (resto 1 → `1`, resto 2 → `3`, resto 3 → `7`).
3. Escribí el rango con la **misma cantidad de dígitos** en los dos extremos: de `000…0` a `…FFF`.

| Bits | Última dirección | | Bits | Última dirección |
|---|---|---|---|---|
| 9 | `1FF` | | 24 | `FFFFFF` |
| 10 | `3FF` | | 30 | `3FFFFFFF` |
| 16 | `FFFF` | | 32 | `FFFFFFFF` |
| 20 | `FFFFF` | | 33 | `1FFFFFFFF` |

**Al revés** (te dan el rango, piden la capacidad): contá los bits de la última dirección → $m = 2^k$ → capacidad = $m \times n$.

### Ejemplo guiado 2 (armado): memoria de 64 KB direccionada al byte

**Paso 1.** $64\ \text{K} = 2^{6}\cdot 2^{10} = 2^{16}$ → 16 bits.

**Paso 2.** $16/4 = 4$ con resto 0 → cuatro `F`.

**Respuesta:** rango `0000`–`FFFF`.

### Ejemplo guiado 3 (armado): memoria de `2G × 8`

**Paso 1.** $2\ \text{G} = 2^{31}$ → 31 bits.

**Paso 2.** $31/4 = 7$ con resto 3 → primer dígito `7` y siete `F`.

**Respuesta:** rango `00000000`–`7FFFFFFF`; capacidad 2 GB.

> **Qué dejar escrito:** las tres cosas, aunque pregunten una: bits de dirección, rango `[00…0 ; …FF]` en hexa y capacidad con unidad.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2022-09 P16)</strong> — Indique el rango de direcciones (en hexadecimal) para acceder a una memoria de 1M × 8.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$1\ \text{M} = 2^{20}$ → 20 bits → 5 dígitos hexa.

**Respuesta:** `[00000 ; FFFFF]`. Coincide con la del alumno (corregida como bien).

</details>

</details>

<details>
<summary>🔴 <strong>3.B (2023-03-07 P3)</strong> — Un CPU envía la dirección de memoria por 24 líneas del bus de direcciones. ¿Cuál es el valor en hexadecimal de la dirección física de la última palabra que se puede acceder?</summary>

<details>
<summary><strong>Resolución</strong></summary>

24 líneas = 24 bits → $2^{24}$ direcciones (16 M). $24/4 = 6$ dígitos, todos `F`.

**Respuesta:** `FFFFFF`.

</details>

</details>

<details>
<summary>🔴 <strong>3.C (2022-05 C5)</strong> — MP de 64T × 16: capacidad de la MP expresada en TB y rango de direcciones en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Capacidad.** 64 T posiciones de 16 bits = 2 bytes cada una: $64\ \text{T}\cdot 2 = 128\ \text{TB}$.

**Rango.** $64\ \text{T} = 2^{6}\cdot 2^{40} = 2^{46}$ → 46 bits. $46/4 = 11$ con resto 2 → primer dígito `3` y once `F`.

**Respuesta:** 128 TB; rango `[000000000000 ; 3FFFFFFFFFFF]` (12 dígitos).

La trampa es contestar "64 TB": eso sería si la palabra fuera de 8 bits.

</details>

</details>

<details>
<summary>🟠 <strong>3.D (2023-07 P14)</strong> — Memoria de 1024K × 8: mayor representación y rango en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

$1024\ \text{K} = 2^{10}\cdot 2^{10} = 2^{20} = 1\ \text{M}$. La memoria es de `1M × 8`: **1 MB** (interpreto "mayor representación" como la capacidad escrita con el prefijo más grande; el enunciado está reconstruido de memoria).

20 bits → **rango `[00000 ; FFFFF]`**. Es la misma memoria que 3.A, escrita distinto.

</details>

</details>

<details>
<summary>🟠 <strong>3.E (sin-fecha-2 B1, 2 puntos)</strong> — La dirección física de la última posición de una memoria es FF FF FF FF. a) Valor de m si es direccionable al octeto (m × 8). b) Rango de direcciones.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** 8 dígitos hexa = 32 bits → $m = 2^{32} = 2^{2}\cdot 2^{30} = 4\ \text{G}$ posiciones (memoria de `4G × 8`, 4 GB).

**b)** `[00000000 ; FFFFFFFF]`, o sea $[0 ;\ 2^{32}-1]$.

Coincide con la respuesta oficial (4G posiciones; $[0,\ 2^{32}-1]$).

</details>

</details>

<details>
<summary>🔴 <strong>3.F (2025-02-11 P11)</strong> — Si el rango de direcciones (hexadecimal) de una memoria de M × 32 es 000–1FF, ¿cuál es la capacidad en bytes?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** `1FF` = `1 1111 1111` = 9 unos → 9 bits → $m = 2^{9} = 512$ posiciones.

**Paso 2.** Cada posición es de 32 bits = 4 bytes: $512 \cdot 4 = 2048$ bytes.

**Respuesta:** 2048 bytes = **2 KB**.

</details>

</details>

**Reservado para el Checkpoint:** 2025-02-10 P10. **Variante sin datos** (final reconstruido de memoria): 2023-12 P10 "resolver el tamaño de una memoria y calcular el rango de direcciones": misma receta.

---

## 4. Líneas del bus de direcciones, MAR y MDR (🔴 F2)

### 4.1 La idea

La dirección viaja de la CPU a la memoria por el **bus de direcciones**: una línea por bit. Entonces "cantidad de líneas del bus de direcciones", "bits de dirección" y "tamaño del MAR" son **el mismo número**.

- **MAR** (*Memory Address Register*, registro de direccionamiento de memoria): guarda la **dirección** de la posición a leer o escribir. Tamaño = bits de dirección = $k$, con $m = 2^k$.
- **MDR** (registro de palabra de memoria): guarda el **contenido** leído o a escribir. Tamaño = longitud de palabra = `n`.
- Líneas de **dirección** = $k$. Líneas de **datos** = `n`.

Para una memoria `m × n`: **MAR con el `m`, MDR con el `n`.**

Dos preguntas parecidas que no son lo mismo:

- "Una CPU genera una dirección de 34 bits: **tamaño potencial** de la memoria" → lo máximo que podría direccionar: $2^{34}$ = 16 G.
- "Bits **significativos** para direccionar una memoria de 8 GB" → los que realmente usa esa memoria: 33.

### Ejemplo guiado 4 (armado): memoria de `16M × 16`

$16\ \text{M} = 2^{24}$ → **MAR de 24 bits**, 24 líneas de dirección. Palabra de 16 bits → **MDR de 16 bits**, 16 líneas de datos. Capacidad: $2^{24}\cdot 16 = 2^{28}$ bits $= 2^{25}$ bytes = 32 MB.

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2024-12-03 P11, usa el dato de P10)</strong> — Una RAM está constituida por 256 K marcos de página con páginas de 4 KBytes. Cantidad de líneas del bus de direcciones para accederla.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Tamaño de la RAM (es la P10, de la guía de paginación): $256\ \text{K}\cdot 4\ \text{K} = 2^{18}\cdot 2^{12} = 2^{30}$ bytes = 1 GB.

**Respuesta: 30 líneas.**

</details>

</details>

<details>
<summary>🟠 <strong>4.B (sin-fecha-3 P7)</strong> — Matriz de memoria G × 32 bits: capacidad en bits y bytes, tamaño del MAR y del MDR y cantidad de líneas.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Leo "G × 32" como `1G × 32` (el enunciado es de memoria).

- **Capacidad en bits:** $2^{30}\cdot 2^{5} = 2^{35}$ bits = 32 Gbit.
- **Capacidad en bytes:** $2^{35}/2^{3} = 2^{32}$ bytes = **4 GB**.
- **MAR:** 30 bits (porque $1\ \text{G} = 2^{30}$ posiciones).
- **MDR:** 32 bits (la longitud de palabra).
- **Líneas:** 30 de dirección y 32 de datos.

El error típico es poner MAR de 32 bits porque "la memoria es de 4 GB": la memoria tiene 1 G **posiciones**; cada dirección trae 4 bytes juntos.

</details>

</details>

<details>
<summary>⚪ <strong>4.C (2025-02-11 P12, sigue a la 3.F)</strong> — Si el bus de direcciones tiene 16 líneas, ¿cuántas se usan para direccionar ese banco (M × 32, rango 000–1FF)? ¿Cuál es el potencial de almacenamiento con bancos de esa dimensión?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Líneas usadas:** el banco tiene 512 = $2^{9}$ posiciones → **9 líneas** (quedan 7 libres, que sirven para elegir el banco).

**Potencial:** con las 16 líneas se direccionan $2^{16}$ = 64 K posiciones de 32 bits = $64\ \text{K}\cdot 4$ bytes = **256 KB**. Dicho de otro modo: las 7 líneas libres seleccionan $2^{7} = 128$ bancos de 2 KB, y $128 \cdot 2\ \text{KB} = 256\ \text{KB}$.

⚠ La fuente de cátedra no fija qué significa "potencial de almacenamiento"; uso el mismo sentido que la respuesta oficial del final sin-fecha B1 a ("tamaño potencial" = todo lo que se puede direccionar con las líneas disponibles).

</details>

</details>

---

## 5. Cantidad de chips o pastillas (🟠 F7)

### 5.1 La idea

Un **módulo de memoria** es una agrupación de chips sobre una placa; a los chips también se los llama cápsulas o **pastillas** (Quiroga §9.4.3). Armar una memoria grande con pastillas chicas es llenar un volumen con ladrillos:

$$
\text{pastillas} = \frac{\text{capacidad total (en bits)}}{\text{capacidad de una pastilla (en bits)}}
$$

Ejemplo de Quiroga: una matriz de `1K × 8` se arma con **4 chips de `256 × 8`**. De las 10 líneas de dirección, las 8 de orden inferior seleccionan la palabra dentro del chip y las 2 de orden superior entran a un decodificador 2 × 4 que habilita uno de los 4 chips. Del mismo modo, un módulo de `4096 × 8` son 4 chips de `1024 × 8`.

### 5.2 Receta

1. Pasá **las dos** capacidades a **bits** y a potencia de 2. Ojo: "8 MB" son bytes (multiplicá por 8, sumá 3 al exponente); `512K × 4` ya está en bits.
2. Restá los exponentes.
3. Volvé a un número con prefijo.

Al revés ("la memoria está en tantas placas de tantos chips, ¿cómo es cada chip?"): chips totales = placas × chips por placa; posiciones de cada chip = posiciones totales / chips.

### Ejemplo guiado 5 (armado): 32 KB con pastillas de `8K × 4`

**Paso 1.** Total: $32\ \text{K}\cdot 8 = 2^{15}\cdot 2^{3} = 2^{18}$ bits. Pastilla: $8\ \text{K}\cdot 4 = 2^{13}\cdot 2^{2} = 2^{15}$ bits.

**Paso 2.** $2^{18}/2^{15} = 2^{3}$.

**Respuesta:** 8 pastillas (4 para llegar a 32 K posiciones, por 2 para completar los 8 bits de ancho).

### Tu turno 5

<details>
<summary>🟠 <strong>5.A (2025-02-10 P13)</strong> — RAM de 8 GB y una matriz de 512 × 4 bits: ¿cuántas pastillas se necesitan?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Con los datos tal cual están en el índice:**

$$
\frac{8\ \text{GB}}{512 \times 4\ \text{bits}} = \frac{2^{33}\cdot 2^{3}\ \text{bits}}{2^{9}\cdot 2^{2}\ \text{bits}} = \frac{2^{36}}{2^{11}} = 2^{25}
$$

**Respuesta:** $2^{25}$ = 32 M pastillas.

⚠ El enunciado está reconstruido de memoria y marcado como dudoso («≈»). Si la pastilla era de `512M × 4`, la cuenta es $2^{36}/2^{31} = 2^{5}$ = **32 pastillas**, que es un número mucho más razonable. La receta es la misma: lo que importa es pasar todo a bits antes de dividir.

</details>

</details>

**Reservado para el Checkpoint:** sin-fecha B1 (chips por placa).

---

## 6. DRAM vs SRAM (⚪ F12, una línea cada una)

| | **SRAM** (*Static RAM*, estática) | **DRAM** (*Dynamic RAM*, dinámica) |
|---|---|---|
| Cómo guarda el bit | En un **biestable** (seis transistores por celda) | Como **carga en un condensador** (capacitor) |
| ¿Refresco? | No: mantiene el dato mientras haya alimentación | **Sí**: la carga se degrada y hay que regenerarla (ciclo de refresco, por hardware) |
| Velocidad | **Más rápida** | Más lenta |
| Capacidad | Menor (la celda ocupa más) | **Mayor** (más densidad de bits en el mismo espacio) |
| Costo por bit | Mayor | **Menor** |
| Dónde se usa | **Caché** | **Memoria principal** |

Las dos son volátiles y de lectura/escritura. La jerarquía, de más rápida y chica a más lenta y grande: **registros → caché → memoria principal (DRAM) → memoria secundaria**.

<details>
<summary>⚪ <strong>6.A (2024-12-10 A3)</strong> — ¿Qué significa DRAM? Ventaja o desventaja respecto de la SRAM en relación con su capacidad de almacenamiento.</summary>

<details>
<summary><strong>Resolución</strong></summary>

DRAM = *Dynamic Random Access Memory*, memoria de acceso aleatorio **dinámica**: guarda cada bit como carga en un condensador y necesita refresco.

Respecto de la capacidad es una **ventaja**: su celda es más simple y ocupa menos espacio, así que tiene mayor densidad y **mayor capacidad** de almacenamiento (y menor costo por bit) que la SRAM. La contracara es que es más lenta.

</details>

</details>

---

## 7. Caché: para qué existe y cómo está hecha (⚪ F11, pero es la base de §8 a §12)

### 7.1 La idea

La memoria principal (DRAM) es grande pero lenta para el procesador. La **caché** es una memoria SRAM chica y muy rápida, puesta **entre el procesador y la memoria principal**, que guarda **copias** de lo que más se usa de la RAM. Cuando el procesador pide una dirección:

- **Acierto:** el dato está en caché y sale de ahí, rápido.
- **Fallo (desacierto, *miss*):** no está; se trae de la memoria principal y de paso se copia a la caché.

¿Por qué funciona? Por el principio de **vecindad** (localidad) que Quiroga llama criterios de **vecindad espacial y temporal**:

- **Espacial:** los programas se ejecutan en pasos secuenciales y las variables se alojan en zonas adyacentes: si se usó una posición, es muy probable que se usen las de al lado. Por eso la caché trae **bloques** enteros y no bytes sueltos.
- **Temporal:** lo que se accedió hace poco es muy probable que se vuelva a acceder enseguida (la variable de un bucle).

El procedimiento con el que el controlador **anticipa las necesidades** de posiciones de memoria del procesador, usando esos criterios, se llama ***caching***.

### 7.2 Las tres partes de una caché

Una caché es un subsistema con tres cosas (Quiroga §9.6):

1. **Memoria de datos:** `p` líneas. Cada **línea** guarda un **bloque** de memoria principal (el tamaño del bloque es el tamaño de la línea). **La capacidad de la caché es el tamaño de esta memoria.**
2. **Memoria de etiquetas** (*tags*): una etiqueta por línea. La etiqueta dice **qué bloque de la RAM** está copiado en esa línea.
3. **Controlador:** captura la dirección física que emite el procesador, la "mapea" y verifica si hay acierto.

Para el procesador la caché es **transparente**: el procesador solo emite direcciones físicas de memoria principal; quien las traduce a "línea y posición" es el controlador.

### Tu turno 7

<details>
<summary>🟠 <strong>7.A (2025-12-02 P3)</strong> — ¿Cuál es el principio para que la caché tenga una alta probabilidad de aciertos?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El principio de **vecindad (localidad) espacial y temporal**: los programas acceden a posiciones cercanas a las recién accedidas (espacial) y vuelven a acceder a lo que usaron hace poco (temporal). Por eso guardar en caché los bloques recientes da una alta probabilidad de acierto.

</details>

</details>

<details>
<summary>⚪ <strong>7.B (2022-05 A8)</strong> — Denominación genérica dada a cualquier técnica que permite mantener la memoria caché actualizada para las necesidades de información del procesador.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Caching.** Quiroga §9.6.2: "el caching es un procedimiento que, gestionado por el controlador, anticipa las necesidades de posiciones de memoria principal".

⚠ Duda de fuente: el mismo capítulo titula "Actualización de caché" a la sección de **políticas de sustitución** (§9.6.3), y hay una pregunta gemela en otro final ("técnica para actualizar la memoria principal desde caché", respuesta oficial: política de escritura). Si la pregunta habla de **qué línea reemplazar**, la respuesta es "política de sustitución o de reemplazo". En el final de 2022-05 quedó en blanco, así que no hay corrección para confirmar.

</details>

</details>

<details>
<summary>⚪ <strong>7.C (2025-02-11 P3)</strong> — ¿Algún registro de la CPU permite direccionar un dato alojado en el sector de datos de la caché? Si es afirmativo indique cuál; si no, por qué.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**No.** Los registros de la CPU arman direcciones de **memoria principal**. La caché no tiene direcciones propias visibles para el procesador: es el **controlador de caché** el que captura la dirección física, la parte en etiqueta / línea / posición y decide si el dato está en la memoria de datos.

⚠ La fuente no trae esta pregunta de forma literal; la respuesta sale de Quiroga §9.6.2.1 ("una dirección física deberá ser traducida o mapeada por el controlador").

</details>

</details>

---

## 8. Partir la dirección: etiqueta / línea / byte (🔴 F3, F8, F9)

### 8.1 La idea

El controlador ve la memoria principal como una fila de **bloques** del mismo tamaño que una línea de caché. Una dirección física es, entonces, "qué bloque" + "qué byte dentro del bloque". La organización de la caché decide **en qué línea puede ir cada bloque**, y eso define cómo se parte la dirección:

| Organización | ¿Dónde puede ir un bloque? | Campos de la dirección |
|---|---|---|
| **Correspondencia directa** = **asociativa de una vía** | En **una única** línea, fijada por la dirección | etiqueta · línea · byte |
| **Asociativa de n vías** (por conjuntos) | En la línea que le toca, en **cualquiera de las n vías** | etiqueta · línea · byte (la línea se cuenta **dentro de una vía**) |
| **Totalmente asociativa** | En **cualquier** línea | etiqueta · byte (no hay campo línea) |

El orden es siempre el mismo: **etiqueta a la izquierda** (bits de orden superior), línea en el medio, **byte o posición a la derecha**.

### 8.2 Receta para correspondencia directa (la que cae siempre)

Datos: tamaño de la MP, tamaño de la caché, tamaño del bloque (= línea).

1. **Dirección:** MP = $2^{a}$ bytes → la dirección tiene **$a$ bits**.
2. **Byte** (posición o palabra): bloque de $2^{b}$ bytes → **$b$ bits**.
3. **Línea:** cantidad de líneas = caché / bloque = $2^{l}$ → **$l$ bits**.
4. **Etiqueta:** lo que sobra: **$a - l - b$ bits**.
5. **Control:** etiqueta + línea + byte = $a$.

$$
\underbrace{\text{etiqueta}}_{a-l-b}\ \Big|\ \underbrace{\text{línea}}_{l}\ \Big|\ \underbrace{\text{byte}}_{b}
$$

Atajo: línea + byte = exponente del tamaño de la caché. Si la caché es de $2^{c}$ bytes, la **etiqueta = $a - c$**.

### Ejemplo guiado 6 (Quiroga §9.6.2.3): MP de 1 MB, caché de 4 K, líneas de 16 bytes

**Paso 1.** $1\ \text{M} = 2^{20}$ → dirección de 20 bits (5 dígitos hexa, que Quiroga escribe `XXYYZ`).

**Paso 2.** Bloque de $16 = 2^{4}$ bytes → **byte: 4 bits** (el dígito `Z`).

**Paso 3.** Líneas: $4\ \text{K}/16 = 2^{12}/2^{4} = 2^{8} = 256$ → **línea: 8 bits** (`YY`).

**Paso 4.** Etiqueta: $20 - 8 - 4$ = **8 bits** (`XX`).

Las direcciones `7B448` y `6C447` tienen la misma línea `44` y distinta etiqueta (`7B` y `6C`): son bloques distintos que **compiten por la misma línea** y no pueden estar en caché a la vez.

### Ejemplo guiado 7 (armado): MP de 64 MB, caché de 64 KB de una vía, bloques de 16 bytes

**Paso 1.** $64\ \text{M} = 2^{26}$ → 26 bits.

**Paso 2.** $16 = 2^{4}$ → byte: 4 bits.

**Paso 3.** $64\ \text{K}/16 = 2^{16}/2^{4} = 2^{12}$ líneas → línea: 12 bits.

**Paso 4.** Etiqueta: $26 - 12 - 4 = 10$ bits.

**Respuesta:** etiqueta 10 · línea 12 · byte 4 (suman 26).

### 8.3 Variantes del mismo enunciado

- **Te dan "dirección de 24 bits"** en lugar del tamaño de la MP: $a = 24$ y la MP es de $2^{24}$ = 16 MB.
- **Te dan una dirección en hexa** (`FF00`): cada dígito son 4 bits → $a = 16$.
- **Te dan "128 líneas de 32 bytes"** en lugar del tamaño de la caché: $l = 7$ y $b = 5$ directo.
- **Te piden la cantidad de líneas:** caché / bloque.

### 8.4 Capacidad de la caché (🟠 F8)

$$
\text{Capacidad de una vía} = \text{líneas} \times \text{bytes por línea} \qquad \text{Capacidad de la caché} = n\ \text{vías} \times \text{capacidad de una vía}
$$

Es el tamaño de la **memoria de datos** (las etiquetas no se cuentan). En correspondencia directa hay una sola vía, así que **la capacidad de la caché es igual a la de la vía**. En una de n vías, la caché es n veces más grande que una vía.

### 8.5 Asociativa de n vías (🟠 F9)

Quiroga §9.6.2.4: es como el mapeo directo, pero **cada línea admite n etiquetas y n matrices de datos**; la caché es n veces más grande y hay menos fracasos. El apareamiento es primero por línea y después por etiqueta (se compara contra las n etiquetas de esa línea).

**Receta:** igual que la directa, pero las líneas se cuentan con el tamaño de **una vía**:

- vías = caché total / tamaño de una vía;
- líneas (por vía) = tamaño de una vía / bloque → $l$ bits;
- etiqueta = $a - l - b$.

### Ejemplo guiado 8 (armado): caché de 64 KB de 4 vías, líneas de 16 bytes, MP de 1 GB

Una vía: $64\ \text{K}/4 = 16\ \text{K} = 2^{14}$ bytes. Líneas por vía: $2^{14}/2^{4} = 2^{10}$ → línea: 10 bits. Byte: 4 bits. Dirección: 30 bits. **Etiqueta: $30 - 10 - 4 = 16$ bits.** (En directa, con la misma caché, la línea tendría 12 bits y la etiqueta 14: cuantas más vías, más larga la etiqueta.)

### 8.6 Totalmente asociativa (🟠 F9)

Un bloque puede ir a cualquier línea, así que no hay campo "línea". La dirección se parte en dos:

$$
\underbrace{\text{etiqueta}}_{a-b}\ \Big|\ \underbrace{\text{posición}}_{b}
$$

**La etiqueta identifica el número de bloque de memoria principal** que está copiado en esa línea (todos los bits de la dirección menos los de posición). Es la mejor organización porque no ata el bloque a un lugar, pero es la más cara: hay que comparar contra todas las etiquetas a la vez (memoria asociativa).

### Ejemplo guiado 9 (armado): totalmente asociativa, MP de 16 MB, líneas de 64 bytes

Dirección: $2^{24}$ → 24 bits. Posición: $64 = 2^{6}$ → 6 bits. **Etiqueta: $24 - 6 = 18$ bits** (la MP tiene $2^{18}$ bloques). El tamaño de la caché no interviene.

**Al revés:** si te dan la etiqueta, la posición es $a$ − etiqueta y la línea tiene $2^{\text{posición}}$ bytes. Con MP de 4 MB (22 bits) y etiqueta de 20 bits: posición = 2 bits → líneas de 4 bytes.

> **Qué dejar escrito:** los bits de cada campo con su nombre y, si hay lugar, el dibujito `etiqueta | línea | byte` con los números. Verificá que sumen los bits de la dirección.

### Tu turno 8

<details>
<summary>🔴 <strong>8.A (2022-05 B7–B9)</strong> — MP de 32 Megabytes asociada a una caché de 128 Kilobytes dividida en bloques de 16 bytes, mapeo de una vía: bits de Etiqueta, Línea y Palabra o Byte.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** $32\ \text{M} = 2^{5}\cdot 2^{20} = 2^{25}$ → dirección de 25 bits.

**Paso 2.** $16 = 2^{4}$ → byte: 4 bits.

**Paso 3.** $128\ \text{K}/16 = 2^{17}/2^{4} = 2^{13}$ líneas → línea: 13 bits.

**Paso 4.** Etiqueta: $25 - 13 - 4 = 8$ bits.

**Respuesta: etiqueta 8 · línea 13 · byte 4.** Coincide con la del alumno.

</details>

</details>

<details>
<summary>🔴 <strong>8.B (2022-09 P12)</strong> — MP de 1 GB asociada a una caché de 256 KB dividida en bloques de 8 bytes, mapeo de una vía o correspondencia directa: bits de Etiqueta / Línea / Palabra o Byte.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Dirección: $2^{30}$ → 30 bits. Byte: $8 = 2^{3}$ → 3 bits. Líneas: $2^{18}/2^{3} = 2^{15}$ → 15 bits. Etiqueta: $30 - 15 - 3 = 12$.

**Respuesta: etiqueta 12 · línea 15 · byte 3.** Coincide con la del alumno (corregida como bien).

</details>

</details>

<details>
<summary>🔴 <strong>8.C (2025-02-18 P1)</strong> — Memoria principal de 2 GB con una caché directa de bloques de 32 bytes y 128 líneas: a) cantidad de bits que puede direccionar la memoria física medida en bytes; b) tamaño de la caché.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** $2\ \text{G} = 2^{31}$ → **31 bits**.

**b)** $128 \cdot 32 = 2^{7}\cdot 2^{5} = 2^{12}$ bytes = **4 KB**.

De yapa, el formato de la dirección: byte 5 · línea 7 · etiqueta $31 - 7 - 5 = 19$.

</details>

</details>

<details>
<summary>🔴 <strong>8.D (2026-02-24 P2)</strong> — Caché directa (1 vía), dirección FF00, 16 líneas × 16 bytes: tamaño de la etiqueta.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`FF00` son 4 dígitos hexa → dirección de 16 bits. Byte: $16 = 2^{4}$ → 4 bits. Línea: $16 = 2^{4}$ → 4 bits. Etiqueta: $16 - 4 - 4 = 8$ bits.

**Respuesta: 8 bits.** Para esa dirección: `FF00` = `1111 1111 | 0000 | 0000` → etiqueta `FF`, línea 0, byte 0.

</details>

</details>

<details>
<summary>🟠 <strong>8.E (2023-03-07 P10)</strong> — Caché de 256 KB asociativa de n vías con 32 bytes por línea; cada vía almacena 32 KB y la MP es de 4 GB. ¿Cuántos bits tendrá la etiqueta?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Vías:** $256\ \text{K}/32\ \text{K} = 8$ vías.

**Líneas por vía:** $32\ \text{K}/32 = 2^{15}/2^{5} = 2^{10}$ → línea: 10 bits.

**Byte:** $32 = 2^{5}$ → 5 bits. **Dirección:** $4\ \text{G} = 2^{32}$ → 32 bits.

**Etiqueta:** $32 - 10 - 5$ = **17 bits**.

La trampa es calcular las líneas con los 256 KB completos (daría 13 bits de línea y etiqueta de 14): las líneas se cuentan en **una** vía.

</details>

</details>

<details>
<summary>⚪ <strong>8.F (Quiroga §9.6, ejercicio propuesto)</strong> — Memoria RAM de 1 M, caché de 16 K y bloques de 8 bytes: cantidad de bloques de la RAM, cantidad de líneas y bits por línea.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Bloques de la RAM: $2^{20}/2^{3} = 2^{17}$ = 131 072. Líneas: $2^{14}/2^{3} = 2^{11}$ = 2048. Bits por línea: $8 \cdot 8 = 64$. La memoria de datos es de `2048 × 64` y, como en ese ejemplo del libro la etiqueta guarda el número de bloque completo, la de etiquetas es de `2048 × 17`.

</details>

</details>

**Reservado para el Checkpoint:** 2025-12-02 P6–P8. **Variantes sin datos:** 2024-02-21 P1 ("buscar el número de línea según el tamaño de la caché, su organización y el tamaño de la MP": pasos 1 a 3 de la receta y leer el campo línea de la dirección) y sin-fecha-3 P11–P12 ("fórmulas de la caché").

---

## 9. Caché dibujada: de la línea y la etiqueta a la dirección física (🟠 F5)

### 9.1 La idea

Es la receta de §8 **al revés**. Te muestran una línea de la memoria de datos con sus bytes numerados (`Dato7 … Dato0`, o columnas `7 … 0`), la etiqueta de esa línea y un dato resaltado. La dirección física de ese dato es **pegar** tres campos en binario:

$$
\text{dirección} = \text{etiqueta}\ \Vert\ \text{n.º de línea}\ \Vert\ \text{posición del dato en la línea}
$$

### 9.2 Receta

1. **Bits de cada campo:** posición = $\log_2$(bytes por línea); línea = $\log_2$(cantidad de líneas); etiqueta = los que te dan.
2. Escribí cada campo **en binario con todos sus bits** (ceros a la izquierda incluidos): la línea 5 de 32 líneas es `00101`, no `101`.
3. **Posición del dato:** es el número de la columna donde está (la columna de la derecha es la 0).
4. Pegá etiqueta + línea + posición.
5. Agrupá de a 4 bits **desde la derecha** y pasá a hexa. Si sobran bits a la izquierda, completá con ceros.
6. Si piden el **tamaño de la MP**: $2^{\text{total de bits}}$ bytes.

### Ejemplo guiado 10 (Quiroga, ejercicio 2): RAM de 1 K, caché de 8 líneas de 8 bytes

Formato (§8.2): dirección de 10 bits; byte 3; línea 3; etiqueta 4. La caché del libro:

| Línea | Etiqueta | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | `1001` | A4 | 54 | 79 | 32 | 45 | 22 | F0 | 56 |
| 1 | `0111` | 14 | 52 | 33 | 8D | B5 | 34 | 45 | 32 |
| 2 | `1001` | 00 | FF | 64 | 31 | 11 | A6 | 33 | 24 |
| 3 | `0011` | 32 | 63 | CC | C3 | FA | 1F | 33 | 53 |
| 4 | `1010` | 76 | 88 | 64 | 46 | 25 | 37 | F3 | FA |
| 5 | `0100` | DC | 14 | 33 | 96 | 8A | 7B | 34 | F0 |
| 6 | `0010` | 15 | 37 | A1 | 85 | AA | B6 | 42 | 13 |
| 7 | `1001` | 77 | 76 | 34 | 90 | 00 | 15 | 61 | 24 |

**Pregunta:** dirección (en hexa) que accede con éxito a la línea 3 y referencia al byte cuyo contenido es `32`.

**Paso 1.** Línea 3 → `011`. Su etiqueta es `0011`.

**Paso 2.** El `32` de la línea 3 está en la columna 7 → posición `111`.

**Paso 3.** Pego: `0011` + `011` + `111` = `0011011111` (10 bits).

**Paso 4.** Agrupo desde la derecha: `00` `1101` `1111` → `0DF`.

**Respuesta: `0DF`** (es la respuesta del libro).

### Ejemplo guiado 11 (armado, con el formato del final): una línea, su etiqueta y un dato

Caché de correspondencia directa de **16 líneas de 8 bytes**. Se muestra la línea 11; su etiqueta, de 8 bits, es `5C`. Hay acierto y el dato leído es `D1`.

| | Dato7 | Dato6 | Dato5 | Dato4 | Dato3 | Dato2 | Dato1 | Dato0 |
|---|---|---|---|---|---|---|---|---|
| Línea 11 | 12 | 9E | 40 | 7B | **D1** | 08 | E3 | 6A |

**a) Dirección física del dato.**

- Etiqueta `5C` = `0101 1100` (8 bits).
- Línea 11 de 16 → 4 bits: `1011`.
- `D1` está en Dato3 → 3 bits: `011`.
- Pego: `01011100` + `1011` + `011` = `010111001011011` (15 bits).
- Desde la derecha: `010` `1110` `0101` `1011` → **`2E5B`**.

**b) Tamaño de la memoria principal.** La dirección tiene $8 + 4 + 3 = 15$ bits → $2^{15}$ bytes = **32 KB**.

> **Qué dejar escrito:** los tres campos en binario separados con barras, la dirección pegada y el hexa. Si el dato resaltado aparece repetido en la tabla (como el `32` del libro, que está en las líneas 0, 1 y 3), fijate **en qué línea** te lo piden.

### 9.3 El camino de ida: ¿hay acierto? ¿qué bloque se reemplaza?

Con la tabla del ejemplo guiado 10, Quiroga (ejercicio 1) lee la dirección `1F2`:

- `1F2` = `0001 1111 0010`; me quedo con los 10 bits de orden inferior: `0111110010`.
- Parto: etiqueta `0111` · línea `110` (6) · byte `010` (2).
- En la línea 6 la etiqueta guardada es `0010`, no `0111` → **fallo**. Se trae el bloque de la RAM y **reemplaza** al que estaba en la línea 6.
- El bloque reemplazado se identifica con etiqueta + línea: `0010` + `110` = `0010110` = **`16`** hexa (bloque 22).

### Tu turno 9

<details>
<summary>🟠 <strong>9.A (Quiroga, ejercicio 1, "pruebe usted con la otra dirección")</strong> — Con la caché de 8 líneas de 8 bytes y RAM de 1 K de la tabla, se lee la dirección 3CD. ¿Hay acierto? ¿Qué bloque de RAM resulta sustituido? (en hexadecimal, o NINGUNO)</summary>

<details>
<summary><strong>Resolución</strong></summary>

`3CD` = `0011 1100 1101` → 10 bits de orden inferior: `1111001101`.

Etiqueta `1111` · línea `001` (1) · byte `101` (5).

En la línea 1 la etiqueta guardada es `0111` ≠ `1111` → **fallo**. Se sustituye el bloque que estaba en la línea 1: `0111` + `001` = `0111001` = **`39`** hexa (bloque 57).

</details>

</details>

<details>
<summary>🟠 <strong>9.B (armado)</strong> — En la caché del ejemplo guiado 11 (16 líneas de 8 bytes, etiqueta de 8 bits), la línea 2 tiene etiqueta F0. Dirección física, en hexadecimal, del dato que está en la posición Dato6.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Etiqueta `F0` = `1111 0000` · línea 2 = `0010` · posición 6 = `110`.

Pego: `111100000010110` (15 bits) → `111` `1000` `0001` `0110` → **`7816`**.

</details>

</details>

**Variantes sin datos** (el dibujo no está en el índice): 2025-02-10 P15 ("dibujo de una caché con un dato resaltado: dirección física en hexa") y 2025-02-11 P1 ("dirección física del dato que corresponde al ASCII 38": se busca en la tabla ASCII qué carácter es el código 38, se ubica ese dato en la caché dibujada y se arma la dirección con la receta; la tabla ASCII es de la guía de códigos).

---

## 10. Sinónimo "asociativa de una vía" y por qué no hay política de sustitución (🔴 F4)

### 10.1 La idea

**Asociativa de una vía = correspondencia directa.** Son dos nombres de la misma organización (Quiroga §9.6.2.3: "mapeo asociativo de una vía o de correspondencia directa").

Cuando hay un fallo y la caché está llena, hay que **sacar** un bloque para poner el nuevo. La regla para elegir a cuál sacar es la **política de sustitución** (o de reemplazo). En correspondencia directa **no hay nada que elegir**: el bloque nuevo solo puede ir a **una** línea, la que indican sus bits de línea, y reemplaza a lo que haya ahí.

Quiroga: "No requiere algoritmo de sustitución, puesto que se conoce el emplazamiento de cada sector en caché".

En las que tienen **más de una vía** (n vías y totalmente asociativa) sí hay candidatos, y el controlador usa una de estas:

| Política | A quién saca |
|---|---|
| **LRU** (*Least Recently Used*) | La de **uso menos reciente**: la que lleva más tiempo sin ser accedida (que no es necesariamente la más antigua) |
| **FIFO** (*First In, First Out*) | La **primera que entró** |
| **Random** (aleatoria) | Cualquiera, al azar: sencilla y rápida, pero puede sacar una recién usada |

> **Qué dejar escrito (la frase completa, porque piden justificar):** "La caché asociativa de una vía también se llama de **correspondencia directa**. **No usa ninguna política de sustitución**: cada bloque de memoria principal tiene una única línea posible, así que se reemplaza siempre el bloque que ocupa esa línea."
>
> La respuesta oficial del 2025-02-10 fue textualmente: "no tiene políticas de sustitución". Contestar "LRU" o "FIFO" está mal.

### Tu turno 10

<details>
<summary>🔴 <strong>10.A (2025-02-10 P14)</strong> — Mencione una política de sustitución para una caché de correspondencia directa.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**No tiene políticas de sustitución** (respuesta oficial). Cada bloque de MP se ubica en una única línea predeterminada por la dirección; ante un fallo se reemplaza lo que haya en esa línea, sin elegir.

</details>

</details>

<details>
<summary>🔴 <strong>10.B (2023-03-07 P13)</strong> — Para una caché asociativa de una vía complete: a) también es denominada …; b) cada bloque de memoria principal se corresponde …; c) a bloques consecutivos de la memoria principal les corresponde …</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** … de **correspondencia directa** (mapeo directo).

**b)** … con **una única línea** de la caché, la que indican los bits de línea de su dirección (por eso dos bloques con la misma línea no pueden estar a la vez).

**c)** … **líneas consecutivas** de la caché.

⚠ a) y b) son textuales del capítulo. c) es deducción mía: el número de bloque es etiqueta + línea, así que al pasar al bloque siguiente se suma 1 al campo línea; al llegar a la última línea se vuelve a la línea 0 con la etiqueta siguiente. La fuente no lo dice con esas palabras.

</details>

</details>

<details>
<summary>🟠 <strong>10.C (2025-12-02 P4)</strong> — ¿Qué método o mecanismo (de sustitución) usarías para una memoria de correspondencia directa?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Ninguno.** En correspondencia directa no hace falta algoritmo de sustitución: el emplazamiento de cada bloque está predeterminado. (El enunciado está reconstruido de memoria; por la familia a la que pertenece, se refiere a la sustitución de líneas.)

</details>

</details>

**Reservado para el Checkpoint:** 2024-02-27 P3.

---

## 11. Políticas de escritura (🟠 F6)

### 11.1 La idea

El procesador **modifica primero la copia que está en caché** (por vecindad temporal, es probable que la vuelva a usar). Entonces la caché y la memoria principal quedan distintas: ¿cuándo se actualiza la memoria principal? Eso lo define la **política de escritura** (Quiroga: "políticas de actualización de la memoria principal").

| Política | Qué hace | A favor | En contra |
|---|---|---|---|
| **Escritura inmediata** (*write through*) | Actualiza **al mismo tiempo** la caché y la memoria principal | Simple y económica; nunca hay incongruencia entre las dos copias | Más lenta: cada escritura paga el tiempo de la MP y ocupa el bus |
| **Escritura obligada** (*write back*; también "diferida" o posescritura) | Escribe solo en caché y marca la línea como **modificada**; la MP se actualiza únicamente cuando es estrictamente necesario | Rápida: una variable puede cambiar muchas veces sin tocar la MP | Hay incongruencia temporal entre caché y MP |

En la escritura obligada, la MP se actualiza: **antes de reemplazar** una línea marcada como modificada, y antes de que el procesador ceda el bus a otro dispositivo (u otro procesador) que pueda leer esa zona.

> **Qué dejar escrito:** nombre genérico: **política de escritura**. Si se escribe a la vez en caché y en MP: **escritura inmediata o *write through***. Poné los dos nombres (castellano e inglés).

### Tu turno 11

<details>
<summary>🟠 <strong>11.A (2024-02-21 P3)</strong> — Definición de escritura inmediata.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Escritura inmediata (*write through*): política de escritura en la que cada modificación se hace **de manera simultánea en la caché y en la memoria principal**, de modo que no se genera incongruencia entre las dos. Es simple y económica, pero reduce el rendimiento por el tiempo de escritura en memoria principal.

</details>

</details>

<details>
<summary>🔴 <strong>11.B (2025-02-11 P2)</strong> — Se lee una línea de la caché y después se modifica un byte de la misma. ¿Qué política de escritura se implementó si el valor se almacena en forma simultánea en la memoria de datos y en la RAM?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Escritura inmediata (*write through*)**: la palabra clave del enunciado es "en forma simultánea".

</details>

</details>

**Reservado para el Checkpoint:** sin-fecha A2.

---

## 12. Tiempo de acceso con % de aciertos (🟠 F10)

### 12.1 La idea

Si el dato está en caché, el acceso cuesta el tiempo de la caché. Si no está, hay que ir a la memoria principal. El **tiempo promedio** es un promedio pesado por la proporción de aciertos.

Quiroga describe dos conexiones, que cambian cuánto cuesta un fallo:

- **En serie (*look-through*, la más usada):** primero se busca en caché y **recién si falla** se accede a la memoria principal. Un fallo cuesta **caché + memoria**.
- **En paralelo (*look-aside*):** la dirección llega a la vez a las dos. Un fallo "no altera el tiempo que de todos modos se iba a tardar": cuesta solo **memoria**.

⚠ **Agregado mío:** el capítulo de la cátedra describe los dos casos pero **no trae la fórmula** del promedio. La que sigue es la cuenta estándar. Llamo $h$ a la proporción de aciertos, $T_C$ al tiempo de la caché y $T_M$ al de la memoria principal:

$$
T_{\text{serie}} = h\cdot T_C + (1-h)\cdot(T_C + T_M)
$$

$$
T_{\text{paralelo}} = h\cdot T_C + (1-h)\cdot T_M
$$

### 12.2 Receta

1. Pasá el porcentaje a proporción: 90 % → $h = 0{,}9$; fallos: $1 - h = 0{,}1$.
2. Costo de un acierto: $T_C$. Costo de un fallo: $T_C + T_M$ (serie) o $T_M$ (paralelo).
3. Promedio = aciertos × costo del acierto + fallos × costo del fallo.
4. **Escribí qué supusiste** ("primero se consulta la caché y, si falla, se accede a la RAM").

### Ejemplo guiado 12 (armado): caché de 2 ns, RAM de 100 ns, 95 % de aciertos

En serie: $0{,}95\cdot 2 + 0{,}05\cdot(2 + 100) = 1{,}9 + 5{,}1 = 7$ ns.

En paralelo: $0{,}95\cdot 2 + 0{,}05\cdot 100 = 1{,}9 + 5 = 6{,}9$ ns.

Fijate que con solo 5 % de fallos el promedio es más del triple del tiempo de la caché: los fallos mandan.

### Tu turno 12

<details>
<summary>🟠 <strong>12.A (2026-02-24 P3)</strong> — Tiempo de acceso si el dato no está en caché y va a RAM (4 ns a caché, 200 ns a memoria).</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es el costo de **un fallo**: primero se consultó la caché (4 ns), no estaba, y se accedió a la RAM (200 ns).

$$
4 + 200 = 204\ \text{ns}
$$

**Respuesta: 204 ns** (conexión en serie). ⚠ Si la caché estuviera conectada en paralelo, el fallo costaría 200 ns. El enunciado es de memoria y la fuente no fija cuál espera la cátedra: escribí la cuenta con el supuesto a la vista.

</details>

</details>

<details>
<summary>🟠 <strong>12.B (2023-12 P5, sin datos en el índice: uso los tiempos de 12.A)</strong> — ¿Cuántos nanosegundos tarda en promedio un acceso con 90 % de aciertos, si la caché tarda 4 ns y la memoria 200 ns?</summary>

<details>
<summary><strong>Resolución</strong></summary>

En serie:

$$
0{,}9\cdot 4 + 0{,}1\cdot(4 + 200) = 3{,}6 + 20{,}4 = 24\ \text{ns}
$$

En paralelo: $0{,}9\cdot 4 + 0{,}1\cdot 200 = 3{,}6 + 20 = 23{,}6$ ns.

**Respuesta: 24 ns** (23,6 ns si el fallo no paga el tiempo de la caché). Los números son armados: el final de 2023-12 solo dice "cálculo de cuántos nanosegundos tarda una memoria caché con 90 % de acierto".

</details>

</details>

---

## Resumen en una página

**Potencias y prefijos.** K = $2^{10}$ · M = $2^{20}$ · G = $2^{30}$ · T = $2^{40}$. 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024 = $2^{0}$ … $2^{10}$. Multiplicar = sumar exponentes; dividir = restar. 1 byte = $2^{3}$ bits. 1 dígito hexa = 4 bits.

**Tabla de decisión:**

| Si te preguntan… | Hacé… |
|---|---|
| Bits para direccionar / líneas del bus / tamaño del MAR | `m` → $2^{k}$; respuesta: $k$ |
| Tamaño del MDR / líneas de datos | El `n` de `m × n` |
| Capacidad de `m × n` | $m\cdot n$ bits; dividido 8, bytes |
| Rango en hexa | $k/4$ letras `F`; resto 1 → `1`, 2 → `3`, 3 → `7` adelante; desde `00…0` |
| Rango dado, capacidad | Contar bits de la última dirección → $m = 2^{k}$ → por `n` |
| "Tamaño potencial" con $k$ bits | $2^{k}$ |
| Cantidad de pastillas | Total en bits / pastilla en bits |
| Etiqueta / línea / byte (directa) | byte = $\log_2$ bloque; línea = $\log_2$ (caché / bloque); etiqueta = el resto |
| Lo mismo en n vías | Líneas con el tamaño de **una vía** |
| Totalmente asociativa | Sin campo línea: etiqueta = dirección − posición; la etiqueta identifica el **bloque de MP** |
| Capacidad de la caché | Líneas × bytes por línea × vías |
| Dirección del dato dibujado | Pegar etiqueta + línea + posición en binario; hexa desde la derecha |
| Tamaño de la MP con la caché dibujada | $2^{\text{etiqueta + línea + posición}}$ |
| Sinónimo de asociativa de una vía | Correspondencia directa |
| Política de sustitución en directa | **Ninguna**: una sola línea posible |
| Políticas de sustitución (n vías, tot. asociativa) | LRU, FIFO, Random |
| Escribe a la vez en caché y MP | Escritura inmediata, *write through* |
| Escribe solo en caché y actualiza después | Escritura obligada (diferida), *write back* |
| Por qué la caché acierta | Vecindad (localidad) espacial y temporal |
| Tiempo promedio | $h\cdot T_C + (1-h)\cdot(T_C + T_M)$ |
| DRAM vs SRAM | DRAM: condensador, refresco, lenta, más capacidad, MP. SRAM: biestable, rápida, cara, caché |

**Formato de la dirección:** `etiqueta | línea | byte`, con la etiqueta a la izquierda.

---

## Errores típicos

1. **Mezclar bits y bytes al contar pastillas.** "8 MB" son bytes; `512K × 4` son bits. Pasá todo a bits antes de dividir.
2. **Olvidarse del ancho de palabra.** `64T × 16` no son 64 TB sino 128 TB. Y el MAR sale del `m`, no de la capacidad en bytes.
3. **Rango con dígitos de menos.** `1M × 8` es `00000`–`FFFFF` (5 dígitos), no `0`–`FFFF`. Contá los bits y dividí por 4.
4. **Cuando los bits no son múltiplo de 4,** poner una `F` de más: 30 bits es `3FFFFFFF`, no `FFFFFFFF`.
5. **Calcular las líneas con el tamaño de la MP.** Líneas = **caché** / bloque. La MP solo da el largo total de la dirección.
6. **En n vías, contar las líneas con la caché completa** en lugar de con una vía.
7. **Poner el campo línea en una totalmente asociativa.** No existe: es etiqueta + posición.
8. **Pegar los campos sin ceros a la izquierda.** La línea 5 de 32 es `00101`. Si te comés ceros, la dirección sale corrida.
9. **Agrupar de a 4 desde la izquierda** al pasar a hexa. Siempre desde la derecha.
10. **Contestar "LRU" o "FIFO"** cuando preguntan la política de sustitución de una caché directa. La respuesta es "ninguna", con el porqué.
11. **Confundir política de sustitución con política de escritura.** Sustitución = a qué línea saco (LRU, FIFO, Random). Escritura = cuándo actualizo la MP (inmediata, obligada).
12. **Confundir "tamaño potencial" con "bits significativos".** 34 bits pueden direccionar 16 G; una memoria de 8 G usa 33.
13. **Respuesta sin unidad.** "33" no alcanza: "33 bits". "4" no alcanza: "4 KB".

---

## Checkpoint (≈ 15 min, con reloj, sin mirar la guía)

Cinco preguntas **reales** de este bloque, con el formato del final: una respuesta corta por pregunta, **todo o nada**. Objetivo: 4 de 5.

**1) (2025-02-10 P10)** Una memoria tiene $2^{32}$ direcciones y cada locación almacena 16 bits. Indique el rango de direcciones en hexadecimal y la capacidad de la RAM.

**2) (sin-fecha B1, 3 puntos)** Una CPU genera una dirección de 34 bits. a) Tamaño potencial de la memoria principal. b) Bits significativos para direccionar una DRAM de 8 Gigabytes. c) Si los 8 Giga están distribuidos en cuatro placas de 8 chips cada una, ¿cómo es la matriz `m × 8` de cada chip y cuál es su capacidad?

**3) (2025-12-02 P6–P8)** Dirección de 24 bits y una caché de 128 líneas de 32 palabras (bytes) cada una. a) Capacidad de la memoria principal. b) Capacidad de la caché. c) Bits de la etiqueta.

**4) (2024-02-27 P3)** Caché asociativa de 1 vía: ¿cuál es el sinónimo y qué algoritmo se usa para el reemplazo de líneas? Justifique.

**5) (sin-fecha A2)** Nombre genérico de la técnica para actualizar la memoria principal desde caché, y denominación particular cuando se escribe en MP al mismo tiempo que en caché.

<details>
<summary><strong>Corrección del Checkpoint</strong></summary>

<details>
<summary><strong>1) Rango y capacidad</strong></summary>

32 bits → 8 dígitos hexa: **`[00000000 ; FFFFFFFF]`**.

Capacidad: $2^{32}$ posiciones de 2 bytes = $2^{33}$ bytes = **8 GB** (64 Gbit). El error típico es contestar 4 GB.

</details>

<details>
<summary><strong>2) Dirección de 34 bits, 8 GB y chips</strong></summary>

**a)** $2^{34} = 2^{4}\cdot 2^{30}$ = **16 Giga** (16 GB).

**b)** $8\ \text{G} = 2^{33}$ → **33 bits**.

**c)** $4 \cdot 8 = 32$ chips. $8\ \text{G}/32 = 2^{33}/2^{5} = 2^{28} = 256\ \text{M}$ posiciones por chip → matriz de **`256M × 8`**, capacidad **256 MB**.

Las tres coinciden con las respuestas oficiales (16 Giga; 33; `256M×8`, 256 MB).

</details>

<details>
<summary><strong>3) Dirección de 24 bits, 128 líneas de 32 bytes</strong></summary>

**a)** $2^{24} = 2^{4}\cdot 2^{20}$ = **16 MB**.

**b)** $128 \cdot 32 = 2^{7}\cdot 2^{5} = 2^{12}$ bytes = **4 KB**.

**c)** Byte: 5 bits. Línea: 7 bits. Etiqueta: $24 - 7 - 5$ = **12 bits**.

(El enunciado es de memoria y no dice la organización: se resuelve como correspondencia directa, que es la que se toma. Si fuera totalmente asociativa, la etiqueta sería $24 - 5 = 19$.)

</details>

<details>
<summary><strong>4) Sinónimo y algoritmo de reemplazo</strong></summary>

Sinónimo: **correspondencia directa**. Algoritmo de reemplazo: **ninguno**, porque cada bloque de memoria principal tiene una única línea posible en la caché (la que indican los bits de línea de la dirección); ante un fallo se sustituye directamente el bloque que ocupa esa línea.

</details>

<details>
<summary><strong>5) Técnica de actualización de la MP</strong></summary>

Nombre genérico: **política de escritura**. Cuando se escribe en MP al mismo tiempo que en caché: **escritura inmediata o *write through***. Coincide con la respuesta oficial.

</details>

**Puntaje:** 5 = el bloque está cerrado. 4 = repasá la familia que fallaste. 3 o menos = rehacé los "Tu turno" 🔴 de la ruta corta antes del simulacro.

</details>

---

*Guía generada el 2026-12-10. Fuentes: Quiroga, "Arquitectura de computadoras", cap. 9 "Memorias" (`C9.pdf`, §9.3 a §9.6); apunte de cátedra "Memoria y clasificación de memorias" (2020); Quiroga cap. 7 modificado (solo la definición de MAR y MDR); `final/examenes/INDICE.md` (24 finales). Ítems de final resueltos: 29 en los "Tu turno" y 5 en el Checkpoint. No se usaron los ítems de los finales 2024-07-23, 2024-07-30 y 2025-07-29 (reservados para simulacro). Agregados propios declarados: recetas, ejemplos "armados" y la fórmula del tiempo de acceso promedio.*
