# Números y representación desde cero

> Fuentes: `fuentes/clases/u02-u04-numeros/` → PPT "Sistemas de Notación Posicional (SNNP)" clases 1 y 2 (bases, conversiones, complementos), `C3.pdf` (Quiroga cap. 3: códigos, enteros con y sin signo, punto flotante exceso 127), `C4.pdf` (Quiroga cap. 4: suma de la ALU y flags S, Z, V, C), `Script-U3-2013.pdf` (rangos, BCD, big/little endian), `Tipos de datos fundamentales y órdenes de magnitud.pdf` y `Little endian vs Big Endian - FORMATO INTEL.pdf` (leídos con visión). Evidencia: `final/examenes/INDICE.md` (24 finales) y `final/estrategia.md`. Todos los números verificados con Python (`struct` para IEEE 754). Generado 2026-12-10.
>
> **Cómo usarla:** es una **receta por familia de pregunta**, no un resumen del libro. Leé cada sección (criollo → receta → ejemplo guiado → qué dejar escrito) y después hacé los **Tu turno** en papel, sin mirar: la corrección está plegada. En el final **no hay ayudamemoria**: todo lo marcado 🧠 va de memoria. Tiempo total: ≈ 6 h.
>
> **Qué es de la cátedra y qué es mío:** métodos, notación (complemento a la base o auténtico = C2, complemento restringido = C1, característica, flags S Z V C) y los ejemplos guiados "de cátedra" salen de las fuentes. Son agregados míos las explicaciones en criollo, los atajos, los ejemplos marcados "(propio)" y la tabla de casos especiales de IEEE 754 (cero, infinito, límites): el capítulo de Quiroga no la trae, pero los finales la toman con respuesta oficial. En los ítems con `(r. alumno)` resolví todo de nuevo; donde no coincido lo marco con ⚠.

---

> **🧭 Ruta corta (si vas contra reloj)** — núcleo ≈ 4 h
>
> - **Leyenda:** 🔴 familia que cae casi siempre (obligatorio) · 🟠 cae seguido (hacer al menos dos por sección) · ⚪ cae poco (leer la respuesta y seguir).
> - **Orden:** §1 (20 min, tablas de memoria) → **§5 IEEE 754** → **§4 suma y flags** → **§3 rangos y complemento a 2** → §6 endian → §2 cambios de base → §7 (lectura).
> - **Tu turno obligatorios (🔴):** 5.A a 5.H · 4.A a 4.H · 3.A a 3.F. Con eso cubrís las tres familias que juntas dan 2 a 3 de las 16 preguntas.
> - **Para sumar acá 3 preguntas alcanza con…** pasar un hexa a decimal y al revés en IEEE 754 (§5.2 y §5.3), saber de memoria campos y rangos (§5.4), hacer una suma de 8 bits con sus cuatro flags (§4.1) y escribir el rango de un formato de n bits (§3.2).
> - El **Checkpoint** del final son 5 preguntas reales (2022-09 P1 a P4 y 2023-03-07 P6): no las mires antes.

## 0. Qué te toman

De las 16 preguntas del final, **3 a 4 son de este bloque** (68 de 318 preguntas indexadas, 21 %). Frecuencia = finales en los que aparece, sobre 24 (varios están reconstruidos de memoria, así que el número real es más alto).

| Familia | Qué te piden | Finales | Prioridad | Sección |
|---|---|---|---|---|
| **IEEE 754: campos y rangos** | Bits de cada campo en simple y doble; rango del exponente; rango de overflow y de underflow "en potencias de 2"; qué valor queda excluido | 8 (2023-07, 2023-12 ×2, 2024-07-23, 2024-07-30, 2024-12-03, 2025-02-10, sin-fecha-3) | 🔴 | §5.1, §5.4 |
| **IEEE 754: decimal → hexa** | Representar un número (entero chico, fracción, el 0, un entero signado dado en binario) | 6 (2023-07, 2024-07-23, 2024-07-30, 2024-12-10, 2026-02-24, 2021-12-09) | 🔴 | §5.2 |
| **IEEE 754: hexa → decimal** | Qué número es `C0C00000`; si es positivo; qué es `7F800000` | 5 (2022-09, 2023-03-07, 2024-02-21, 2024-02-27, 2025-02-18) | 🔴 | §5.3 |
| **Flags dados → deducir** | Signo de los operandos de una suma; si A > B en una resta sin signo; resultado `00h` con V = 1; número límite | 7 (2023-07, 2024-02-27, 2024-07-23, 2024-07-30, 2025-02-10, 2025-07-29, 2025-12-16) | 🔴 | §4.2, §4.3 |
| **Hacer la suma o la resta con flags** | Operar en 8 bits "como la ALU" y dar S, V, Z, C | 5 (2022-09, 2023-03-07, 2023-12, 2024-07-16, 2026-02-24) | 🔴 | §4.1 |
| **CMP / SUB / SBB y banderas** | Valor de AH si `CMP AH,n` dejó ciertos flags; diferencia CMP y SUB; qué flag usa SBB | 8 (2022-05, 2023-07, 2023-12-19, 2024-02-27, 2024-07-23, 2024-12-10, 2025-02-10, 2026-02-24) | 🟠 | §4.3 |
| **Rangos y límites con n bits** | Rango en C2 o C1; primer número que da overflow; ¿entra 1024 en 11 bits? | 8 (2022-05, 2022-09, 2023-07, 2023-12-19, 2024-07-23, 2025-07-29, sin-fecha-3) | 🔴 | §3.2 |
| **Representar o leer un entero signado** | C2 de 8; `80h` signado; `−32768` en el menor formato | 6 (2021-12-09, 2023-12 ×2, 2024-12-03, 2024-12-10, sin-fecha-3) | 🟠 | §3.1, §3.3 |
| **Cambios de base** | Binario, octal, hexa, decimal; pasaje directo entre potencias (base 25 → 5, base 3 → 9); máximo con k dígitos | 8 | 🟠 | §2 |
| **Little / big endian** | Cómo queda un dato en memoria, o qué dato hay en memoria; ¿un byte tiene endian? | 8 | 🟠 | §6 |
| **Tipos de dato y "qué formato conviene"** | Bits de word y qword; `short` para millones; stock negativo; rango `2^−100 < N < 1` | 9 | 🟠 | §1, §7 |
| Códigos | Unicode o UTF-8 para un sistema mundial; BCD empaquetado; ASCII | 5 | ⚪ | §7 |
| Unidades | "Represente con una letra 2^30" | 1 | ⚪ | §1 |

**Lectura rápida:** IEEE 754 cae en 17 de 24 finales, complemento a 2 en 17 y los flags en 15. La mitad de las preguntas de IEEE son **de memoria** (campos y rangos); la otra mitad es una cuenta de 6 pasos que siempre sale igual.

## 1. Lo que va de memoria antes de empezar

🧠 **Tabla hexa ↔ binario** (de la clase 2 de SNNP). Todo el bloque se apoya en esto; si dudás, escribila en el margen de la hoja apenas arranca el final.

| Hex | Bin | Dec | Hex | Bin | Dec | Hex | Bin | Dec | Hex | Bin | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | `0000` | 0 | 4 | `0100` | 4 | 8 | `1000` | 8 | C | `1100` | 12 |
| 1 | `0001` | 1 | 5 | `0101` | 5 | 9 | `1001` | 9 | D | `1101` | 13 |
| 2 | `0010` | 2 | 6 | `0110` | 6 | A | `1010` | 10 | E | `1110` | 14 |
| 3 | `0011` | 3 | 7 | `0111` | 7 | B | `1011` | 11 | F | `1111` | 15 |

🧠 **Potencias de 2:** 2⁴ = 16 · 2⁷ = 128 · 2⁸ = 256 · 2¹⁰ = 1024 · 2¹⁵ = 32 768 · 2¹⁶ = 65 536 · 2³¹ ≈ 2 147 millones · 2³² ≈ 4 294 millones.

🧠 **Unidades** (PDF "Tipos de datos fundamentales…"): K = 2¹⁰ · M = 2²⁰ · G = 2³⁰ · T = 2⁴⁰ · P = 2⁵⁰.

🧠 **Tipos de dato fundamentales de Intel** (mismo PDF, figura 29-1):

| Tipo | Bits | Bytes | Dígitos hexa | Sin signo | Con signo (C2) |
|---|---|---|---|---|---|
| nibble | 4 | ½ | 1 | 0 a 15 | −8 a 7 |
| **byte** | 8 | 1 | 2 | 0 a 255 | −128 a 127 |
| **word** (palabra) | 16 | 2 | 4 | 0 a 65 535 | −32 768 a 32 767 |
| **doubleword** | 32 | 4 | 8 | 0 a 2³² − 1 | −2³¹ a 2³¹ − 1 |
| **quadword** | 64 | 8 | 16 | 0 a 2⁶⁴ − 1 | −2⁶³ a 2⁶³ − 1 |

**Atajos (propios):** cada dígito hexa son 4 bits; con k dígitos en base B el máximo es Bᵏ − 1; con n bits hay 2ⁿ combinaciones.

### Tu turno 1

<details>
<summary>⚪ <strong>1.A (2023-07 P16)</strong> — Represente con una letra 2^30.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**G** (giga). K = 2¹⁰, M = 2²⁰, G = 2³⁰. Coincide con la respuesta del alumno.

</details>
</details>

<details>
<summary>🟠 <strong>1.B (2025-02-10 P5)</strong> — V o F, justifique: los Qword tienen 16 bits.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Falso.** Un quadword son 4 words = 8 bytes = **64 bits**. El de 16 bits es el word. (R oficial: falso, 64 bits.)

</details>
</details>

<details>
<summary>🟠 <strong>1.C (2022-05 A4)</strong> — ¿Cuál es el equivalente decimal del máximo número representable con 3 símbolos hexadecimales?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Máximo con k dígitos en base B: Bᵏ − 1. `FFF` = 16³ − 1 = 4096 − 1 = **4095**. Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>1.D (sin-fecha-2 A6)</strong> — Si el campo EDATA de una instrucción es de 32 bits y aloja un dato (modo inmediato), valor máximo entero en hexadecimal o en potencias de 2.</summary>

<details>
<summary><strong>Resolución</strong></summary>

32 bits sin signo: **`FFFFFFFFh` = 2³² − 1** (R oficial: 2ᴺ − 1). 32 bits son 8 dígitos hexa, todos en F.

</details>
</details>

---

## 2. Cambios de base (🟠, 8 finales)

**En criollo:** un número es una suma de dígitos por pesos, y el peso es la base elevada a la posición (`peso = B^posición`, la "regla de oro" del PPT). Cambiar de base es reescribir esa suma. Hay solo tres movimientos.

### 2.1 Receta

1. **Cualquier base → decimal:** dígito × peso y sumar. Ejemplos del PPT: `1000,01₂` = 2³ + 2⁻² = 8,25 · `2007,4₈` = 2·8³ + 7 + 4·8⁻¹ = 1031,5 · `A1,8h` = 10·16 + 1 + 8/16 = 161,5.
2. **Decimal → otra base (parte entera):** divisiones sucesivas por la base; el número se lee **del último cociente hacia el primer resto**. **Parte fraccionaria:** multiplicaciones sucesivas por la base; cada parte entera que sale es un dígito, de arriba hacia abajo.
3. **Pasaje directo** entre binario, octal y hexa: agrupar de a 3 bits (octal) o de a 4 (hexa) **desde la coma hacia afuera**, completando con ceros. Vale entre dos bases cualesquiera **cuando una es potencia de la otra**: si B = bᵏ, cada dígito de base B equivale a k dígitos de base b.

### Ejemplos guiados (PPT SNNP)

**Divisiones sucesivas.** `25₁₀` a binario: 25/2 = 12 resto **1**; 12/2 = 6 resto **0**; 6/2 = 3 resto **0**; 3/2 = 1 resto **1**; último cociente **1**. Leído de atrás para adelante: `11001₂`. Igual con 16: 41371/16 = 2585 resto 11 (**B**); 2585/16 = 161 resto **9**; 161/16 = 10 (**A**) resto **1** → `A19Bh`.

**Multiplicaciones.** `0,25₁₀` a binario: 0,25·2 = **0**,5; 0,5·2 = **1**,0 → `0,01₂`. Si no termina (9,3 → `9,4CCC…h`) es periódico: se corta.

**Pasaje directo.** `1101100011₂` → `1 101 100 011` → `1543₈`; el mismo → `11 0110 0011` → `363h`. Al revés: `567,3₈` → `101 110 111,011₂`.

**Suma en hexa (propio, mismo método del PPT "sumas en otras bases").** `1A7h + 0B9h`: 7 + 9 = 16 → escribo 0 y me llevo 1; A + B + 1 = 22 = 16 + 6 → escribo 6 y me llevo 1; 1 + 0 + 1 = 2 → `260h`. Para **restar** un binario de un hexa, pasá todo a hexa primero y pedí prestado de a 16.

**Qué dejar escrito:** el resultado **con la base indicada** (subíndice o la `h`), y en el pasaje directo los grupos separados. Una sola línea de justificación alcanza.

### Tu turno 2

<details>
<summary>🟠 <strong>2.A (2024-12-03 P12)</strong> — Variable A definida como natural (entera SIN signo) almacenada como 11001011: valor decimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

128 + 64 + 8 + 2 + 1 = **203**. (En hexa `CBh` = 12·16 + 11 = 203.) Como es sin signo, el bit de la izquierda vale 128 y no es signo.

</details>
</details>

<details>
<summary>🟠 <strong>2.B (2024-12-03 P13)</strong> — ¿Cómo resultaría la misma variable (11001011, natural) representada en un procesador de 16 bits?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Se completa con **ceros a la izquierda** porque es sin signo: `0000 0000 1100 1011` = `00CBh`. El valor sigue siendo 203. (Si fuera signada habría que repetir el bit de signo: `FFCBh`.)

</details>
</details>

<details>
<summary>🔴 <strong>2.C (2024-12-03 P16)</strong> — Para el número 123 en base 25, indique el valor en base 5.</summary>

<details>
<summary><strong>Resolución</strong></summary>

25 = 5², así que hay pasaje directo: **cada dígito de base 25 son 2 dígitos de base 5**. 1 → `01`, 2 → `02`, 3 → `03`. Resultado: `010203` → **`10203₅`**.

Control: 1·625 + 2·25 + 3 = 678 y 1·625 + 0 + 2·25 + 0 + 3 = 678.

</details>
</details>

<details>
<summary>🔴 <strong>2.D (2026-02-24 P9)</strong> — Justificar el pasaje directo entre base 3 y base 9; dar un ejemplo numérico.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Justificación:** 9 = 3², una base es potencia exacta de la otra; entonces cada dígito de base 9 equivale a un grupo de 2 dígitos de base 3 (igual que 8 = 2³ agrupa de a 3 bits y 16 = 2⁴ de a 4).

**Ejemplo:** `1202₃` → `12 | 02` → 1·3 + 2 = 5 y 0·3 + 2 = 2 → `52₉`. Control: 27 + 18 + 0 + 2 = 47 y 5·9 + 2 = 47.

</details>
</details>

<details>
<summary>🟠 <strong>2.E (2026-02-24 P10)</strong> — Pasar 10, 100 y 1000 de binario a octal, hexadecimal y base 5.</summary>

<details>
<summary><strong>Resolución</strong></summary>

| Binario | Decimal | Octal | Hexa | Base 5 |
|---|---|---|---|---|
| `10` | 2 | 2 | 2 | 2 |
| `100` | 4 | 4 | 4 | 4 |
| `1000` | 8 | **10** | 8 | **13** |

8 en octal es `10₈`; 8 = 1·5 + 3 → `13₅`. A base 5 no hay pasaje directo desde binario: se pasa por decimal.

</details>
</details>

<details>
<summary>🟠 <strong>2.F (2022-05 B1)</strong> — Con AX=000A y BX=000B se ejecuta CMP AX,BX. Valor de AX luego de la ejecución, en binario, decimal y hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`CMP` resta pero **no guarda** el resultado (solo toca banderas): AX no cambia. AX = `000Ah` = **10** = `0000 0000 0000 1010₂` (16 bits, porque AX es un word).

⚠ El alumno puso `1010` y se la tomaron "bien a medias": faltaban los 16 bits.

</details>
</details>

<details>
<summary>🟠 <strong>2.G (2022-05 B4)</strong> — Si un operando está definido como palabra: cantidad de bits del formato palabra o WORD y expresar en octal el primer y último valor del rango.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Word = **16 bits**. Sin signo va de `0000h` a `FFFFh`. `FFFFh` = `1 111 111 111 111 111` → **`000000₈` a `177777₈`** (coincide con el alumno).

Como el enunciado del bloque dice que AX y BX son **signados**, conviene agregar: en C2 el rango es −32 768 a +32 767, o sea de `8000h` = `100000₈` a `7FFFh` = `077777₈`. La foto no deja claro cuál de las dos lecturas esperaba la cátedra: escribí las dos.

</details>
</details>

<details>
<summary>⚪ <strong>2.H (2025-02-11 P14)</strong> — Una instrucción ocupa 010101100010011100100001 con formato Verbo 16 bits / Registro fuente 4 bits / Registro destino 4 bits. Valor HEXADECIMAL del verbo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Los primeros 16 bits: `0101 0110 0010 0111` → **`5627h`**. (Quedan `0010` fuente y `0001` destino.)

</details>
</details>

**Variantes sin datos en el índice:** "una suma sencilla en hexadecimal" (2023-12, 1er llamado, P1) → practicá con el ejemplo guiado; "un número negativo a octal" (2023-12 P11) → primero C2 (§3), después agrupar de a 3: −25 en 8 bits = `11100111` = `347₈`.

---

## 3. Enteros con signo: complemento a 2 y rangos (🔴, 17 finales)

**En criollo:** con n bits hay 2ⁿ combinaciones. Sin signo se usan todas para 0 … 2ⁿ − 1. Con signo, la mitad que empieza con `1` se reserva para los negativos. La cátedra nombra tres formas (Quiroga 3.5 y Script U3):

| Forma | Otros nombres en los finales | Negativo de X | Ceros |
|---|---|---|---|
| Signo y magnitud | "magnitud con signo", "signo y VA" | cambia solo el bit de signo | dos (+0 y −0) |
| **Complemento a 1 (C1)** | complemento **restringido**, a la base menos 1 | invertir todos los bits | dos: `00…0` y `11…1` |
| **Complemento a 2 (C2)** | complemento **auténtico**, a la base, a la raíz | invertir y sumar 1 | uno solo |

"Entero signado" o "binario signado" a secas = C2 (es lo que usa la ALU).

### 3.1 Receta: obtener el complemento

1. Escribí la magnitud **con todos los bits del formato** (los ceros de la izquierda cuentan: "regla de oro" del PPT).
2. **C1:** invertí todos los bits.
3. **C2:** al C1 sumale 1. Atajo (propio): de derecha a izquierda copiás hasta el primer `1` inclusive e invertís el resto.

**Ejemplo guiado (PPT clase 2).** `1101110₂` (7 dígitos): invierto → `0010001` (C1); sumo 1 → `0010010` (C2).

**Leer un signado en C2:** si empieza con `0`, es positivo y se lee directo. Si empieza con `1`, es negativo: complementalo (invertir y sumar 1), leé la magnitud y ponele el menos. Atajo (propio): valor = (valor sin signo) − 2ⁿ. Ejemplo de Quiroga: `11111010` → C2 → `00000110` = 6 → es −6 (o 250 − 256).

### 3.2 Receta: rangos con n bits (🧠)

$$
\text{Sin signo: } 0 \le N \le 2^{n}-1
$$

$$
\text{C2 (auténtico): } -2^{\,n-1} \le N \le 2^{\,n-1}-1
$$

$$
\text{C1 (restringido) y signo y magnitud: } -(2^{\,n-1}-1) \le N \le 2^{\,n-1}-1
$$

**Ejemplo guiado (Quiroga, n = 3).** C2: de −4 (`100`) a +3 (`011`). C1: de −3 a +3, con `000` = +0 y `111` = −0.

Lo que sale de acá, y se pregunta:

- **Primer positivo que NO entra** en C2 de n bits: 2ⁿ⁻¹. **Primer negativo que no entra:** −2ⁿ⁻¹ − 1.
- El más negativo se escribe `100…0` (`80h`, `8000h`) y el más positivo `011…1` (`7Fh`, `7FFFh`).
- "¿Entra X en n bits signados?" → comparar con 2ⁿ⁻¹ − 1.

**Qué dejar escrito:** el rango con corchetes y los dos extremos calculados (no solo la fórmula), y aclarar "C2" o "C1".

### 3.3 Extender a más bits

Sin signo: ceros a la izquierda. Con signo (C2): **repetir el bit de signo** (`F4h` → `FFF4h`).

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (2021-12-09 P15)</strong> — Número decimal 8 almacenado en 1 byte: ¿cuál es su C2 o complemento auténtico?</summary>

<details>
<summary><strong>Resolución</strong></summary>

8 = `00001000`. Invierto: `11110111`. Sumo 1: **`11111000`** (R oficial). Es la representación de −8 (`F8h`).

</details>
</details>

<details>
<summary>🔴 <strong>3.B (2023-07 P11)</strong> — Formato de 4 bits en complemento auténtico: rango en decimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

−2³ a 2³ − 1 → **[−8; +7]**. Coincide con el alumno y con la tabla de 4 bits del Script U3 (`1000` = −8, `0111` = +7).

</details>
</details>

<details>
<summary>🔴 <strong>3.C (2022-05 B5)</strong> — Formato word. ¿Cuál es el primer número POSITIVO que no se puede representar en el formato de binario signado? Indíquelo en decimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Word signado: máximo 2¹⁵ − 1 = 32 767. El primero que no entra es **32 768** (= 2¹⁵).

⚠ El alumno puso 65 536 y se la corrigieron mal: 65 536 es el primero que no entra **sin signo**.

</details>
</details>

<details>
<summary>🔴 <strong>3.D (2023-12-19 P5)</strong> — ¿Se puede representar 1024 (decimal) en formato signado de 11 bits? Escribir en binario y en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Rango de 11 bits en C2: −2¹⁰ a 2¹⁰ − 1 = [−1024; +1023]. **No se puede:** 1024 es justo el primer positivo que queda afuera.

1024 = 2¹⁰ = `100 0000 0000₂` = `400h`. Esa cadena de 11 bits, leída como signada, es −1024. Hacen falta 12 bits (`0100 0000 0000`).

</details>
</details>

<details>
<summary>🔴 <strong>3.E (2023-12-19 P9)</strong> — 80h como entero signado de 8 bits: valor en decimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`80h` = `10000000`: es el más negativo del formato, **−128** (128 − 256). Coincide con el alumno. Ojo: su C2 da otra vez `10000000`, por eso no tiene positivo equivalente en 8 bits.

</details>
</details>

<details>
<summary>🔴 <strong>3.F (sin-fecha-3 P14)</strong> — Representar −32768 decimal en el menor formato posible de coma fija; nombre del tipo de dato según Intel.</summary>

<details>
<summary><strong>Resolución</strong></summary>

−32 768 = −2¹⁵ es el extremo negativo de **16 bits signados**: `1000 0000 0000 0000` = **`8000h`**, tipo **word**. En 8 bits no entra (mínimo −128).

</details>
</details>

<details>
<summary>🟠 <strong>3.G (sin-fecha-3 P6 b)</strong> — "8000–7FFF" en hexadecimal con formato de número signado (enunciado aproximado).</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es el rango de un word signado: `8000h` = **−32 768** y `7FFFh` = **+32 767**. El enunciado está reconstruido de memoria; lo que se evalúa es reconocer los extremos `100…0` y `011…1`.

</details>
</details>

<details>
<summary>🟠 <strong>3.H (2024-12-03 P6)</strong> — Se ejecuta MOV AL,C8. Valor decimal de AL considerando el dato como signado.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`C8h` = `11001000`: empieza con 1, es negativo. C2: `00110111` + 1 = `00111000` = 56 → **−56**. (Atajo: 200 − 256.)

</details>
</details>

<details>
<summary>🟠 <strong>3.I (2024-12-03 P8)</strong> — Indique una instrucción en assembler que permita calcular el complemento a la base de un número alojado en AX.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**`NEG AX`** (hace 0 − AX, o sea el C2). Equivalente en dos pasos, que es la receta de §3.1: `NOT AX` (C1) y después `INC AX`. El detalle de instrucciones está en la guía de CPU y assembler.

</details>
</details>

**Variantes sin datos:** "pasaje de complemento restringido a [auténtico]" (2026-02-24 P7, enunciado dudoso) → C2 = C1 + 1. "Un número negativo a octal" (2023-12 P11) → ver variantes de §2.

---

## 4. La suma como la hace la ALU y los flags S, Z, V, C (🔴, 15 finales)

**En criollo:** la ALU solo sabe sumar cadenas de bits; no sabe si son con signo o sin signo. Después de sumar deja cuatro banderas en el registro de estado, y **el programa** elige cuál mirar (Quiroga 4.2.2).

🧠 **Los cuatro flags (definiciones de Quiroga):**

| Flag | Vale 1 cuando… | Le importa a |
|---|---|---|
| **S** (signo) | el bit más significativo del resultado es 1 | números con signo |
| **Z** (cero) | el resultado es todo ceros | todos |
| **C** (carry) | hubo acarreo que se sale del formato (el "bit 9" en 8 bits) | **sin signo**: C = 1 es su overflow |
| **V** (overflow) | el **último acarreo es distinto del penúltimo** | **con signo**: V = 1 invalida el resultado |

### 4.1 Receta: hacer la operación

1. Pasá los operandos a binario con todos los bits del formato. Los negativos, en C2 (§3.1).
2. Si es una **resta** A − B: la ALU hace A + C2(B). Complementá B y sumá.
3. Sumá columna por columna anotando los acarreos **arriba**. Necesitás dos: el que **entra** al bit de signo (penúltimo) y el que **sale** (último).
4. Flags: **C** = último acarreo · **V** = 1 si último ≠ penúltimo · **S** = primer bit del resultado · **Z** = 1 solo si dio todo cero.
5. Control en decimal. Si V = 0 el resultado leído en C2 tiene que coincidir.

**Atajo para V (de Quiroga):** "el overflow sólo puede producirse con operandos del mismo signo". Positivo + positivo que da "negativo", o negativo + negativo que da "positivo" ⇒ V = 1. Signos distintos ⇒ V = 0 siempre.

### Ejemplos guiados (Quiroga cap. 4, 8 bits)

| Operación | Operandos | Resultado | Acarreos (último, penúltimo) | S | Z | V | C |
|---|---|---|---|---|---|---|---|
| (+10) + (−7) = +3 | `00001010` + `11111001` | `00000011` | 1, 1 | 0 | 0 | 0 | 1 |
| (−7) + (+1) = −6 | `11111001` + `00000001` | `11111010` | 0, 0 | 1 | 0 | 0 | 0 |
| (−64) + (−32) = −96 | `11000000` + `11100000` | `10100000` | 1, 1 | 1 | 0 | 0 | 1 |
| (+127) + (+127) = +254 | `01111111` + `01111111` | `11111110` | **0, 1** | 1 | 0 | **1** | 0 |
| (−128) + (−128) = −256 | `10000000` + `10000000` | `00000000` | **1, 0** | 0 | 1 | **1** | 1 |

En las tres primeras "el acarreo final se desprecia" y el resultado es correcto. En las dos últimas hay overflow: el resultado no entra en [−128; +127].

### 4.2 Receta: te dan los flags de una suma con signo y preguntan por los operandos

Como V = 1 solo pasa con operandos del mismo signo, alcanza con mirar S (o C):

| Flags después de **sumar** dos signados | Qué pasó |
|---|---|
| V = 1, **S = 1**, C = 0 | se sumaron **dos positivos** y se pasó del máximo (+127 en 8 bits) |
| V = 1, **S = 0**, C = 1 | se sumaron **dos negativos** y se pasó del mínimo (−128 en 8 bits) |
| V = 1 con S = 0 y C = 0, o con S = 1 y C = 1 | **combinación imposible** en una suma |
| V = 0 | resultado válido; con signos distintos V es siempre 0 |

Por qué (propio): con operandos del mismo signo el bit de signo del resultado es igual al penúltimo acarreo, y el último acarreo es el signo de los operandos. Mirá las dos últimas filas de la tabla de ejemplos.

**Caso "dio `00h` con V = 1" (8 bits con signo):** dos positivos no pueden dar `00` (el máximo es 127 + 127 = `FEh`), así que fueron dos negativos que sumaban **−256** (es literalmente el ejemplo −128 + −128 de Quiroga: "la combinación de 9 bits `100000000` corresponde a −256"). El arreglo válido es declarar las variables en un formato más grande (word).

### 4.3 Restas, comparaciones y CMP

- **`CMP A,B`** hace la resta A − B, **actualiza los flags y descarta el resultado**. `SUB` hace lo mismo pero guarda el resultado en el destino. Para saber si dos operandos son iguales o distintos se **restan** (o se comparan) y se mira **Z**: Z = 1 ⇒ iguales.
- **`SBB destino,origen`** resta también el acarreo previo: el flag que importa es **C**.
- **Sin signo se mira C (y Z); con signo se miran V y S.**

**¿A > B con los flags de A − B?** La ALU hizo A + C2(B). Dos caminos:

1. **Por V y S (no depende de convenciones).** En una resta, V = 1 solo puede pasar si A y B tienen **distinto bit más significativo**. Si además S = 0, el que empieza con 1 es A; si S = 1, es B. Leídos **sin signo**, el que empieza con 1 es el más grande.
2. **Por C.** En el sumador de Quiroga, al hacer A + C2(B) sale acarreo (C = 1) cuando A ≥ B y no sale (C = 0) cuando A < B.

⚠ **Convención del carry en la resta.** En el procesador x86 real, después de `SUB` o `CMP` el flag C indica "préstamo" (*borrow*) y queda **al revés** que el acarreo del sumador: C = 1 ⇒ A < B. Las fuentes de cátedra de este bloque solo describen el sumador. En los dos finales con foto donde se dan los cuatro flags de una resta sin signo, los valores **solo son coherentes con la convención del sumador** (C = 1 ⇒ A ≥ B). En cambio, la respuesta que circula para "`CMP AH,01` con C, S y V en 0" solo cierra con la convención x86. Recomendación: justificá primero por V y S (camino 1) y, si usás C, **escribí qué convención usás**.

**Ejemplo guiado (propio, 8 bits sin signo).** A = 200 (`C8h`), B = 100 (`64h`). C2(B) = `9Ch`. `C8h + 9Ch` = `1 64h`: resultado `01100100`, último acarreo 1, penúltimo 0. Flags: S = 0, Z = 0, V = 1, C = 1 (sumador). Camino 1: V = 1 y S = 0 ⇒ A empieza con 1 y B con 0 ⇒ A > B. ✔

**Familia `CMP AH,n`:** Z = 1 ⇒ AH = n. Con otros flags, planteá AH − n y buscá qué valores de AH los cumplen.

**Qué dejar escrito:** la suma en columnas con los dos acarreos marcados, los cuatro flags con una palabra de por qué ("V = 0: último acarreo = penúltimo"), y el control en decimal.

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2023-03-07 P7)</strong> — Efectuar 127 − 66 con registros de 8 bits. Indique en binario el resultado y los flags S, V, C y Z.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** 127 = `01111111`. 66 = `01000010` → C2 = `10111110` (−66).

**Paso 2.** `01111111 + 10111110` = `1 00111101`. Resultado: **`00111101`** = 61 ✔.

**Paso 3.** Último acarreo 1, penúltimo 1 → **V = 0**. **S = 0**, **Z = 0**. **C = 1** como acarreo del sumador (convención de Quiroga). En un x86 real, `SUB` dejaría C = 0 porque no hubo préstamo (127 ≥ 66): aclaralo en una línea (ver ⚠ de §4.3).

</details>
</details>

<details>
<summary>🔴 <strong>4.B (2026-02-24 P1)</strong> — Suma con primer operando hexadecimal FF y resultado decimal −129 con overflow; en formato signado, obtener el 2do operando en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`FFh` signado = −1. −1 + X = −129 ⇒ X = −128 = **`80h`**.

Control: `FFh + 80h` = `1 7Fh`. Resultado `01111111`, último acarreo 1, penúltimo 0 ⇒ V = 1, S = 0, C = 1: dos negativos que se pasaron del mínimo, coherente con −129 < −128.

</details>
</details>

<details>
<summary>🔴 <strong>4.C (2025-02-10 P1)</strong> — Suma de A y B enteros signados (C2) con flags V=1 S=0 Z=0 C=0 después de la suma. Elija: a) dos positivos, b) dos negativos, c) signos distintos, d) ninguna.</summary>

<details>
<summary><strong>Resolución</strong></summary>

V = 1 descarta c). Con V = 1 y **S = 0** el resultado "parece positivo" habiendo overflow: fueron **dos negativos → b)**, que es lo que contestó quien lo rindió.

⚠ Pero dos negativos siempre dejan C = 1 (los dos bits de signo son 1). **V = 1, S = 0, C = 0 no puede salir de ninguna suma** (ver tabla de §4.2): tal como está escrito, la respuesta estricta sería d). El enunciado está reconstruido de memoria y lo más probable es que el original dijera C = 1, como en la otra versión conocida de esta misma pregunta. En el final: mirá los cuatro flags; si cierran con la tabla, respondé a) o b); si no cierran, respondé d) y explicá por qué.

</details>
</details>

<details>
<summary>🔴 <strong>4.D (2023-07 P15)</strong> — Después de una suma en binario con signo el resultado da overflow y los flags S=1, C=0; represente el número límite en decimal para formato de 8 bits.</summary>

<details>
<summary><strong>Resolución</strong></summary>

V = 1, S = 1, C = 0 ⇒ se sumaron dos positivos y se superó el máximo. Límite de 8 bits con signo: **+127** (`01111111`). Coincide con el alumno.

</details>
</details>

<details>
<summary>🔴 <strong>4.E (2024-02-27 P9)</strong> — Formato de 8 bits signado: una operación dio en hexadecimal 00 y el flag V quedó en 1. ¿Cuál es el número decimal que se quiso representar?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**−256.** Dos positivos nunca dan `00` (máximo `7Fh + 7Fh` = `FEh`); dos negativos sí: `80h + 80h` = `1 00h`, o sea (−128) + (−128). El resultado verdadero necesita 9 bits.

</details>
</details>

<details>
<summary>🔴 <strong>4.F (2025-12-16 P2)</strong> — Una operación de coma fija con 8 bits dio 00h y V=1: ¿cuál era el valor pretendido y qué modificación de datos válida debe hacer el programador para que sea exitosa?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Valor pretendido: **−256** (igual que 4.E). Modificación: declarar las variables en un formato mayor, **word (16 bits, rango −32 768 a 32 767)**, donde −256 = `FF00h` entra sin overflow.

</details>
</details>

<details>
<summary>🔴 <strong>4.G (2023-03-07 P1)</strong> — ¿Cómo se detecta un desbordamiento en complemento a 2 cuando se hace una operación de suma?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Con el **flag V**: hay overflow cuando **el último acarreo es distinto del penúltimo** (el que sale del bit de signo y el que entra). Dicho de otro modo: se sumaron dos operandos del mismo signo y el resultado salió con el signo contrario.

</details>
</details>

<details>
<summary>🟠 <strong>4.H (2022-05 B2)</strong> — Con AX=000A y BX=000B (signados) se ejecuta CMP AX,BX. Valor de las banderas Zero y Signo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

CMP hace 10 − 11 = −1 = `FFFFh` (sin guardarlo). **Z = 0** (no dio cero), **S = 1** (resultado negativo). Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>4.I (2023-07 P7)</strong> — CMP AH,30 y al ejecutarse Z=1: ¿qué valor tiene AH?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Z = 1 ⇒ la resta dio cero ⇒ **AH = 30** (`30h`: en el ensamblador de la cátedra los números van en hexa).

</details>
</details>

<details>
<summary>🟠 <strong>4.J (2026-02-24 P13)</strong> — Valor de AH si la instrucción es CMP AH,01 y las banderas son S, V = 0 y Z = 1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Z = 1 ⇒ AH − 01 = 0 ⇒ **AH = 01h**. (S = 0 y V = 0 son coherentes con un resultado cero.)

</details>
</details>

<details>
<summary>🟠 <strong>4.K (2024-02-27 P6)</strong> — Si CMP AH,01 dio los flags C, S y V = 0, ¿qué valores podría haber en AH?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Se analiza AH − 1 con la convención x86 (C = préstamo):

- S = 0 y V = 0 ⇒ el resultado es ≥ 0 y válido con signo ⇒ AH entre `01h` y `7Fh` (`80h` daría `7Fh` con V = 1; de `81h` a `FFh` da S = 1; `00h` da `FFh` con S = 1).
- C = 0 ⇒ no hubo préstamo ⇒ AH ≥ 1.

Resultado: **AH de `01h` a `7Fh`**. La respuesta que circula es [2 a 7F]: es la misma si el enunciado además pedía Z = 0 (con AH = 01 da Z = 1).

⚠ Con la convención del sumador de Quiroga (C = acarreo de AH + `FFh`) C = 0 solo ocurre con AH = 00, que da S = 1: no habría solución. Por eso acá va la convención x86 (ver §4.3).

</details>
</details>

<details>
<summary>🟠 <strong>4.L (2023-12-19 P3)</strong> — ¿Qué bandera importa en la operación SBB destino, origen?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El **carry (C)**: SBB hace destino − origen − C (resta con el préstamo de la operación anterior). Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>4.M (2025-02-10 P11)</strong> — Diferencia fundamental entre CMP y SUB: a) CMP no modifica banderas, b) SUB solo sirve para comparar, c) CMP solo modifica banderas, d) ninguna.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**c)** (R oficial). CMP resta, actualiza las banderas y descarta el resultado; SUB además lo guarda en el destino.

</details>
</details>

<details>
<summary>⚪ <strong>4.N (2024-12-10 A5)</strong> — Nombre dos instrucciones assembler asociadas a CONSULTA de banderas y dos que MODIFIQUEN banderas.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Consultan:** los saltos condicionales (`JZ`, `JS`, `JC`…) y las operaciones con acarreo (`ADC`, `SBB`). **Modifican:** `ADD`, `SUB`, `CMP` (y las rotaciones sobre C). La lista completa va en la guía de CPU y assembler; de este bloque sale que CMP y SUB modifican y que SBB consulta C.

</details>
</details>

**Variantes sin datos:** "suma binaria con los estados de los flags como la hace la ALU" (2024-07-16), "una suma sencilla en hexadecimal" (2023-12 P1). Practicá con los de Quiroga 4.5 ej. 5, resueltos acá (8 bits): 101 + 29 → `10000010`, S=1 Z=0 **V=1** C=0 · 101 + (−29) → `01001000` (72), S=0 V=0 C=1 · (−101) + 29 → `10111000` (−72), S=1 V=0 C=0 · (−101) + (−29) → `01111110`, S=0 **V=1** C=1 · y el ej. 3, (−85) − (+53) → `10101011 + 11001011` = `01110110`, S=0 Z=0 **V=1** C=1.

---

## 5. Punto flotante IEEE 754 (🔴, 17 finales)

**En criollo:** es notación científica en binario. Todo número distinto de cero se puede escribir como ±1,xxxx × 2^E. Se guardan tres cosas: el signo, el exponente (disfrazado de positivo sumándole un "exceso") y los bits que siguen a la coma. El `1,` de adelante no se guarda porque siempre está: es el **bit implícito** (Quiroga 3.5.5.2, "exceso 127").

### 5.1 Los campos (🧠, se pregunta textual)

| Formato | Total | Signo | Característica (exponente en exceso) | Mantisa o significante | Exceso |
|---|---|---|---|---|---|
| **Precisión simple** | **32 bits** (4 octetos) | 1 | **8** | **23** | **127** (`01111111`) |
| **Precisión doble** | **64 bits** (8 octetos) | 1 | **11** | **52** | **1023** (`01111111111`) |

- **Signo:** 0 positivo, 1 negativo. La mantisa va en signo y magnitud (no se complementa).
- **Característica** = exponente + exceso. Se guarda como binario sin signo.
- **Mantisa:** solo los bits fraccionarios de `1,xxxx`, completando con ceros a la derecha.

Si te piden "explique el formato" o "indique dos formatos para variables reales con cada campo y sus bits", la respuesta es esta tabla más las tres viñetas.

### 5.2 Receta: decimal → hexa (los 4 pasos de Quiroga)

1. **Convertir a binario** el valor absoluto (parte entera por divisiones, fracción por multiplicaciones, §2).
2. **Normalizar:** correr la coma hasta dejar `1,xxxx × 2^P` (P positivo si corrés a la izquierda, negativo si corrés a la derecha) y sacar el bit implícito.
3. **Característica** = P + 127, en binario de 8 bits.
4. **Armar** signo | característica | mantisa hasta 23 bits, y **agrupar de a 4** para pasar a hexa (8 dígitos).

**Ejemplo guiado (Quiroga): +3,5.** `11,1₂` = `1,11 × 2¹`. Característica = 1 + 127 = 128 = `10000000`. Mantisa `11000…0`. Armado: `0 | 10000000 | 1100000 00000000 00000000` → `0100 0000 0110 0000 …` → **`40600000h`**.

**Ejemplo guiado (propio): +0,75.** `0,11₂` = `1,1 × 2⁻¹`. Característica = 126 = `01111110`. `0 | 01111110 | 100…0` → `0011 1111 0100 0000 …` → **`3F400000h`**.

**Ejemplo guiado (propio): un entero signado de 8 bits a real.** A = `11110100` en C2. Primero leerlo (§3.1): empieza con 1 → C2 = `00001100` = 12 → A = −12. Después la receta: 12 = `1100₂` = `1,1 × 2³`; característica 130 = `10000010`; `1 | 10000010 | 100…0` → `1100 0001 0100 0000 …` → **`C1400000h`**.

🧠 **Atajo:** las potencias de 2 tienen mantisa cero. +1 = `3F800000h`, +2 = `40000000h`, −1 = `BF800000h`.

### 5.3 Receta: hexa → decimal

1. Pasá los **3 primeros dígitos hexa** a binario (12 bits): con eso ya tenés signo, característica y los 3 primeros bits de mantisa. El resto casi siempre son ceros.
2. Bit 1 = signo. Los 8 siguientes = característica → exponente = característica − 127.
3. Mantisa: anteponé `1,` y corré la coma tantos lugares como diga el exponente.
4. Pasá a decimal y poné el signo.

**Ejemplo guiado (propio): `C1B80000h`.** `C1B` = `1100 0001 1011`. Signo 1 (negativo). Característica `10000011` = 131 → exponente 4. Mantisa `0111…` → `1,0111 × 2⁴` = `10111₂` = 23. Resultado: **−23**.

**Solo el signo:** si el primer dígito hexa es **8 o más**, el número es negativo.

### 5.4 Casos especiales y rangos (🧠)

La característica toda en ceros y toda en unos está reservada (norma IEEE 754; Quiroga no la tabula):

| Característica | Mantisa | Significa | En hexa (simple) |
|---|---|---|---|
| `00000000` | 0 | **cero** (hay +0 y −0) | `00000000h` y `80000000h` |
| `11111111` | 0 | **infinito** (+ y −) | `7F800000h` y `FF800000h` |
| `11111111` | ≠ 0 | NaN (no es un número) | `7FC00000h`, por ejemplo |

Por eso en números normalizados la característica va de 1 a 254 (simple) y de 1 a 2046 (doble):

| | Simple | Doble |
|---|---|---|
| Característica (bits) | 0 a 255 (8) | 0 a 2047 (11) |
| **Exponente real** de normalizados | **−126 a +127** | **−1022 a +1023** |
| Menor positivo normalizado | 2⁻¹²⁶ | 2⁻¹⁰²² |
| Mayor positivo | (2 − 2⁻²³) · 2¹²⁷ ≈ 2¹²⁸ | (2 − 2⁻⁵²) · 2¹⁰²³ ≈ 2¹⁰²⁴ |

Quiroga define los dos errores sobre la recta real: **overflow** cuando el resultado "supera los límites mayores del rango" y **underflow** cuando "cae en el hueco definido por los límites inferiores del rango (del que se excluye el cero)". En potencias de 2:

$$
\text{Underflow (simple): } -2^{-126} < x < 2^{-126},\quad x \ne 0
$$

$$
\text{Overflow (simple): } x \ge 2^{128} \ \text{ o } \ x \le -2^{128}
$$

$$
\text{Doble: underflow } 0 < \lvert x\rvert < 2^{-1022},\qquad \text{overflow } \lvert x\rvert \ge 2^{1024}
$$

El valor **excluido** del rango de underflow es el **0**, que tiene representación propia.

⚠ **Duda de fuente.** Con la fórmula "pura" de Quiroga (característica = P + 127, sin valores reservados) el exponente iría de −127 a +128. Los finales con respuesta oficial usan cero e infinito de la norma, así que acá van los límites de la norma (−126 y +127). Si te preguntan "rango del exponente", escribí los dos datos: "característica 0 a 255; exponente −126 a +127 porque 0 y 255 se reservan para el cero y el infinito".

**Qué dejar escrito en toda pregunta de IEEE:** los tres campos separados con barras, la cuenta de la característica (P + 127 = …) y el hexa final de 8 dígitos.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (2025-02-18 P3)</strong> — Hexa 43200000: decimal en IEEE 754 (opciones 160 / 180 / 120 / 140).</summary>

<details>
<summary><strong>Resolución</strong></summary>

`432` = `0100 0011 0010`. Signo 0. Característica `10000110` = 134 → exponente 7. Mantisa `0100…` → `1,01 × 2⁷` = `10100000₂` = 128 + 32 = **160**.

</details>
</details>

<details>
<summary>🔴 <strong>5.B (2023-07 P5)</strong> — 0,125 decimal en punto flotante simple, luego en hexadecimal y luego en little endian.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** 0,125 = 2⁻³ = `0,001₂` = `1,0 × 2⁻³`.

**Paso 2.** Característica = −3 + 127 = 124 = `01111100`. Mantisa cero.

**Paso 3.** `0 | 01111100 | 000…0` → `0011 1110 0000 …` → **`3E000000h`**.

**Paso 4 (§6).** Little endian, de la dirección más baja a la más alta: **`00 00 00 3E`**.

</details>
</details>

<details>
<summary>🔴 <strong>5.C (2024-12-10 B2, 2 puntos)</strong> — Represente +1 en entero signado formato palabra y en punto flotante de precisión simple, ambos en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Word signado:** `0000 0000 0000 0001` = **`0001h`**.

**Simple:** 1 = `1,0 × 2⁰`. Característica 127 = `01111111`. `0 | 01111111 | 000…0` → `0011 1111 1000 0000 …` → **`3F800000h`**.

</details>
</details>

<details>
<summary>🔴 <strong>5.D (2026-02-24 P8)</strong> — 0 decimal a punto flotante de precisión simple.</summary>

<details>
<summary><strong>Resolución</strong></summary>

El cero no se puede normalizar (no tiene ningún `1`): es un caso especial con todo en cero → **`00000000h`** (signo 0, característica `00000000`, mantisa 0). También existe el −0, `80000000h`.

</details>
</details>

<details>
<summary>🔴 <strong>5.E (2021-12-09 P9)</strong> — ¿Qué cadenas hexa pueden representar el CERO en IEEE 754 simple precisión?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**`0x00000000` (+0) y `0x80000000` (−0)** (R oficial). Solo cambia el bit de signo.

</details>
</details>

<details>
<summary>🔴 <strong>5.F (2024-02-27 P7)</strong> — Una bomba cuyo contador tiene el hexadecimal 7F800000 en coma flotante: ¿por qué se puede tomar con calma la desactivación?</summary>

<details>
<summary><strong>Resolución</strong></summary>

`7F8` = `0111 1111 1000`: signo 0, característica `11111111`, mantisa 0 ⇒ es **+infinito**. El contador nunca llega a cero.

</details>
</details>

<details>
<summary>🔴 <strong>5.G (2025-02-10 P7)</strong> — Defina el rango de valores para evitar underflow en simple precisión.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Hay underflow si −2⁻¹²⁶ < x < 2⁻¹²⁶ con x ≠ 0. Para **evitarlo**: x ≤ −2⁻¹²⁶ o x ≥ 2⁻¹²⁶ (o x = 0), o sea **|x| ≥ 2⁻¹²⁶**. Coincide con los límites que anotó el alumno (±2⁻¹²⁶).

</details>
</details>

<details>
<summary>🔴 <strong>5.H (2024-12-03 P15)</strong> — Indique dos formatos utilizados para variables reales: cada campo y la cantidad de bits de cada uno.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Precisión simple (32 bits):** signo 1, característica 8 (exceso 127), mantisa 23. **Precisión doble (64 bits):** signo 1, característica 11 (exceso 1023), mantisa 52.

</details>
</details>

<details>
<summary>🔴 <strong>5.I (2023-12-19 P4)</strong> — Rango de overflow de IEEE 754 doble precisión.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Mayor exponente 1023 y mayor mantisa `1,11…1` ⇒ máximo (2 − 2⁻⁵²) · 2¹⁰²³. **Overflow: |x| ≥ 2¹⁰²⁴** (hacia +∞ y hacia −∞).

</details>
</details>

<details>
<summary>🟠 <strong>5.J (sin-fecha-3 P3)</strong> — Nombre del error de dato fuera de rango en 2^1234 y en 2^−1234.</summary>

<details>
<summary><strong>Resolución</strong></summary>

2¹²³⁴ supera el máximo incluso de doble precisión (≈ 2¹⁰²⁴): **overflow**. 2⁻¹²³⁴ es menor que el mínimo normalizado (2⁻¹⁰²²) y no es cero: **underflow**.

</details>
</details>

<details>
<summary>🟠 <strong>5.K (sin-fecha-3 P6 a)</strong> — Rango del exponente de la característica en doble precisión.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Característica de 11 bits: 0 a 2047, exceso 1023. Exponente real de los normalizados: **−1022 a +1023** (0 y 2047 reservados).

</details>
</details>

<details>
<summary>🟠 <strong>5.L (2023-07 P13)</strong> — Explique el formato de la norma IEEE-754.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Representa reales como ±1,M × 2^E en tres campos: **signo** (1 bit; 0 positivo), **característica** (exponente + exceso; 8 bits con exceso 127 en simple, 11 bits con exceso 1023 en doble) y **mantisa** normalizada con bit implícito (23 o 52 bits). Total 32 o 64 bits. Si entra, sumá cero e infinito como casos especiales.

</details>
</details>

**Variantes sin datos:** "rango de representación para un exponente en precisión simple" (2023-12 P6) → −126 a +127, ver ⚠ de §5.4; "sacar el decimal a partir de un hexadecimal" (2024-02-21 P4) y "punto flotante" (2024-07-16) → receta §5.3. Para practicar más (propios, verificados): 21 → `41A80000h` · −33 → `C2040000h` · 10,5 → `41280000h` · −0,75 → `BF400000h`.

---

## 6. Little endian y big endian (🟠, 8 finales)

**En criollo:** la memoria guarda **un byte por dirección**. Un dato de 2, 4 u 8 bytes ocupa varias direcciones seguidas y hay que convenir en qué orden van (Script U3):

- **Little endian (Intel):** el byte **menos** significativo va en la dirección **más baja**. Queda "al revés" de como se lee.
- **Big endian (Motorola):** el byte **más** significativo va en la dirección más baja. Queda como se lee.

🧠 "Los protocolos big-endian y little-endian **solo aplican para datos de longitud mayor que el byte**" (Script U3). Un byte solo ocupa una dirección: no hay nada que ordenar.

### Receta

1. Partí el hexa en **bytes** (pares de dígitos). Nunca se invierten los dígitos dentro de un byte.
2. Little endian: escribilos de derecha a izquierda, empezando por la dirección más baja. Big endian: en el mismo orden en que se leen.
3. Para **leer** memoria en little endian: armá el número empezando por la dirección **más alta**.

**Ejemplo guiado (Script U3): `12345678h` desde la dirección `0000100h`.**

| Dirección | Little endian | Big endian |
|---|---|---|
| `0000100h` | `78h` | `12h` |
| `0000101h` | `56h` | `34h` |
| `0000102h` | `34h` | `56h` |
| `0000103h` | `12h` | `78h` |

**Ejemplo guiado (figura de Intel, PDF de endian).** En memoria hay `06h` en la dirección BH y `FEh` en CH: "el word en la dirección BH contiene `FE06h`". La dirección de un dato es la de su byte más bajo.

**En código de máquina** los datos y direcciones inmediatos también van en little endian: primero el código de operación, después el byte bajo y después el alto.

### Tu turno 6

<details>
<summary>🟠 <strong>6.A (2021-12-09 P5)</strong> — En las posiciones 00000h a 00003h hay 4Ah 65h 78h FBh. ¿Qué cantidad es (en hexa) si está en little endian?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Se arma desde la dirección más alta: **`FB78654Ah`** (R oficial).

</details>
</details>

<details>
<summary>🟠 <strong>6.B (2025-12-02 P1)</strong> — Un dato hexadecimal (aabbccdd) a pasar a little endian.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Bytes `AA BB CC DD`. En memoria, de la dirección más baja a la más alta: **`DD CC BB AA`**.

</details>
</details>

<details>
<summary>🟠 <strong>6.C (2025-02-11 P8)</strong> — Sí o no: un dato numérico de tipo byte se almacena en RAM según la técnica LITTLE ENDIAN. Si es negativo justifique; si es positivo dé un ejemplo en hexadecimal.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**No.** El convenio solo aplica a datos de más de un byte (word, doubleword, quadword). Un byte ocupa una única dirección y no hay orden que elegir.

</details>
</details>

<details>
<summary>🟠 <strong>6.D (2024-12-10 A2)</strong> — Un registro de 32 bits almacena 80AA23BBh. Represéntela si es posible en notación little-endian; en caso contrario indique su valor decimal como información signada.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es un doubleword (4 bytes), así que **es posible**: al guardarlo en memoria queda **`BB 23 AA 80`** (dirección más baja primero).

Por las dudas, como signado: empieza con 8 ⇒ negativo; valor = 2 158 633 915 − 2³² = **−2 136 333 381**. La foto no trae corrección: la lectura natural es la primera (el "en caso contrario" es la trampa de la versión con un byte, 6.C).

</details>
</details>

<details>
<summary>🟠 <strong>6.E (2021-12-09 P16)</strong> — Se ejecuta mov ax,0110h y luego la instrucción de código 050110H (en el IR), que deja en ax el word 1111H. ¿Qué afirmaciones son verdaderas?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Bytes `05 | 10 01`: código de operación **`05h`** y dato inmediato en little endian `10 01` → **`1001h`**. La instrucción es **`add ax,1001h`**: `0110h + 1001h` = `1111h`, sin acarreo ⇒ **carry = 0** (todo R oficial).

</details>
</details>

<details>
<summary>🟠 <strong>6.F (2024-12-03 P4)</strong> — Suponiendo que el código de operación del salto condicionado a Z=1 es B4, escriba la instrucción JZ 0310 en código de máquina (las direcciones van en little endian).</summary>

<details>
<summary><strong>Resolución</strong></summary>

Código de operación y después la dirección `0310h` con el byte bajo primero: **`B4 10 03`** (3 bytes).

</details>
</details>

<details>
<summary>⚪ <strong>6.G (2024-12-03 P7)</strong> — Código: MOV AX,C010 / ADD AX,3FEF (operando dudoso en la foto) / PUSH AX / JZ 0310 / MOV CL,50 / MOV BX,[0500] / 0310: MOV AL,C8 / MOV [2020],AX. ¿Qué valores se almacenan en las direcciones consecutivas a partir del desplazamiento 2020?</summary>

<details>
<summary><strong>Resolución</strong></summary>

`C010h + 3FEFh` = `FFFFh` (Z = 0, no salta; igual se llega a `0310`). `MOV AL,C8` cambia solo el byte bajo: AX = `FFC8h`. `MOV [2020],AX` guarda en little endian: **`[2020] = C8h`, `[2021] = FFh`**.

Si el operando borroso fuera `3FF0`, la suma daría `0000h` (Z = 1, salta) y quedaría AX = `00C8h` → `C8h`, `00h`. En los dos casos el byte bajo va primero.

</details>
</details>

**Variante sin datos:** "un hexa se guarda en las direcciones 0100 a 0103 en big endian: cómo queda en memoria" (2025-02-18 P6) → en el mismo orden en que se lee: para `12345678h`, `0100: 12`, `0101: 34`, `0102: 56`, `0103: 78`.

---

## 7. Elegir el formato y códigos (🟠 formato, ⚪ códigos)

**En criollo:** son preguntas "de situación". Se resuelven con tres chequeos, en este orden:

1. **¿Qué clase de dato es?** Texto → código alfanumérico. Entero → coma fija. Con decimales, o muy grande o muy chico → real (punto flotante).
2. **¿Tiene negativos?** Sí → signado (C2). No → sin signo.
3. **¿Entra en el rango?** Elegí el **menor** formato cuyo rango lo contenga (tabla de §1 y §5.4).

🧠 **Códigos, lo mínimo que se toma** (Quiroga cap. 3 y Script U3):

- **ASCII:** 7 bits, 128 símbolos (ampliado: 8 bits, 256). Los dígitos `0` a `9` son `30h` a `39h`; `A` = `41h`; `a` = `61h`; `+` = `2Bh`; `−` = `2Dh`. Solo alcanza para el alfabeto inglés.
- **Unicode:** "código universal" de 16 bits, 2¹⁶ = 65 536 símbolos (Quiroga): cubre todos los alfabetos. Para un sistema que se usa "en cualquier parte del mundo" la respuesta es **Unicode (UTF-8)**.
- **BCD natural (8421):** cada dígito decimal en 4 bits. **Empaquetado:** dos dígitos por byte, con el signo en el último nibble. **Desempaquetado (zoneado):** un dígito por byte.
- Con M elementos a codificar hacen falta n bits tal que 2ⁿ ≥ M.

⚠ **Signo en BCD empaquetado: las dos fuentes difieren.** Quiroga toma el dígito del carácter ASCII: `+` = `2Bh` → **B**, `−` = `2Dh` → **D** (+3456 → `03456B`). El Script U3 usa `1100` (C) para positivo y `1101` (D) para negativo. Si el enunciado dice "signo según tabla ASCII", va la versión de Quiroga.

### Tu turno 7

<details>
<summary>🟠 <strong>7.A (2023-07 P2)</strong> — Programa en C++ con precios de millones de pesos y la variable declarada short: ¿hay algún problema? ¿Cómo lo solucionaría?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Sí: `short` es un entero signado de 16 bits, máximo **32 767**; un precio de millones desborda (overflow). Solución: un entero de **32 bits** (`long`, hasta 2 147 483 647) o más grande. Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>7.B (2024-02-27 P4)</strong> — ¿Qué formato conviene para un sistema de stock con stock negativo y máximo de 100 unidades?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Entero, con negativos, y ±100 entra en [−128; +127] ⇒ **entero signado (C2) de 8 bits, un byte**.

</details>
</details>

<details>
<summary>🟠 <strong>7.C (2026-02-24 P6)</strong> — Formato más adecuado para representar números entre 2^(−100) y 1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Son fracciones ⇒ real. 2⁻¹⁰⁰ es mayor que el mínimo de simple precisión (2⁻¹²⁶) ⇒ alcanza **punto flotante IEEE 754 de precisión simple (32 bits)**; no hace falta doble.

</details>
</details>

<details>
<summary>🟠 <strong>7.D (2025-02-11 P10)</strong> — Formato numérico MÁS adecuado para declarar la variable EDAD si luego se calcula el promedio de edades de una población.</summary>

<details>
<summary><strong>Resolución</strong></summary>

EDAD es un entero sin negativos y menor que 255 ⇒ **entero sin signo de 8 bits (byte)**. El **promedio** sí lleva decimales y se declara real (precisión simple).

La hoja no trae corrección y ninguna fuente de cátedra resuelve este caso: si la pregunta apunta a que EDAD va a entrar en una división real, la alternativa es declararla directamente en punto flotante simple. Escribí la respuesta con su justificación en una línea.

</details>
</details>

<details>
<summary>⚪ <strong>7.E (2023-07 P4)</strong> — Sistema pensado para usarse desde Argentina hasta China: ¿qué codificación utilizaría?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Unicode (UTF-8).** ASCII tiene 128 o 256 símbolos y no cubre los caracteres chinos; Unicode fue pensado como código universal.

</details>
</details>

<details>
<summary>⚪ <strong>7.F (2024-02-27 P5)</strong> — Sitio web que se puede usar en cualquier parte del mundo: ¿ASCII, Unicode o UTF-8? Justificar.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Unicode o UTF-8** (se aceptaron las dos): necesita representar todos los alfabetos y ASCII no alcanza.

</details>
</details>

<details>
<summary>⚪ <strong>7.G (2021-12-09 P7)</strong> — Se codificó +246 en BCD packed en 4 nibbles, con signo según tabla ASCII; se mandan por puerto serie y el receptor muestra dos caracteres ASCII de 8 bits. ¿Qué muestra?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Empaquetado con el signo al final (Quiroga: `+` = `2Bh` → nibble B): `2 4 6 B` → dos bytes **`24h`** y **`6Bh`**. En la tabla ASCII, `24h` es el signo pesos y `6Bh` es la **k** minúscula (R oficial).

</details>
</details>

<details>
<summary>⚪ <strong>7.H (2025-12-16 P1)</strong> — Un único display de 7 segmentos identifica el piso del ascensor: ¿qué código binario usaría para los bits de entrada de este tipo de circuito y cuántas funcionalidades y salidas tiene?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Un dígito decimal (0 a 9) ⇒ entrada en **BCD natural, 4 bits** (2⁴ ≥ 10). El circuito es un decodificador BCD a 7 segmentos: **7 salidas** (a hasta g), una función lógica por segmento. La parte de circuitos está en la guía de lógica digital.

</details>
</details>

**Variante sin datos:** "dirección física … cuyos datos correspondan al número ASCII 38" (2025-02-11 P1): `38h` es el carácter `8`; el resto es caché (guía de memoria).

---

## Resumen en una página

**Tablas:** hexa ↔ 4 bits · K M G T = 2¹⁰ 2²⁰ 2³⁰ 2⁴⁰ · byte 8, word 16, doubleword 32, quadword 64.

**Bases:** a decimal, dígito × peso · desde decimal, divisiones (entera) y multiplicaciones (fracción) · pasaje directo si una base es potencia de la otra (B = bᵏ ⇒ k dígitos por dígito) · máximo con k dígitos: Bᵏ − 1.

**Enteros con n bits:** sin signo 0 a 2ⁿ − 1 · C2 (auténtico) −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1 · C1 (restringido) ±(2ⁿ⁻¹ − 1), con dos ceros (`00…0` y `11…1`) · C2 = invertir y sumar 1 · `80h` = −128, `8000h` = −32 768 · primer positivo que no entra: 2ⁿ⁻¹.

**Flags:** S = bit de signo del resultado · Z = dio cero · C = acarreo que sale (overflow **sin** signo) · V = último acarreo ≠ penúltimo (overflow **con** signo; solo con operandos del mismo signo).

| Suma con signo | Significa |
|---|---|
| V=1, S=1, C=0 | dos positivos, se pasó de +máx |
| V=1, S=0, C=1 | dos negativos, se pasó de −mín (`00h` con V=1 ⇒ −256) |

**Resta A − B = A + C2(B):** con V = 1, S = 0 ⇒ A > B sin signo; con V = 1, S = 1 ⇒ A < B. Sumador: C = 1 ⇒ A ≥ B (en x86 real el C de SUB y CMP es préstamo, al revés). CMP = SUB sin guardar. Z = 1 ⇒ iguales. SBB usa C.

**IEEE 754:** simple 1 | 8 | 23, exceso 127 · doble 1 | 11 | 52, exceso 1023 · decimal → binario → `1,M × 2^P` → característica = P + 127 → agrupar de a 4 · cero `00000000h` y `80000000h` · +∞ `7F800000h` · +1 `3F800000h` · exponente −126 a +127 (doble −1022 a +1023) · underflow |x| < 2⁻¹²⁶ sin el 0 · overflow |x| ≥ 2¹²⁸ (doble: 2⁻¹⁰²² y 2¹⁰²⁴).

**Endian:** little (Intel) = byte menos significativo en la dirección más baja; big = como se lee. No aplica a un byte.

**Códigos:** ASCII 7 bits (dígitos `30h` a `39h`) · Unicode para todo el mundo · BCD = 4 bits por dígito, empaquetado con signo en el último nibble.

## Errores típicos

1. **Olvidar los bits del formato:** escribir `1010` cuando AX tiene 16 bits (así perdió medio punto el alumno de 2022-05).
2. **Confundir el límite con signo y sin signo:** el primer positivo que no entra en un word signado es 32 768, no 65 536.
3. **Mirar V en una operación sin signo** (o C en una con signo). Sin signo → C; con signo → V. En 2022-09 un alumno contestó "V" y fue mal.
4. **Creer que C = 1 es error en una suma con signo:** en (+10) + (−7) hay acarreo y el resultado está bien; "el acarreo final se desprecia".
5. **Poner el rango de C2 cuando piden C1** (restringido): C1 pierde el −2ⁿ⁻¹ y tiene dos ceros.
6. **En IEEE, guardar el `1,` de adelante** en la mantisa, o restar 127 en lugar de sumarlo al armar la característica.
7. **Agrupar mal al pasar a hexa:** son 1 + 8 + 23 bits; los grupos de 4 **no** coinciden con los campos. Reescribí los 32 bits de corrido y cortá de a 4.
8. **Invertir los dígitos en little endian:** se invierte el orden de los **bytes**, no de los nibbles (`3E000000h` → `00 00 00 3E`, no `00 00 00 E3`).
9. **Decir que un byte está en little endian:** el convenio solo vale para datos de más de un byte.
10. **No escribir la base ni la justificación:** sin puntaje parcial, un `160` sin "decimal" o un rango sin corchetes puede contarse mal.

## Checkpoint (≈ 20 min, con reloj, sin apuntes)

Cinco preguntas **reales**, tal como vienen en la hoja: las cuatro primeras del final 2022-09 más una de 2023-03-07. Un punto cada una, sin puntaje parcial. Objetivo: 4 de 5.

<details>
<summary>🔴 <strong>P1 (2022-09 P1)</strong> — Realice la operación 109 + (−7) en binario de 8 bits (complemento a la base para los negativos) e indique el valor de los flags S V Z C.</summary>

<details>
<summary><strong>Resolución</strong></summary>

109 = `01101101`. 7 = `00000111` → C2 = `11111001`.

`01101101 + 11111001` = `1 01100110`. Resultado **`01100110`** = 102 ✔.

Último acarreo 1, penúltimo 1 ⇒ **V = 0**. **S = 0**, **Z = 0**, **C = 1**. Coincide con el alumno (`01100110`, C=1 S=0 Z=0 V=0).

</details>
</details>

<details>
<summary>🔴 <strong>P2 (2022-09 P2)</strong> — Dado el hexadecimal C0C00000 en IEEE 754 simple precisión, indicar a qué número decimal corresponde.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`C0C` = `1100 0000 1100`. Signo 1. Característica `10000001` = 129 → exponente 2. Mantisa `100…` → `1,1 × 2²` = `110₂` = 6. Resultado: **−6**. Coincide con el alumno.

</details>
</details>

<details>
<summary>🔴 <strong>P3 (2022-09 P3)</strong> — En operaciones aritméticas con números binarios sin signo, ¿cuál flag se debe verificar para saber si hubo o no overflow?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El **carry (C)**. El flag V vale para números con signo. (El alumno contestó "V u OF" y fue mal.)

</details>
</details>

<details>
<summary>🔴 <strong>P4 (2022-09 P4)</strong> — Rango de valores en decimal de números binarios de 10 bits en complemento restringido o a la base −1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Complemento restringido = C1: ±(2ⁿ⁻¹ − 1) con n = 10 ⇒ ±(2⁹ − 1) = **[−511; +511]**, con dos representaciones del cero.

⚠ En el índice figura la respuesta del alumno [−1023; 1023] anotada como bien. Con la fórmula de Quiroga y del Script (un bit es de signo) da ±511; ±1023 saldría solo si los 10 bits fueran todos de magnitud. No pude decidirlo con las fuentes: si te toca, escribí la fórmula y aclará qué n usaste.

</details>
</details>

<details>
<summary>🔴 <strong>P5 (2023-03-07 P6)</strong> — Doubleword almacenado en little endian: N: 00h, N+1: 01h, N+2: 40h, N+3: FFh. Exprese en hexa el valor e indique si, tomado como real IEEE 754, corresponde a un número positivo (justificar).</summary>

<details>
<summary><strong>Resolución</strong></summary>

Se arma desde la dirección más alta: **`FF400100h`**.

`FF4` = `1111 1111 0100`: el **bit de signo es 1 ⇒ es negativo** (no es positivo). Además la característica es `11111110` = 254, no 255: es un número normal muy grande en módulo (≈ −2,55 · 10³⁸), no un infinito.

</details>
</details>

Si te fue bien, el siguiente paso son las preguntas de este bloque dentro de los simulacros a ciegas (finales 2024-07-23, 2024-07-30 y 2025-07-29), que esta guía no toca.

---

*Guía generada el 2026-12-10. Fuentes: PPT SNNP clases 1 y 2, Quiroga capítulos 3 y 4 (`C3.pdf`, `C4.pdf`), `Script-U3-2013.pdf`, PDF de tipos de datos fundamentales y unidades, PDF de big y little endian (formato Intel), `final/examenes/INDICE.md` (24 finales) y `final/estrategia.md`. Casos especiales y límites de IEEE 754 según la norma (no figuran en las fuentes de cátedra). Números verificados con Python.*
