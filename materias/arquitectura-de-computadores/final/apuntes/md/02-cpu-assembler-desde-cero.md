# CPU x86 y assembler desde cero

> Fuentes: `fuentes/clases/u08-u09-cpu-assembler/Resumen de las Instrucciones que debo conocer del Capitulo 17 de Angulo.pdf` (hoja de instrucciones que exige la cátedra, 2 p. escaneadas), `Desplazamiento y Rotacion de bits.pdf` (5 p.), `Guia capitulo17 y MMPA.doc v5.docx` (guía de estudio con los "ejercicios típicos de finales"), `Capítulo 07-MMPA.doc` (Angulo: registros y modo real), `Capítulo 17.doc` (Angulo: modos de direccionamiento e instrucciones), `fuentes/clases/u05-u07-logica-reloj/C7 modificado.pdf` (Quiroga: ciclo y formato de instrucción), `final/examenes/INDICE.md` (24 finales) y `final/estrategia.md`. Todos los números verificados con Python. Generado 2026-12-10.
>
> **Cómo usarla:** leé de arriba abajo con papel y lápiz. Cada sección es una **familia de pregunta de final**: idea en criollo → receta → ejemplo guiado → qué dejar escrito. Los **Tu turno** son las preguntas reales de los finales: hacelas en papel y **sin mirar**; la corrección está plegada. En el final no hay ayudamemoria ni calculadora programable: todo esto va de memoria.
>
> **Qué es de la cátedra y qué es mío:** las definiciones, la notación (`segmento:desplazamiento`, "simbólico de máquina", COP/DATA) y los ejercicios salen de las fuentes y de los finales. Son agregados míos las explicaciones en criollo, las tablas de traza, los ejemplos guiados marcados como "propio" y las reglas mnemotécnicas. Las respuestas marcadas `(R: …)` en los finales son oficiales; las de alumnos las rehice todas y aviso con ⚠ cuando no coinciden.

---

> **🧭 Ruta corta (si vas contra reloj)** — núcleo ≈ 5 h de las ≈ 8 h del bloque
>
> - **Leyenda:** 🔴 familia que se repite cambiando números (obligatorio) · 🟠 pregunta de una línea que se repite (leer la respuesta y memorizarla) · ⚪ rareza (opcional).
> - **Orden por rendimiento:** §2 dirección física (30 min) → §9 rotaciones (60 min) → §8 trazar un código (60 min) → §4 IP y §3 pila (40 min) → §5 tamaño y código de máquina (40 min) → §6 modos (30 min) → §1 registros (20 min) → §7 CMP y saltos (30 min) → §10 preguntas sueltas (10 min) → Resumen.
> - **Tu turno obligatorios (🔴):** 2.A a 2.C · 3.A a 3.C · 4.A a 4.C · 5.A a 5.C · 8.A y 8.B · 9.A a 9.D. El resto son de leer la respuesta.
> - **Para sacar 3 de las 4 o 5 preguntas del bloque alcanza con:** la cuenta `segmento × 10h + desplazamiento` eligiendo bien el registro (§2), mover bits de a uno sin confundir ROL con RCL ni SHR con SAR (§9), la tabla de traza (§8) y la regla "IP ya apunta a la siguiente" (§4).
> - **Reservado:** los finales 2024-07-23, 2024-07-30 y 2025-07-29 no aparecen resueltos acá; quedan para el simulacro a ciegas.

## 0. Qué te toman

El bloque "CPU y assembler" es el **27 % del final: 4 o 5 de las 16 preguntas**. Son preguntas cortas, sin puntaje parcial: o está el número exacto o no suma. Frecuencias sobre los 24 finales del `INDICE.md` (ítems / finales en los que aparece):

| Familia | Qué te piden | Ejemplos | Frecuencia | Sección |
|---|---|---|---|---|
| **Trazar un código** | Valor final de AX/BX (o de una posición de memoria) tras 3 a 8 instrucciones `MOV/ADD/SUB/INC/DEC/XOR/JZ/JMP/LOOP` | 2021-12-09 P19, 2023-03-07 P16, 2023-07 P1 y P9, 2024-12-03 P6–P7, 2024-12-10 B1 | **≈ 13 ítems / 11 finales** (tag `#Assembler`: 29 / 15) | §8 |
| **Dirección física en modo real** | Segmentada y física del operando (`DS`), de la instrucción (`CS:IP`) o de la pila (`SS:SP`) | 2022-09 P9, 2023-03-07 P14, 2024-12-03 P2 y P5, sin-fecha-2 B2 | **12 / 11** | §2 |
| **Rotaciones y desplazamientos** | Un byte en hexa + `ROR`/`ROL`/`RCR`/`SAR`: resultado en hexa y carry. Clásico: "un ROR y dos ROL" | 2022-05 C3, 2023-07 P3, 2023-12-19 P6, 2024-12-03 P1, 2025-02-10 P9 | **12 / 10** | §9 |
| **CMP, banderas y salto condicional** | Qué valor tenía AH si `CMP AH,n` dejó ciertos flags; diferencia CMP/SUB; escribir el salto | 2023-07 P7, 2024-02-27 P6, 2025-02-10 P11, 2026-02-24 P13–P14 | **≈ 11 / 9** | §7 |
| **Modo de direccionamiento** | Decir el modo de una instrucción dada, o definir inmediato / de registro; base + índice × escala | 2023-03-07 P12, sin-fecha A5, sin-fecha-2 A5, 2026-02-24 P4 | **15 / 11** | §6 |
| **Registros y sus nombres** | Contador (ECX/CX/CH/CL), IP/EIP, SP y BP, SI y DI, FS y GS | 2022-05 A3, 2023-12-19 P7, 2025-02-10 P6 y P8, sin-fecha A4 | **18 / 12** | §1 |
| **Tamaño y código de máquina** | Bytes de una instrucción (dirección siguiente − dirección actual), COP y DATA, little endian | 2021-12-09 P16, 2024-12-03 P3–P4, sin-fecha B3, 2025-02-11 P13–P16 | **13 / 8** | §5 |
| **IP tras un salto / INT + IRET** | IP si el salto no se toma (o se toma); a dónde vuelve IRET | 2022-05 B3, 2023-07 P6 y P8, 2024-12-10 B3, sin-fecha-3 P15 | **≈ 7 / 6** (tag `#SaltosIP`: 12 / 10) | §4 |
| **Pila: PUSH/POP y SP** | SP después de PUSH o POP; cima de la pila en segmentada y física; "¿qué estructura guarda la dirección de retorno?" | 2022-09 P10, 2023-03-07 P8 y P14, sin-fecha-2 B2 | **11 / 9** | §3 |
| Sueltas (UC, HLT, NEG, DIV por cero) | Una línea | 2021-12-09 P6 y P11, 2024-12-03 P8, 2025-02-11 P7 | ≈ 6 / 5 | §10 |

**Lectura rápida:** nunca te piden *escribir* un programa. Te piden **seguir** 3 a 8 instrucciones con los registros dados, **mover bits** de un byte, y **sumar dos hexadecimales** (segmento corrido un lugar + desplazamiento). Todo lo demás son definiciones de una línea que se repiten textuales.

## 1. Los registros: quién es quién (🟠, 18 ítems)

### 1.1 La idea

La CPU tiene unas pocas "cajitas" internas (registros) donde guarda lo que está usando. Cada una tiene un nombre fijo y un trabajo preferido. En el final te preguntan el nombre o el trabajo, nunca los dos difíciles a la vez.

**Registros de cálculo (generales).** Cada uno se puede mirar en 32, 16 u 8 bits. La "E" adelante significa *extendido* (32 bits); la "X" es el de 16; "H" y "L" son el byte alto y el bajo de esos 16:

| 32 bits | 16 bits | byte alto | byte bajo | Nombre y uso (hoja de la cátedra) |
|---|---|---|---|---|
| `EAX` | `AX` | `AH` | `AL` | **Acumulador**: aritmética y lógica |
| `EBX` | `BX` | `BH` | `BL` | **Base**: puntero a datos |
| `ECX` | `CX` | `CH` | `CL` | **Contador**: `LOOP`, cantidad de desplazamientos |
| `EDX` | `DX` | `DH` | `DL` | **Datos**: multiplicación, división, E/S |

Ejemplo: si `DX = AB00`, entonces `DH = AB` y `DL = 00`. Si `CX = 000A`, `CH = 00` y `CL = 0A`.

**Registros punteros e índices** (solo 32 y 16 bits, no se parten en bytes):

| 32 / 16 bits | Nombre | Para qué |
|---|---|---|
| `ESP` / `SP` | Puntero de pila | Desplazamiento de la **cima** de la pila dentro del segmento `SS`. Lo mueven `PUSH`, `POP`, `CALL`, `RET`, `INT`, `IRET` |
| `EBP` / `BP` | Puntero base de la pila | Acceder a datos que están **adentro** de la pila sin tocar `SP` |
| `ESI` / `SI` | Índice fuente | Direccionamiento **indexado** (recorrer vectores y cadenas) |
| `EDI` / `DI` | Índice destino | Ídem, del lado destino |
| `EIP` / `IP` | **Puntero de instrucción** (contador de programa) | Desplazamiento de la **próxima** instrucción dentro del segmento `CS`. 16 bits (`IP`) en modo real, 32 (`EIP`) en modo protegido. El programador no lo escribe directamente: lo cambian los saltos, las llamadas y las interrupciones |

**Registros de segmento** (seis, **todos de 16 bits**):

| Registro | Segmento | Su desplazamiento sale de… |
|---|---|---|
| `CS` | Código | `IP` / `EIP` |
| `SS` | Pila | `SP` / `ESP` (y `BP` / `EBP`) |
| `DS` | Datos (el que se usa si no se aclara otro) | el operando de la instrucción (p. ej. el `2000` de `[2000]`) |
| `ES`, `FS`, `GS` | Datos "extra" | ídem |

- En **modo real** el registro de segmento contiene la **base** de la dirección segmentada (§2). En **modo protegido** contiene el **selector** (índice a la tabla de descriptores): eso es de la guía de segmentación.
- `FS` y `GS`: **16 bits**, son segmentos de datos adicionales (aparecen a partir del 386). Sirven para acceder a más segmentos de datos sin tener que recargar `DS`.

**Registro de estado** (`EFLAGS`, banderas): `Z` cero, `S` signo, `C` acarreo, `V`/`O` desbordamiento, más `I` (habilita interrupciones) y `D`. El debug de la cátedra las muestra con dos letras: `NV` (no overflow) / `OV`, `PL` (plus, S=0) / `NG`, `NZ` (no zero) / `ZR`, `NC` (no carry) / `CY`.

### 1.2 Qué dejar escrito

La palabra exacta que pide la pregunta. Si dice "todos los nombres", van **todos**: `ECX, CX, CH, CL`. Si dice "de cuántos bits", va el número: `IP` de 16, `EIP` de 32.

### Tu turno 1 (leer y memorizar)

<details>
<summary>🟠 <strong>1.A</strong> — 2022-05 A3 · 2025-02-10 P6: ¿cómo se denomina el registro "contador" de los registros de cálculo? ¿Qué registro guarda el contador de un loop?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`CX` (en 32 bits, `ECX`). Es el que decrementa `LOOP`. (R oficial 2025-02-10: CX.)

</details>
</details>

<details>
<summary>🟠 <strong>1.B</strong> — 2023-12-19 P7: poner TODOS los nombres que puede tomar el registro contador en arquitectura de 32 bits.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`ECX` (32 bits), `CX` (16 bits bajos), `CH` (byte alto de CX) y `CL` (byte bajo). Coincide con lo que contestó el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>1.C</strong> — sin-fecha A4: registro que actúa como "contador de programa" o "puntero de instrucción" y de cuántos bits puede constar. · 2021-12-09 P14: un registro EIP… (completar).</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`IP` de 16 bits, `EIP` de 32 (R oficial). `EIP` "aloja el valor del campo **desplazamiento** de algunas direcciones virtuales" (R oficial): las de código, `CS:EIP`.

</details>
</details>

<details>
<summary>🟠 <strong>1.D</strong> — sin-fecha-2 A2: nombre dos registros de CPU que se usen en el campo desplazamiento de una dirección virtual. · 2021-12-09 P12: el desplazamiento para acceder a un dato de la pila (LIFO) es…</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`EIP` (código) y `ESP` (pila) (R oficial). Para la pila: `ESP` (R oficial). También valen `EBP`, `ESI`, `EDI`.

</details>
</details>

<details>
<summary>🟠 <strong>1.E</strong> — 2025-02-10 P8: registros que se usan para desplazarse en una pila. · 2024-12-03 P9: ¿es verdad que existen solo dos registros para determinar el campo desplazamiento cuando se accede a una estructura alojada en el segmento SS? Si es afirmativo, indique cuáles.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

2025-02-10 (R oficial): `SS`, `SP`, `BP`. `SS` da la base; `SP` y `BP` el desplazamiento.

2024-12-03: **sí**, son `SP` (cima de la pila) y `BP` (puntero base, para leer datos de adentro de la pila); en 32 bits `ESP` y `EBP`. Angulo: "los registros apuntadores ESP y EBP sirven para controlar el direccionamiento de la pila". Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>1.F</strong> — 2023-12 (1er llamado) P2: ¿cuántos bits tienen FS y GS y para qué sirven? · sin-fecha A3: finalidad de los registros de segmento en modo real y en modo protegido. · sin-fecha-2 A4: ¿cómo se denominan los registros que se pueden usar como registros "base"?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

- `FS` y `GS`: 16 bits; registros de segmento de datos "extra" (como `ES`): permiten tener más segmentos de datos activos sin cambiar `DS`.
- sin-fecha A3 (R oficial): en modo real contienen la **base** de la dirección segmentada; en modo protegido, el **selector**.
- sin-fecha-2 A4 (R oficial): **registros de segmento**.

</details>
</details>

<details>
<summary>🟠 <strong>1.G</strong> — sin-fecha-2 A3: finalidad de los registros SI y DI en modo real.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Direccionamiento **indexado** (R oficial): son los registros índice (fuente y destino) para recorrer vectores y cadenas.

</details>
</details>

**Variantes sin datos o de otro bloque:** 2025-02-18 P8 (registros donde se define modo real/protegido y paginación: son los registros de **control**, `CR0` y compañía; va con la guía de memoria) · 2025-02-11 P3 (¿algún registro direcciona la caché?: va con la guía de caché).

---

## 2. Dirección segmentada y dirección física en modo real (🔴, 12 ítems en 11 finales)

### 2.1 La idea

En modo real la memoria es de 1 MB: las direcciones físicas tienen **20 bits = 5 dígitos hexa**. Pero los registros son de 16 bits (4 dígitos). Solución: toda dirección se escribe con **dos** números de 16 bits,

```
segmento : desplazamiento        p. ej.   C200:2000
```

y la CPU los combina así:

$$
\text{Dirección física} = \text{Registro de segmento}\times 10_{h} + \text{Desplazamiento}
$$

Multiplicar por `10h` (16 en decimal) en hexa es **agregarle un 0 a la derecha** al segmento. Después se suma el desplazamiento, en hexa.

### 2.2 Receta

**Paso 1 — ¿qué me piden ubicar?** Eso decide el par de registros:

| Lo que busco | Segmento | Desplazamiento |
|---|---|---|
| La **instrucción** (la próxima a ejecutar) | `CS` | `IP` |
| El **dato / operando** en memoria, `[xxxx]` | `DS` | el número entre corchetes |
| La **cima de la pila** | `SS` | `SP` |

**Paso 2 — segmentada:** escribí `segmento:desplazamiento`.

**Paso 3 — física:** segmento con un `0` agregado a la derecha + desplazamiento. Sumá en columnas, en hexa (A=10 … F=15; si pasa de 15, restá 16 y llevate 1).

**Paso 4 —** el resultado tiene **5 dígitos**. Si te dio 4 o 6, revisá.

### Ejemplo guiado 1 (guía de la cátedra, "ejercicios típicos de finales")

`3BB0:0103 MOV AX,[35B0]`, con `DS = AB55`. Dirección física del operando.

**Paso 1.** El operando es `[35B0]`: un dato en memoria → segmento `DS`, desplazamiento `35B0`. (El `3BB0:0103` de la izquierda es dónde está la **instrucción**: no se usa para el dato.)

**Paso 2.** Segmentada: `AB55:35B0`.

**Paso 3.**

```
  AB550      (AB55 con un 0 a la derecha)
+  35B0
-------
  AEB00      0+0=0 · 5+B=16 → 0 y me llevo 1 · 5+5+1=B · B+3=E · A
```

**Respuesta:** `AEB00` (coincide con la R oficial de sin-fecha-2 B2 a).

### Ejemplo guiado 2 (guía de la cátedra): la instrucción que se está ejecutando

Registros `CX=000A BX=0B01 IP=0008 CS=0032 SS=0090 SP=4532`. Dirección segmentada de la instrucción.

Instrucción → `CS:IP` = `0032:0008`. Física: `00320 + 0008 = 00328`.

### 2.3 Qué dejar escrito

Las dos cosas si las piden: segmentada `XXXX:XXXX` y física de 5 dígitos. Una línea con la cuenta alcanza.

### Tu turno 2

<details>
<summary>🔴 <strong>2.A</strong> — 2024-12-03 P5 (con el estado CS=0CA5 DS=0E00 SS=0CA5 SP=0C00): dirección física donde se almacena en memoria el operando de MOV BX,[0500].</summary>

<details>
<summary><strong>Resolución</strong></summary>

Operando en memoria → `DS:0500` = `0E00:0500`.

```
  0E000
+  0500
-------
  0E500
```

**Respuesta:** `0E500`.

</details>
</details>

<details>
<summary>🔴 <strong>2.B</strong> — 2024-12-03 P2 (mismo estado): dirección segmentada y física donde se encuentra el primer byte de la instrucción JZ 0310, que en el listado figura en 0CA5:02F6.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Instrucción → está en el segmento de código. Segmentada: `0CA5:02F6` (la da el listado).

```
  0CA50
+  02F6
-------
  0CD46      0+6=6 · 5+F=20 → 4 y me llevo 1 · A+2+1=D · C · 0
```

**Respuesta:** `0CA5:02F6`, física `0CD46`. (El desplazamiento `02F6` está marcado como dudoso en la foto; el método no cambia.)

</details>
</details>

<details>
<summary>🔴 <strong>2.C</strong> — 2023-07 P12: dirección segmentada 1530:0200, instrucción MOV [BX + SI*4],AX: indique la dirección física.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Con lo que quedó del enunciado (reconstruido de memoria) lo único calculable es la física de `1530:0200`:

```
  15300
+  0200
-------
  15500
```

**Respuesta:** `15500` (coincide con el alumno). Ojo: esa es la dirección de la **instrucción**. La del operando destino sería `DS × 10h + (BX + SI × 4)` y haría falta conocer `DS`, `BX` y `SI`, que el relato no trae.

</details>
</details>

<details>
<summary>🔴 <strong>2.D</strong> — sin-fecha-3 P4: modo real, DS=2000H; el código nativo de la instrucción es "A400002" (dudoso) y el COP es de 8 bits: ¿cuál es la dirección física?</summary>

<details>
<summary><strong>Resolución (con un dato dudoso)</strong></summary>

El COP ocupa 8 bits = el primer byte, `A4`. Lo que sigue es el campo de dirección, guardado en **little endian** (§5): si el código es `A4 00 02`, el desplazamiento es `0200`.

```
  20000
+  0200
-------
  20200
```

**Respuesta:** `20200`, **suponiendo** que el código era `A40002`. El relato trae 7 dígitos hexa (`A400002`), que no forman bytes enteros: no se puede asegurar el desplazamiento. El método sí: sacar el COP, dar vuelta los bytes que quedan, y `DS × 10h +` eso.

</details>
</details>

**Variantes sin datos:** 2024-02-21 P6 ("dar la dirección lógica de la próxima instrucción con los datos de distintos registros": es `CS:IP`) · 2025-12-02 P12 ("sacar la dirección física del dato y de una instrucción": `DS × 10h + desplazamiento` y `CS × 10h + IP`). La familia `MOV AX,[dir]` con todos los registros dados está en el **Checkpoint**.

---

## 3. La pila: PUSH, POP y el registro SP (🔴, 11 ítems en 9 finales)

### 3.1 La idea

La pila es una zona de memoria (el segmento `SS`) que funciona como una pila de platos: lo último que entra es lo primero que sale (**LIFO**). `SP` guarda el desplazamiento de la **cima**. La pila **crece hacia direcciones más bajas**:

- `PUSH origen`: **resta** a `SP` y después guarda el dato en la cima. (Hoja de la cátedra: `DEC SP, [SP] := Source`.)
- `POP destino`: saca el dato de la cima y después **suma** a `SP`. (`Dest := [SP], INC SP`.)

En modo real se apilan **palabras de 16 bits = 2 bytes**, así que `SP` se mueve **de a 2**:

```
PUSH AX   →   SP = SP − 2
POP  AX   →   SP = SP + 2
```

Para qué se usa (preguntas de definición): resguardar el contenido de los registros de CPU, guardar la **dirección de retorno** en `CALL`/`INT` para que `RET`/`IRET` la recuperen, y restaurar los registros de una tarea.

### 3.2 Receta

1. ¿`PUSH` o `POP`? PUSH resta 2, POP suma 2 (por cada uno).
2. Cuenta en hexa sobre `SP`. Cuidado con el "pido prestado": `F000 − 2 = EFFE`.
3. Si piden la dirección: segmentada `SS:SP` (con el SP **nuevo**) y física `SS × 10h + SP` (§2).

### Ejemplo guiado 3 (guía de la cátedra, R oficial en sin-fecha-2 B2 b)

`SS = 3700`, `SP = FFFE`. Dirección segmentada del byte vacío de la pila luego de un PUSH.

**Paso 1.** PUSH → `SP = FFFE − 2 = FFFC`.

**Paso 2.** Segmentada: `SS:SP` = `3700:FFFC`. (Física: `37000 + FFFC = 46FFC`.)

**Respuesta (R oficial):** `3700:FFFC`.

> **Cómo lo nombra la cátedra:** la resolución oficial llama "byte vacío de la pila" a lo que apunta `SS:SP` después del PUSH. No lo discutas: cuando pregunten por "el byte vacío" o "la cima", la respuesta es `SS:SP` con el SP ya actualizado.

### 3.3 Qué dejar escrito

El valor nuevo de `SP` en hexa de 4 dígitos y, si la piden, la dirección `SS:SP`. Una línea: "PUSH resta 2: `F000 − 2 = EFFE`".

### Tu turno 3

<details>
<summary>🔴 <strong>3.A</strong> — 2023-03-07 P14: los registros de pila son SS=073F y SP=FAF0. Dirección segmentada y física de la cima de la pila luego de una instrucción POP.</summary>

<details>
<summary><strong>Resolución</strong></summary>

POP **suma** 2: `SP = FAF0 + 2 = FAF2`.

Segmentada: `073F:FAF2`.

```
  073F0
+  FAF2
-------
  16EE2      0+2=2 · F+F=30 → E y me llevo 1 · 3+A+1=E · 7+F=22 → 6 y me llevo 1 · 0+1=1
```

**Respuesta:** `073F:FAF2`, física `16EE2`.

</details>
</details>

<details>
<summary>🔴 <strong>3.B</strong> — 2024-12-10 B1 b: registros CX=000A BX=0B0A IP=0008 CS=0032 SS=0090 SP=4532. Dirección segmentada que apunta al byte vacío de la pila.</summary>

<details>
<summary><strong>Resolución</strong></summary>

No hay PUSH ni POP: `SP` no cambia. Con el criterio de la cátedra (Ejemplo guiado 3), el byte vacío es el que apunta `SS:SP`:

**Respuesta:** `0090:4532` (física `00900 + 4532 = 04E32`).

⚠ No hay resolución oficial de este ítem. Si el enunciado hubiera dicho "luego de un PUSH", sería `0090:4530`.

</details>
</details>

<details>
<summary>🔴 <strong>3.C</strong> — 2024-12-03 (bloque P2–P7, SS=0CA5, SP=0C00): el código ejecuta un PUSH AX. ¿Cuánto vale SP después y cuál es la dirección física de la cima? (pregunta armada sobre el código real; no figura como ítem)</summary>

<details>
<summary><strong>Resolución</strong></summary>

`SP = 0C00 − 2 = 0BFE`. Cima: `0CA5:0BFE`, física `0CA50 + 0BFE = 0D64E`.

</details>
</details>

<details>
<summary>🟠 <strong>3.D</strong> — Definiciones. 2023-03-07 P8: estructura de datos que se usa para resguardar la dirección de retorno cuando se ejecuta RET o IRET. · sin-fecha A1: estructura que resguarda el contenido de los registros de CPU. · sin-fecha-2 A1: ¿desde qué lugar se extraen los valores que permiten restaurar los registros de CPU para una tarea entrante?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Las tres: la **pila** (stack) (R oficial en sin-fecha y sin-fecha-2).

</details>
</details>

**Variantes sin datos:** 2023-12 (1er llamado) P4 ("cuando se llama a una INT, ¿qué queda almacenado en la pila?": la dirección de retorno, o sea `CS` e `IP`, y el registro de banderas; el detalle va con la guía de interrupciones). El ítem 2022-09 P10 (SP después de `PUSH AX`) está en el **Checkpoint**.

---

## 4. El registro IP: qué instrucción sigue (🔴, ≈ 7 ítems en 6 finales)

### 4.1 La idea

La unidad de control repite siempre el mismo ciclo: **busca** la instrucción a la que apunta `CS:IP` (fase *fetch*), la **ejecuta** (fase *execute*) y vuelve a empezar. Mientras busca la instrucción, `IP` avanza tantos bytes como ocupa esa instrucción. Consecuencia que vale puntos:

> Mientras una instrucción se ejecuta, **IP ya apunta a la siguiente**: `IP nuevo = IP + tamaño de la instrucción`.

Un salto lo único que hace es **pisar IP** con otro valor.

### 4.2 Receta

| Instrucción | IP después |
|---|---|
| Cualquiera que no salta | `IP + tamaño` |
| `JMP destino` (incondicional) | `destino` |
| Salto condicional (`JZ`, `JC`, `JS`…) y la condición **se cumple** | `destino` |
| Salto condicional y la condición **no** se cumple | `IP + tamaño` (sigue de largo) |
| `INT n` … y después `IRET` | vuelve a la instrucción **siguiente** al `INT`: `IP del INT + tamaño del INT`, con el mismo `CS` |

Para saber si la condición se cumple, mirá la bandera (§7): `JZ` salta si `Z=1`, `JC` si `C=1`, `JS` si `S=1`.

### Ejemplo guiado 4 (propio)

`IP = 0200` apunta a `JC 0350`, que ocupa 2 bytes.

- Si `C = 1` (se cumple): `IP = 0350`.
- Si `C = 0` (no se cumple): `IP = 0200 + 2 = 0202`.

### Ejemplo guiado 5 (propio): INT + IRET

`1A00:0040 INT 10`, la instrucción ocupa 2 bytes. Al ejecutarse `INT`, la CPU guarda en la pila la dirección de retorno (`CS = 1A00`, `IP = 0042`) y salta a la rutina de atención. El `IRET` del final de la rutina recupera esos valores: `CS = 1A00`, `IP = 0042`.

### 4.3 Qué dejar escrito

El valor de IP (4 dígitos hexa) y media línea de por qué: "no salta → IP + 3" o "S=1 → salta".

### Tu turno 4

<details>
<summary>🔴 <strong>4.A</strong> — 2023-07 P6: la siguiente instrucción es JZ 0100, el IP apunta a 0500 y la instrucción pesa 3 bytes. Si el salto NO se ejecuta, ¿qué valor tiene IP?</summary>

<details>
<summary><strong>Resolución</strong></summary>

No salta → sigue de largo: `IP = 0500 + 3 = 0503`. Coincide con el alumno. (Si hubiera saltado: `0100`.)

</details>
</details>

<details>
<summary>🔴 <strong>4.B</strong> — sin-fecha-3 P15: INT # alojado en 3245:0020 y ocupa 2 bytes. Valor de CS e IP luego de la ejecución de IRET.</summary>

<details>
<summary><strong>Resolución</strong></summary>

IRET vuelve a la instrucción siguiente al INT: `CS = 3245` (no cambia), `IP = 0020 + 2 = 0022`.

</details>
</details>

<details>
<summary>🔴 <strong>4.C</strong> — 2024-12-10 B3: AB55:0103 INT 2 genera el código de máquina CD02. a) ¿Con qué se asocia el número 2 en relación con la IDT o tabla de vectores? Inferir el código de INT 3. b) Expresar verbalmente a qué dirección se salta. c) Con la cantidad de bytes del código de máquina, dirección segmentada de la instrucción a la que se retorna luego del IRET.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** El 2 es el **número de vector** (el número de entrada de la tabla de vectores de interrupción / IDT) donde está guardada la dirección de la rutina de servicio. En `CD02`, `CD` es el código de operación de `INT` y `02` el número: `INT 3` → `CD03`.

**b)** Se salta a la dirección de la rutina de atención (servicio) de la interrupción, que es la que está almacenada en la entrada 2 de la tabla de vectores.

**c)** `CD02` son 2 bytes → se retorna a `AB55:0103 + 2` = **`AB55:0105`**.

</details>
</details>

<details>
<summary>🔴 <strong>4.D</strong> — 2022-05 B3: con AX=000A, BX=000B, IP=0103, se ejecutó CMP AX,BX. Valor de IP si la próxima instrucción a ejecutar es JS 010A (jump on sign).</summary>

<details>
<summary><strong>Resolución</strong></summary>

`CMP AX,BX` hace `000A − 000B = FFFF` (sin guardarlo): resultado negativo → `S = 1`. `JS` salta si `S = 1` → **`IP = 010A`**. Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>4.E</strong> — 2023-12-19 P8: CX=000A, AX=0000, IP=0100. ¿Qué registros afecta cada instrucción? a) JC 0200 (con el carry en 1), b) SUB CX,AX.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** `JC` salta si `C=1`: se cumple → afecta solo a **IP**, que pasa a `0200`. Los saltos no tocan las banderas (hoja de la cátedra: "flags remain unchanged").

**b)** `SUB CX,AX`: `CX = 000A − 0000 = 000A`. Afecta al registro destino **CX** (aunque el valor quede igual), al **registro de banderas** (`Z=0, S=0, C=0, V=0`) y a **IP**, que avanza al tamaño de la instrucción. `AX` no cambia.

</details>
</details>

<details>
<summary>🟠 <strong>4.F</strong> — 2021-12-09 P1: una instrucción de salto condicionado… (completar).</summary>

<details>
<summary><strong>Respuesta</strong></summary>

"…requiere de una consulta al registro de estado o registro de banderas" (R oficial).

</details>
</details>

El ítem 2023-07 P8 (`INT 32` + IRET) está en el **Checkpoint**.

---

## 5. Tamaño de la instrucción y código de máquina (🔴, 13 ítems en 8 finales)

### 5.1 La idea

Una instrucción en "simbólico de máquina" (assembler), por ejemplo `MOV BX,0030`, se guarda en memoria como bytes: el **código de máquina** `BB 30 00`. Tiene dos campos:

- **Código de operación (COP, OpCode, "verbo"):** dice *qué* hacer y con qué registros. Acá `BB` = "mover un inmediato de 16 bits a BX".
- **Campo DATA (referencia a dato):** el dato inmediato o la dirección. Acá `30 00`.

Los datos y direcciones de más de un byte se guardan en **little endian**: primero el byte **bajo**. Por eso `0030` aparece como `30 00`, y `[0200]` como `00 02`.

### 5.2 Receta

**Tamaño de una instrucción** (te dan un listado con direcciones):

$$
\text{tamaño} = \text{dirección de la instrucción siguiente} - \text{dirección de esta instrucción}
$$

Si una de las dos está en física y la otra en segmentada, pasá las dos a física (§2) y restá.

**Cuántos bytes son de COP y cuántos de DATA:** el DATA mide lo que mide el dato o la dirección que se ve en el assembler (`0030` o `[0200]` → 2 bytes; `C8` → 1 byte). El COP es el resto: `COP = tamaño − DATA`.

**Escribir el código de máquina:** COP, y después el dato **dado vuelta de a bytes**. `0310` → `10 03`.

**Leer un código de máquina:** separá el COP; los bytes que quedan, dalos vuelta. `05 01 10` → COP `05`, dato `1001`.

### Ejemplo guiado 6 (guía de la cátedra): un programa completo

```
0C98:0100 90          NOP
0C98:0101 A10002      MOV  AX,[0200]
0C98:0104 BB3000      MOV  BX,0030
0C98:0107 01D8        ADD  AX,BX
0C98:0109 A30003      MOV  [0300],AX
0C98:010C CD20        INT  20
```

| Pregunta de la guía | Respuesta |
|---|---|
| Tamaño total del código | Empieza en `0100`; la última instrucción está en `010C` y mide 2 → termina en `010D`. Son `010E − 0100 = 0E` = **14 bytes** (1+3+3+2+3+2) |
| `MOV BX,0030`: tamaño, bits de DATA y de COP | `0107 − 0104` = **3 bytes**. DATA = `0030` = 2 bytes = **16 bits** (guardado `30 00`). COP = `BB` = 1 byte = **8 bits** |
| ¿Qué instrucciones acceden a memoria? | Las que tienen corchetes: `MOV AX,[0200]` (lee) y `MOV [0300],AX` (escribe) |
| Dirección de la instrucción `MOV [0300],AX` | `0C98:0109` → `0C980 + 0109` = **`0CA89`** |
| Valor de AX y BX tras las dos primeras `MOV` | `BX = 0030`. `AX` = la palabra guardada en `DS:0200` (el enunciado no dice qué hay ahí) |

### Ejemplo guiado 7 (guía de la cátedra): COP de 2 bytes

```
0CED:0100 8A260002    MOV AH,[0200]
0CED:0104 8A3E0102    MOV BH,[0201]
0CED:0108 00FC        ADD AH,BH
0CED:010A 88260202    MOV [0202],AH
```

- La primera ocupa `0104 − 0100` = **4 bytes**. DATA = `[0200]` = 2 bytes (`00 02`). COP = los otros 2: **`8A26`**.
- Los corchetes significan "el contenido de la posición de memoria": `0200` es una **dirección** (desplazamiento dentro de `DS`), no un dato. Es una instrucción de **transferencia**, modo **directo** (§6).
- El campo DATA aparece "invertido de a byte" (`0002` en lugar de `0200`) por el **little endian**.
- El COP cambia entre la 1 y la 2 (`8A26` → `8A3E`) porque cambia el **registro** destino (AH → BH): el registro está codificado adentro del COP. Entre la 1 y la 4 (`8A` → `88`) cambia el **sentido** de la transferencia (memoria → registro contra registro → memoria).
- Registro destino `AH`: en 16 bits es parte de `AX`, en 32 de `EAX`.

### 5.3 Qué dejar escrito

"N bytes: X de código de operación y Y de dato/dirección". Y el código de máquina separado en bytes: `B4 10 03`.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A</strong> — sin-fecha B3: AB55:0103 MOV AX,[AAAA]. Si la instrucción siguiente está en la dirección física AB656, ¿cuál es el tamaño de la instrucción y cuántos bytes corresponden al código de operación?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Física de esta instrucción: `AB550 + 0103 = AB653`. Tamaño: `AB656 − AB653` = **3 bytes**. DATA = `[AAAA]` = 2 bytes → COP = **1 byte**. (R oficial: 3 bytes; 1 de código de operación.)

</details>
</details>

<details>
<summary>🔴 <strong>5.B</strong> — sin-fecha-2 B2 c: 3BB0:0103 MOV AX,[35B0]. Si la instrucción siguiente está en la física 3BC07, tamaño de la instrucción y bytes del código de operación.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`3BB00 + 0103 = 3BC03`. Tamaño: `3BC07 − 3BC03` = **4 bytes**. DATA = `35B0` = 2 bytes → COP = **2 bytes**. (R oficial: 4 bytes; 2 de código de operación y 2 de referencia al dato `35B0`.)

Moraleja: la **misma** instrucción puede aparecer con 3 o 4 bytes según el enunciado. No lo sepas de memoria: **restá las direcciones**.

</details>
</details>

<details>
<summary>🔴 <strong>5.C</strong> — 2024-12-03 P3 y P4: en el listado, JZ 0310 está en 0CA5:02F6 y la instrucción siguiente en 0CA5:02F9. P3) Tamaño de la instrucción y cuántos bytes corresponden al código de operación y al operando. P4) Suponiendo que el código de operación del salto condicionado a Z=1 es B4, escriba la instrucción en código de máquina (las direcciones van en little endian).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**P3)** `02F9 − 02F6` = **3 bytes**: operando `0310` = 2 bytes, código de operación = 1 byte.

**P4)** COP `B4` + `0310` en little endian (`10 03`) → **`B4 10 03`**.

(Las direcciones `02F6` y `02F9` están marcadas como dudosas en la foto; con el COP de 1 byte que da el propio P4 y la dirección de 2 bytes, los 3 bytes cierran.)

</details>
</details>

<details>
<summary>🔴 <strong>5.D</strong> — 2021-12-09 P16: se ejecuta mov ax,0110h y luego la instrucción de código 050110H (en el IR), que deja en ax el word 1111H. ¿Qué afirmaciones son verdaderas?</summary>

<details>
<summary><strong>Resolución</strong></summary>

`05 01 10`: COP = `05`; DATA = `01 10` en memoria → dado vuelta, `1001h`. Para pasar de `0110h` a `1111h` hay que **sumar** `1001h` → la instrucción es `add ax,1001H`. `0110 + 1001 = 1111`, no se pasa de 16 bits → carry 0.

**Verdaderas (R oficial):** la instrucción es `add ax,1001H`; el campo DATA del IR es `1001H`; el código de operación es `05H`; el carry queda en 0.

</details>
</details>

<details>
<summary>🔴 <strong>5.E</strong> — 2025-02-11 P13 a P16: MOV reg1,reg2 y MOV reg2,reg1 corresponden a 010101100010011100100001 y 010101100010011100010010. Formato: Verbo 16 bits / Registro fuente 4 bits / Registro destino 4 bits. P13) Modo de direccionamiento del operando a mover. P14) Valor hexadecimal del verbo. P15) Valor binario que identifica a reg1 y a reg2. P16) Si el formato es variable como en IA x86, ¿cuántos bytes ocupa RET si el set tiene 65536 instrucciones diferentes?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Separo los 24 bits en 16 + 4 + 4:

```
MOV reg1,reg2 :  0101 0110 0010 0111 | 0010 | 0001
MOV reg2,reg1 :  0101 0110 0010 0111 | 0001 | 0010
                 verbo                 fuente destino
```

**P13)** El operando está en un registro → modo **de registro** (directo por registro).

**P14)** `0101 0110 0010 0111` = **`5627h`**.

**P15)** En `MOV reg1,reg2` el destino es reg1 y la fuente reg2: fuente `0010`, destino `0001` → **reg1 = `0001`, reg2 = `0010`**. La segunda instrucción lo confirma (fuente `0001` = reg1, destino `0010` = reg2).

**P16)** 65536 = 2¹⁶ instrucciones → el código de operación necesita 16 bits = 2 bytes. `RET` no tiene operandos → **2 bytes**.

</details>
</details>

<details>
<summary>🟠 <strong>5.F</strong> — 2023-03-07 P16 b (adelanto del Checkpoint, solo la regla): en un listado, MOV CX,−1 está en 0103 y la instrucción siguiente en 0106. ¿Cuántos bytes ocupa?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`0106 − 0103` = 3 bytes (1 de COP + 2 del inmediato `FFFF`).

</details>
</details>

---

## 6. Modos de direccionamiento (🟠, 15 ítems en 11 finales)

### 6.1 La idea

El modo de direccionamiento contesta una sola pregunta: **¿dónde está el operando?** Angulo los agrupa en tres categorías, y la guía de la cátedra abre la tercera:

| Modo | El operando está… | Cómo lo reconocés | Ejemplo de la cátedra |
|---|---|---|---|
| **Inmediato** | en la **misma instrucción** (es una constante, va en el campo DATA) | un número suelto | `MOV AX,0005` |
| **De registro** (directo por registro) | en un **registro de CPU** | solo nombres de registro | `MOV AX,BX` · `INC AX` |
| **Directo a memoria** | en memoria; la instrucción trae su **dirección** | número entre corchetes | `MOV AX,[0400]` |
| **Indirecto por registro** | en memoria; la dirección está en un registro | registro entre corchetes | `MOV AX,[BX]` |
| **Indexado** (base + índice × escala) | en memoria; la dirección se calcula con registros | `SI`/`DI`, sumas y `*` entre corchetes | `MOV AX,[SI*4]` · `MOV [BX+SI*4],AX` |
| **A pila** | en la pila (`SS`) | `PUSH`, `POP`, `[BP]` | `PUSH AX` · `MOV AX,[BP]` |

Regla visual: **sin corchetes** no hay acceso a memoria (inmediato o registro); **con corchetes** el operando está en memoria y lo de adentro es su dirección.

Cuando una instrucción tiene dos operandos, cada uno tiene su modo. Si preguntan "el modo de la instrucción", se contesta por el operando que **no** es un simple registro: `MOV AX,[2000]` → directo; `MOV AX,0005` → inmediato.

### 6.2 La fórmula general (Angulo 17.2)

$$
\text{Dirección} = \text{Reg. Base} + \text{Reg. Índice}\times\text{Factor de Escala} + \text{Desplazamiento}
$$

- **Registro base:** apunta al **comienzo** de la estructura de datos (el inicio del vector). Típico: `EBX`/`BX`, `EBP`.
- **Registro índice:** se mueve **adentro** de la estructura, de elemento en elemento. Típicos: `ESI` y `EDI` (`SI`, `DI`).
- **Factor de escala:** tiene en cuenta el **tamaño del elemento** en bytes. Solo puede valer **1, 2, 4 u 8** (byte, palabra, doble palabra, cuádruple).
- **Desplazamiento:** constante para una dirección conocida.

Ejemplo propio: vector de palabras dobles (4 bytes) que empieza donde apunta `EBX`; el elemento número `ESI` está en `EBX + ESI × 4`.

### 6.3 Qué dejar escrito

El nombre del modo y dónde está el operando: "inmediato: el operando está en la propia instrucción".

### Tu turno 6 (leer y memorizar)

<details>
<summary>🟠 <strong>6.A</strong> — 2023-03-07 P12: indique el modo de direccionamiento de la instrucción INC AX.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**De registro** (directo por registro): el operando está en el registro `AX`. Es el mismo ejemplo que da Angulo (`INC EBX`).

</details>
</details>

<details>
<summary>🟠 <strong>6.B</strong> — sin-fecha A5: ¿dónde se encuentra el operando con direccionamiento inmediato? · sin-fecha-2 A5: ¿a qué hace referencia el modo directo por registro o de registro? · 2025-12-02 P10: daban una definición y era "movimiento inmediato".</summary>

<details>
<summary><strong>Respuesta</strong></summary>

- Inmediato: en la **misma instrucción** (R oficial).
- De registro: el operando se aloja en un **registro de CPU** (R oficial).

</details>
</details>

<details>
<summary>🟠 <strong>6.C</strong> — sin-fecha-2 A6: si el campo EDATA de una instrucción es de 32 bits y aloja un dato (modo inmediato), ¿cuál es el valor máximo entero, en hexadecimal o en potencias de 2?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`2^N − 1` (R oficial): con N = 32, `2³² − 1` = `FFFFFFFF`.

</details>
</details>

<details>
<summary>🟠 <strong>6.D</strong> — 2024-12-10 A1: para la sentencia VECTOR(I) = 3 indique por lo menos 2 registros de CPU que podrían estar implicados en el modo de direccionamiento de su código de máquina.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

Es un acceso a un elemento de un vector → base + índice: un **registro base** (`EBX`/`BX`) que apunta al comienzo de `VECTOR` y un **registro índice** (`ESI` o `EDI`) que lleva la `I`. El 3 es un operando **inmediato**. Sin resolución oficial; alcanza con nombrar dos entre `EBX`, `ESI`, `EDI` (y `DS` como segmento).

</details>
</details>

<details>
<summary>🟠 <strong>6.E</strong> — 2026-02-24 P4: explicar cada parte de "Dirección = Reg Base + Registro Índice × Factor Escala". P5: si con lo anterior se direcciona a 20 elementos, ¿de cuánto sería el factor de escala?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**P4)** Registro base: apunta al comienzo de la estructura de datos. Registro índice: se desplaza dentro de la estructura para llegar a cada elemento. Factor de escala: tamaño del elemento en bytes (1, 2, 4 u 8).

**P5)** ⚠ Con lo que quedó del enunciado (de memoria) no alcanza: el factor de escala depende del **tamaño de cada elemento**, no de cuántos hay. Con 20 elementos el índice va de 0 a 19, y la escala es 1 si son bytes, 2 si son palabras, 4 si son dobles palabras, 8 si son de 8 bytes. Si el enunciado daba el tipo de dato, esa es la respuesta.

</details>
</details>

<details>
<summary>🟠 <strong>6.F</strong> — 2025-02-11 P13: en MOV reg1,reg2, ¿cuál es el modo de direccionamiento del operando a mover?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

De registro (resuelto en 5.E).

</details>
</details>

**Variantes sin datos:** 2023-12 (1er llamado) P14 y 2025-12-02 P9 ("mostraban una instrucción assembler: indicar el modo"): se resuelven con la tabla de §6.1. El modo de `MOV AX,[2000]` (2022-09 P9) está en el **Checkpoint**.

---

## 7. CMP, banderas y saltos condicionales (🔴, ≈ 11 ítems en 9 finales)

El detalle de cómo se calculan `C` y `V` en una suma o resta está en la **guía 01 (números y flags)**. Acá va solo lo que se usa para decidir saltos.

### 7.1 La idea

- `SUB destino,origen` hace `destino = destino − origen` y actualiza las banderas.
- `CMP op1,op2` hace **la misma resta** `op1 − op2`, actualiza las banderas y **tira el resultado**: los operandos quedan como estaban. Por eso "CMP **solo** modifica banderas".
- Los saltos condicionales **consultan** las banderas; no las modifican.

Qué deja `CMP A,B` (o `SUB A,B`):

| Bandera | Vale 1 cuando… | Lectura |
|---|---|---|
| `Z` | el resultado es 0 | `A = B` |
| `C` | hubo que "pedir prestado" | `A < B` mirados **sin signo** |
| `S` | el bit más alto del resultado es 1 | resultado negativo |
| `V` | el resultado no entra como número **con signo** | solo puede pasar si A y B tienen signos distintos |

Quién modifica y quién consulta (hoja de la cátedra):

| | Instrucciones |
|---|---|
| **Modifican** banderas | `ADD`, `SUB`, `CMP`, `INC`, `DEC` (estas dos no tocan `C`), `NEG`, `AND`, `OR`, `XOR`, desplazamientos y rotaciones; directas: `STC`, `CLC`, `STI`, `CLI` |
| **Consultan** banderas | saltos condicionales (`JZ`, `JNZ`, `JC`, `JNC`, `JS`, `JO`…), `ADC` y `SBB` (usan `C`), `RCL` y `RCR` (meten `C` en el registro) |
| **No tocan** banderas | `MOV`, `PUSH`, `POP`, `NOT`, `JMP` y todos los saltos, `LOOP` |

Saltos que hay que saber de memoria:

| Salto | Salta si | Sinónimo |
|---|---|---|
| `JZ` | `Z = 1` (dio cero, eran iguales) | `JE` |
| `JNZ` | `Z = 0` (distintos) | `JNE` |
| `JC` / `JNC` | `C = 1` / `C = 0` | `JB` / `JAE` |
| `JS` / `JNS` | `S = 1` / `S = 0` | |
| `JO` / `JNO` | `V = 1` / `V = 0` | |
| `JMP` | siempre | |

### 7.2 Receta para "CMP AH,n dejó tales flags: ¿qué valía AH?"

1. `Z = 1` → `AH = n`. Listo.
2. `Z = 0` y `C = 0` → `AH > n` sin signo. `C = 1` → `AH < n` sin signo.
3. `S = 0` → la resta `AH − n` da entre `00` y `7F`. `V = 0` → esa resta no desbordó con signo.
4. Juntá las condiciones y escribí el rango en hexa.

### Ejemplo guiado 8 (guía de la cátedra, preguntas p325–p327)

`AX = 99FF`, `DX = 4879`.

- `SUB AX,DX`: `99FF − 4879 = 5186` → `AX = 5186`.
- `CMP AX,DX`: misma cuenta, pero `AX` **sigue en `99FF`**. Banderas: `Z = 0` (no dio cero), `C = 0` (99FF ≥ 4879 sin signo), `S = 0` (5186 empieza con bit 0), `V = 1` (con signo, `99FF` es negativo y `4879` positivo: negativo − positivo dio positivo).
- `ADD AX,DX` con `AX = 3330`: `3330 + 4879 = 7BA9`, `Z=0, S=0, C=0, V=0`.

### Tu turno 7

<details>
<summary>🔴 <strong>7.A</strong> — 2023-07 P7: CMP AH,30 y al ejecutarse Z=1. ¿Qué valor tiene AH? · 2026-02-24 P13: valor de AH si la instrucción es CMP AH,01 y las banderas son S, V = 0 y Z = 1.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`Z = 1` → la resta dio cero → los operandos son iguales.

- 2023-07: `AH = 30` (coincide con el alumno).
- 2026-02-24: `AH = 01` (`S = 0` y `V = 0` son coherentes con un resultado 0).

</details>
</details>

<details>
<summary>🔴 <strong>7.B</strong> — 2024-02-27 P6: si cmp ah,01 dio los flags C, S y V = 0, ¿qué valores podría haber en AH?</summary>

<details>
<summary><strong>Resolución</strong></summary>

La cuenta es `AH − 01` sobre 8 bits.

- `C = 0` → no pidió prestado → `AH ≥ 01` (sin signo). Descarta `AH = 00`.
- `S = 0` → `AH − 1` está entre `00` y `7F` → `AH` entre `01` y `80`.
- `V = 0` → descarta `AH = 80`: `80 − 01 = 7F` es "negativo − positivo = positivo", desborda (`V = 1`).

**Respuesta:** `AH` entre **`01` y `7F`**.

⚠ La respuesta que circula con ese final dice `[2 a 7F]`. Con `AH = 01` las tres banderas pedidas también quedan en 0 (verificado), pero queda `Z = 1`. O sea: `[02 a 7F]` es correcto **solo si el enunciado además pedía `Z = 0`** (final reconstruido de memoria). En el examen, mirá si te dan `Z`.

</details>
</details>

<details>
<summary>🟠 <strong>7.C</strong> — 2022-05 B1 y B2: AX=000A, BX=000B, se ejecuta CMP AX,BX (signados). B1) Valor de AX luego de la ejecución, en binario, decimal y hexadecimal. B2) Valor de las banderas Zero y Signo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**B1)** `CMP` no modifica operandos: `AX = 000A` = 10 decimal = `0000 0000 0000 1010`.

**B2)** `000A − 000B = FFFF` (es −1): `Z = 0`, `S = 1`. (Además `C = 1`, `V = 0`.) Coincide con el alumno.

</details>
</details>

<details>
<summary>🟠 <strong>7.D</strong> — 2025-02-10 P11: diferencia fundamental entre CMP y SUB: a) CMP no modifica banderas, b) SUB solo sirve para comparar, c) CMP solo modifica banderas, d) ninguna.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**c)** (R oficial). `SUB` guarda la resta en el destino; `CMP` solo deja las banderas.

</details>
</details>

<details>
<summary>🟠 <strong>7.E</strong> — 2026-02-24 P14: escribir un salto condicional, luego de CMP AH,01, que se cumpla si dio 0. · 2025-02-10 P3: mencione una instrucción en assembler que salte si [el valor] no es 30 (enunciado dudoso).</summary>

<details>
<summary><strong>Respuesta</strong></summary>

- Salta si dio cero: `JZ destino` (o `JE destino`).
- Salta si no es igual: `CMP reg,30` y después `JNZ destino` (o `JNE destino`).

</details>
</details>

<details>
<summary>🟠 <strong>7.F</strong> — 2024-12-10 A5: nombre dos instrucciones assembler asociadas a CONSULTA de banderas y dos que MODIFIQUEN banderas. · 2023-12-19 P3: ¿qué bandera importa en la operación SBB destino,origen?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

- Consultan: `JZ` y `JC` (cualquier salto condicional; también `ADC`, `SBB`). Modifican: `CMP` y `ADD` (o `SUB`, `STC`, `CLC`).
- `SBB` (resta con préstamo): `destino = destino − (origen + CF)` → la bandera que usa es **`C`** (coincide con el alumno).

</details>
</details>

---

## 8. Trazar un código (🔴, ≈ 13 ítems en 11 finales)

### 8.1 La idea

Te dan un listado como este y el estado inicial de los registros, y preguntan cuánto vale AX o BX al final:

```
dirección  instrucción
0100       MOV BX,0004
0103       MOV AX,001A
0106       INC AX
...
```

Vos hacés de CPU: ejecutás **una instrucción por vez** y anotás en una tabla qué cambió. No hay que entender "qué hace el programa": hay que no saltearse ningún renglón.

Lo que hace cada instrucción (el **destino es siempre el primer operando**, y todos los números son **hexadecimales**):

| Instrucción | Efecto | Banderas |
|---|---|---|
| `MOV d,o` | `d = o` (copia; el origen no cambia) | no las toca |
| `ADD d,o` | `d = d + o` | Z S C V |
| `SUB d,o` | `d = d − o` | Z S C V |
| `INC d` / `DEC d` | `d = d + 1` / `d = d − 1` | Z S V (no tocan C) |
| `CMP a,b` | calcula `a − b` y **no guarda nada** | Z S C V |
| `XOR d,o` | bit a bit; `XOR r,r` deja `r = 0` | Z S, C = 0, V = 0 |
| `AND d,o` / `OR d,o` | bit a bit | Z S, C = 0, V = 0 |
| `NOT d` | invierte todos los bits | no las toca |
| `NEG d` | `d = 0 − d` (complemento a 2) | Z S C V |
| `JZ dir` | si `Z = 1` salta a `dir` | no las toca |
| `JMP dir` | salta siempre | no las toca |
| `LOOP dir` | `CX = CX − 1`; si `CX ≠ 0` salta a `dir` | no las toca |
| `MOV [dir],AX` | guarda AX en memoria: `[dir] = AL`, `[dir+1] = AH` (little endian) | no las toca |

### 8.2 Receta

1. Armá una tabla: una columna por registro que aparezca (AX, BX, CX…), una para `Z` y una para "sigue en".
2. Primera fila: el estado inicial que da el enunciado.
3. Ejecutá de a una instrucción, **en el orden de las direcciones**, y escribí solo lo que cambia.
4. En cada salto condicional mirá la bandera que dejó la **última instrucción que modifica banderas** (un `MOV` en el medio no la cambia).
5. En cada `JMP`/`JZ` tomado, buscá con el dedo **la dirección exacta** a la que vuelve (no siempre vuelve al principio del bucle).
6. Cuentas en hexa: después de `0009` viene `000A`; después de `000F`, `0010`. `0000 − 1 = FFFF`.
7. Operando negativo: pasalo a complemento a 2 de 16 bits (`−1 = FFFF`) y operá, o hacé la cuenta con signo y volvé a hexa.

### Ejemplo guiado 9 (propio, mismo molde que el reciclado de 2021)

```
0100 MOV BX,0004
0103 MOV AX,001A
0106 INC AX
0107 DEC BX
0108 JZ  010C
010A JMP 0106
010C ADD AX,BX
```

| Instrucción | AX | BX | Z | Sigue en |
|---|---|---|---|---|
| `MOV BX,0004` | ? | 0004 | | 0103 |
| `MOV AX,001A` | 001A | 0004 | | 0106 |
| `INC AX` | 001B | | 0 | 0107 |
| `DEC BX` | | 0003 | 0 | 0108 |
| `JZ 010C` (Z=0, no salta) | | | | 010A |
| `JMP 0106` | | | | 0106 |
| `INC AX` | 001C | | 0 | |
| `DEC BX` | | 0002 | 0 | → no salta → JMP |
| `INC AX` | 001D | | 0 | |
| `DEC BX` | | 0001 | 0 | → no salta → JMP |
| `INC AX` | 001E | | 0 | |
| `DEC BX` | | 0000 | **1** | 0108 |
| `JZ 010C` (Z=1, **salta**) | | | | 010C |
| `ADD AX,BX` | 001E + 0000 = **001E** | 0000 | | |

**Respuesta:** `AX = 001E`, `BX = 0000`. El bucle dio 4 vueltas (el valor inicial de BX): AX subió 4 veces, de `1A` a `1E`.

**Atajo para verificar:** en este molde, BX es el contador de vueltas y termina en 0; si el `JMP` vuelve al `INC`, AX final = AX inicial + BX inicial. Usalo para **controlar** la tabla, no para reemplazarla: si el `JMP` vuelve a otra dirección, el atajo cambia.

### Ejemplo guiado 10 (propio): LOOP

```
0100 MOV CX,0004
0103 MOV AX,0000
0106 ADD AX,CX
0108 LOOP 0106
010A ...
```

| Vuelta | `ADD AX,CX` | `LOOP`: CX = CX − 1 | ¿CX ≠ 0? |
|---|---|---|---|
| 1 | AX = 0 + 4 = 0004 | 0003 | sí → vuelve a 0106 |
| 2 | AX = 4 + 3 = 0007 | 0002 | sí |
| 3 | AX = 7 + 2 = 0009 | 0001 | sí |
| 4 | AX = 9 + 1 = 000A | 0000 | no → sigue en 010A |

**Respuesta:** `AX = 000A`, `CX = 0000`. `LOOP` decrementó CX **4 veces**: tantas como el valor inicial de CX.

### Ejemplo guiado 11 (guía de la cátedra): signados

`BX = 0B01`. Valor final de BX luego de `SUB BX,FFFF`, con enteros signados.

`FFFF` con signo es −1. `0B01 − (−1) = 0B01 + 1` = **`0B02`**.

### 8.3 Qué dejar escrito

Los valores finales en hexa con 4 dígitos (`AX = 0010`, no "16"). Si piden decimal o binario, convertí al final. Si te sobra un minuto, dejá la tabla: te sirve para revisar.

### Tu turno 8

<details>
<summary>🔴 <strong>8.A</strong> — 2021-12-09 P19 (reciclado): código en modo real: 0600:0100 MOV BX,3h / 0103 MOV AX,Dh / 0106 INC AX / 0107 DEC BX / 0108 JZ 010C / 010A JMP 0106h / 010C ADD AX,BX / 010E RET. Valor de AX y BX al finalizar.</summary>

<details>
<summary><strong>Resolución</strong></summary>

| Instrucción | AX | BX | Z |
|---|---|---|---|
| `MOV BX,3` | | 0003 | |
| `MOV AX,D` | 000D | | |
| `INC AX` / `DEC BX` | 000E | 0002 | 0 → JMP 0106 |
| `INC AX` / `DEC BX` | 000F | 0001 | 0 → JMP 0106 |
| `INC AX` / `DEC BX` | 0010 | 0000 | 1 → JZ salta a 010C |
| `ADD AX,BX` | 0010 + 0000 = 0010 | 0000 | |

**Respuesta (R oficial):** `AX = 0010`, `BX = 0000`. Trampa: después de `000F` viene `0010`, no `0016` ni `000G`.

</details>
</details>

<details>
<summary>🔴 <strong>8.B</strong> — 2024-12-03 P6 y P7. Código: 0CA5:02EE MOV AX,C010 / 02F1 ADD AX,3FEF (dudoso) / 02F4 PUSH AX / 02F6 JZ 0310 / 02F9 MOV CL,50 / 02FC MOV BX,[0500] / 0310 MOV AL,C8 / 0312 MOV [2020],AX. Estado inicial: AX=0000 BX=FEFF CX=0040 DS=0E00. P6) Valor decimal de AL cuando se ejecute la instrucción señalada por IP=0310, considerando el dato como signado. P7) Qué valores se almacenan en las direcciones consecutivas de memoria a partir del desplazamiento 2020 al ejecutar todo el código.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**P6)** La instrucción de `0310` es `MOV AL,C8` → `AL = C8` = `1100 1000`. Como signado: bit más alto en 1 → negativo; `C8 = 200`, `200 − 256` = **−56**. No depende del resto del código.

**P7)** `MOV [2020],AX` guarda AX en little endian: `[2020] = AL`, `[2021] = AH`. Hay que saber cuánto vale AH al llegar:

| Instrucción | AX | Z |
|---|---|---|
| `MOV AX,C010` | C010 | |
| `ADD AX,3FEF` | C010 + 3FEF = **FFFF** | 0 |
| `PUSH AX` | FFFF (SP = 0C00 − 2 = 0BFE) | no cambia |
| `JZ 0310` | Z = 0 → no salta | |
| `MOV CL,50` | (CX = 0050) | |
| `MOV BX,[0500]` | (BX = lo que haya en DS:0500) | |
| `MOV AL,C8` | FF**C8** (solo cambia el byte bajo) | |
| `MOV [2020],AX` | | |

**Respuesta con el dato tal cual está indexado:** `[2020] = C8`, `[2021] = FF` (físicas `10020` y `10021`, con `DS = 0E00`).

⚠ El sumando `3FEF` está marcado como dudoso en la foto. Si en la hoja era `3FF0`, entonces `C010 + 3FF0 = 10000` → `AX = 0000` con `Z = 1` y `C = 1`: el `JZ` **salta** a `0310`, y queda `AX = 00C8` → `[2020] = C8`, `[2021] = 00`. (Es la lectura que le da sentido al `JZ`.) En las dos lecturas el primer byte es `C8`; cambia el segundo.

</details>
</details>

<details>
<summary>🔴 <strong>8.C</strong> — 2024-12-10 B1 c y d: registros CX=000A BX=0B0A. c) Con BX y CX enteros signados, valor final de BX luego de SUB BX,CX. d) Con el valor actual de CX, ¿cuántas veces LOOP decrementa el registro hasta salir de la estructura repetitiva?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Tomando cada inciso desde el estado dado (`CX = 000A`):

**c)** `BX = 0B0A − 000A` = **`0B00`** (los dos son positivos: no hay nada raro con el signo).

**d)** `LOOP` decrementa CX y repite mientras no sea 0: `000A` = 10 → **10 veces**.

⚠ Sin resolución oficial. Si los incisos se encadenan con el a) (`SAR CL` deja `CX = 0005`, ver 9.E), las respuestas serían `0B0A − 0005 = 0B05` y 5 veces. En la guía de la cátedra el mismo ejercicio se resuelve desde el estado dado (inciso por inciso).

</details>
</details>

<details>
<summary>🟠 <strong>8.D</strong> — 2023-07 P1: AH=38, BH=43, se ejecuta SUB AH,BH. ¿Qué valor tiene BH luego?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El destino es el **primer** operando (AH). `BH` es el origen y no cambia: **`BH = 43`** (coincide con el alumno). El que cambia es `AH = 38 − 43 = F5` (da negativo: `C = 1`, `S = 1`).

</details>
</details>

<details>
<summary>🟠 <strong>8.E</strong> — 2023-07 P9: MOV AX,DE / MOV BX,DE / XOR AX,BX / MOV [0200],AX. ¿Qué valor queda en la dirección 0200?</summary>

<details>
<summary><strong>Resolución</strong></summary>

`XOR` de dos valores iguales da 0 en todos los bits: `AX = 00DE XOR 00DE = 0000`. Se guarda en memoria: `[0200] = 00` (y `[0201] = 00`). **Respuesta: 0.**

</details>
</details>

<details>
<summary>⚪ <strong>8.F</strong> — Guía de la cátedra (pseudocódigo): 1) mover 10 a r1; 2) mover var1 a r2; Calcular: 3) aumentar r2 en 1; 4) disminuir r1 en 1; 5) si r1 es igual a cero ir a Calcular, si no seguir; 6) mover r2 a var1. Si var1 vale 20, ¿cuál es su valor final?</summary>

<details>
<summary><strong>Resolución</strong></summary>

Tal como está **escrito**: r1 = 10, r2 = 20 → r2 = 21, r1 = 9 → "si r1 es igual a cero" es falso → sigue → `var1 = 21`.

Si la condición fuera "si r1 es **distinto** de cero, volver a Calcular" (el bucle clásico), daría 10 vueltas y `var1 = 30`. Moraleja de examen: leé la condición del salto literal, no la que "debería ser".

Tipos y modos: 1) transferencia, inmediato (`MOV R1,10`); 2) transferencia, directo a memoria; 3) y 4) aritméticas, de registro (`INC`, `DEC`); 5) salto condicional; 6) transferencia, directo a memoria.

</details>
</details>

**Variantes sin datos:** 2023-12 (1er llamado) P7 ("set de instrucciones y valor final de AX y BX") · 2024-02-21 P5 ("varias instrucciones, sobre todo MOV: cómo quedan los registros; y una que compare 2 registros") · 2024-07-16 ("2 ejercicios de assembler"). La traza de 2023-03-07 P16 está en el **Checkpoint**.

---

## 9. Rotaciones y desplazamientos (🔴, 12 ítems en 10 finales)

### 9.1 La idea

Todas hacen lo mismo: **corren todos los bits un lugar** hacia la izquierda o hacia la derecha. Lo único que cambia entre las siete es (1) **qué entra** por el hueco que queda y (2) a dónde va el bit que se cae. El bit que se cae va **siempre al carry (`CF`)**.

Sobre un byte `b7 b6 b5 b4 b3 b2 b1 b0`:

| Instrucción | Mueve hacia | El bit que sale (va a CF) | El hueco se llena con… |
|---|---|---|---|
| `SHL` (= `SAL`) | izquierda | `b7` | un **0** |
| `SHR` | derecha | `b0` | un **0** |
| `SAR` | derecha | `b0` | una **copia del bit de signo** (`b7` se repite) |
| `ROL` | izquierda | `b7` | **el mismo bit que salió** (`b7` da la vuelta) |
| `ROR` | derecha | `b0` | **el mismo bit que salió** (`b0` da la vuelta) |
| `RCL` | izquierda | `b7` | el **CF viejo** |
| `RCR` | derecha | `b0` | el **CF viejo** |

Cómo acordarse:

- **SH** = *shift*, desplaza: lo que sale se pierde (queda en CF), entra 0. **SA**R = *aritmético*: cuida el signo.
- **RO** = *rotate*, calesita de 8 bits: lo que sale por una punta entra por la otra.
- **RC** = *rotate through carry*, calesita de **9** bits: el carry es un asiento más. Entra el carry que había, y el bit que sale pasa a ser el carry nuevo.
- La **L** o la **R** del final es la dirección.

Para qué sirven: `SHL` multiplica por 2; `SHR` divide por 2 un número **sin signo** (sin decimales); `SAR` divide por 2 un número **con signo**.

> ⚠ **Errata en el PDF de la cátedra** ("Desplazamiento y Rotación de bits", p. 5): el texto y el "Resumen" dicen "multiplicar: shr" y "dividir: shl", al revés. Las tablas del mismo PDF están bien (`25 SHL → 50`, `50 SHR → 25`) y la hoja de instrucciones también: **SHL multiplica, SHR divide**.

Banderas (hoja de la cátedra): las rotaciones (`ROL`, `ROR`, `RCL`, `RCR`) solo cambian `C` (y `O`). Los desplazamientos (`SHL`, `SHR`, `SAR`) cambian `C` y además `Z`, `S` y `P` según el resultado.

### 9.2 Receta

1. Pasá el hexa a **binario de 8 bits** (dos grupos de 4). Anotá el `CF` inicial si lo dan.
2. Copiá los bits **corridos un lugar**: hacia la izquierda, los 7 de la derecha pasan a ser los 7 de la izquierda; hacia la derecha, al revés.
3. Rellená el hueco según la tabla y anotá el `CF` nuevo (el bit que se cayó).
4. Pasá a hexa. Si hay más operaciones, seguí **desde el resultado** (y con el CF nuevo).
5. Si el registro es parte de otro (`SAR DL,1` con `DX` dado), tocá **solo ese byte** y reescribí el registro completo.
6. Si no dan la cantidad (`ROR CL` a secas), es 1.

Tabla de 4 bits para no perder tiempo: `0=0000 1=0001 2=0010 3=0011 4=0100 5=0101 6=0110 7=0111 8=1000 9=1001 A=1010 B=1011 C=1100 D=1101 E=1110 F=1111`.

### Ejemplo guiado 12 (propio): las siete sobre el mismo byte

`AL = B5` = `1011 0101`, con `CF = 0` antes de cada una (todas parten del valor original):

| Instrucción | Queda | Hexa | CF nuevo | Qué entró |
|---|---|---|---|---|
| `SHL AL,1` | `0110 1010` | `6A` | 1 | 0 por la derecha |
| `SHR AL,1` | `0101 1010` | `5A` | 1 | 0 por la izquierda |
| `SAR AL,1` | `1101 1010` | `DA` | 1 | copia del signo (1) por la izquierda |
| `ROL AL,1` | `0110 1011` | `6B` | 1 | el `b7` que salió (1), por la derecha |
| `ROR AL,1` | `1101 1010` | `DA` | 1 | el `b0` que salió (1), por la izquierda |
| `RCL AL,1` | `0110 1010` | `6A` | 1 | el CF viejo (0), por la derecha |
| `RCR AL,1` | `0101 1010` | `5A` | 1 | el CF viejo (0), por la izquierda |

Mirá las parejas: con `CF = 0`, `RCL` dio lo mismo que `SHL` y `RCR` lo mismo que `SHR`. Con `CF = 1` antes, `RCL` daría `6B` y `RCR` daría `DA`. Y `SAR` coincide con `ROR` acá solo porque `b7` y `b0` valen los dos 1.

### Ejemplo guiado 13 (propio): el formato "un ROR y dos ROL"

`CL = 96` = `1001 0110`.

**Paso 1 — ROR:** sale `b0 = 0` y entra por la izquierda: `0100 1011` = `4B`, `CF = 0`.

**Paso 2 — ROL** (sobre `4B`): sale `b7 = 0` y entra por la derecha: `1001 0110` = `96`, `CF = 0`. (Un ROR y un ROL se anulan: volviste al original.)

**Paso 3 — ROL** (sobre `96`): sale `b7 = 1` y entra por la derecha: `0010 1101` = `2D`, `CF = 1`.

**Respuesta:** `4B` → `96` → `2D`. **Atajo:** "un ROR y dos ROL" = **un solo ROL del original**. Sirve para verificar; si piden "el resultado de cada una", hay que escribir los tres.

### Ejemplo guiado 14 (guía de la cátedra, p329): 16 bits

`AX = AFE4`, `ROL AX,1`. `AFE4` = `1010 1111 1110 0100`. Sale el bit 15 (un 1) y entra por la derecha: `0101 1111 1100 1001` = **`5FC9`**, `CF = 1`.

### 9.3 Qué dejar escrito

El resultado en **hexadecimal** (y el carry si lo piden). Escribí el binario antes y después: es donde se ve el error.

### Tu turno 9

<details>
<summary>🔴 <strong>9.A</strong> — 2023-07 P3 (reciclado): CL=AF (hexa), se ejecuta ROR CL,1. Valor de CL.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`AF` = `1010 1111`. ROR: sale `b0 = 1` y entra por la izquierda → `1101 0111` = **`D7`**, `CF = 1`.

</details>
</details>

<details>
<summary>🔴 <strong>9.B</strong> — 2023-12-19 P6 (reciclado): AL = 10000000 y CF = 0. Realizar ROL y RCR (ambos sobre el valor original): resultado en AL y el carry.</summary>

<details>
<summary><strong>Resolución</strong></summary>

- **ROL:** sale `b7 = 1`, entra por la derecha → `0000 0001` (`01h`), **`CF = 1`**.
- **RCR:** sale `b0 = 0` (va al carry), entra por la izquierda el CF viejo (0) → `0100 0000` (`40h`), **`CF = 0`**.

</details>
</details>

<details>
<summary>🔴 <strong>9.C</strong> — 2025-02-10 P9 (reciclado): CL = AB (dato dudoso). Se le hace un ROR y luego 2 veces ROL. ¿Cómo queda CL? En hexa.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`AB` = `1010 1011`.

- ROR: sale `b0 = 1`, entra por la izquierda → `1101 0101` = `D5`, `CF = 1`.
- ROL: sale `b7 = 1`, entra por la derecha → `1010 1011` = `AB`, `CF = 1`.
- ROL: sale `b7 = 1`, entra por la derecha → `0101 0111` = **`57`**, `CF = 1`.

**Respuesta:** `CL = 57`.

⚠ El alumno contestó `56`. Eso es lo que da un **SHL** (entra un 0 en lugar del 1 que salió): el error clásico de olvidarse de que en ROL el bit que sale vuelve a entrar. (Si el dato real no era `AB`, el método es el mismo.)

</details>
</details>

<details>
<summary>🔴 <strong>9.D</strong> — 2024-12-03 P1 (reciclado): registro DX=AB00. Luego de SAR DL,1, ¿cuál es el valor de DX en hexadecimal? ¿Y el del CF?</summary>

<details>
<summary><strong>Resolución</strong></summary>

`DL` es el byte **bajo** de DX: `DL = 00` (el `AB` es `DH` y no se toca). `SAR` sobre `0000 0000`: sale `b0 = 0`, entra copia del signo (0) → `0000 0000`.

**Respuesta:** `DX = AB00` (queda igual), `CF = 0`. La trampa es aplicar el SAR sobre `AB`.

</details>
</details>

<details>
<summary>🔴 <strong>9.E</strong> — 2024-12-10 B1 a: CX=000A. Valor de CX luego de SAR CL y si afecta alguna bandera.</summary>

<details>
<summary><strong>Resolución</strong></summary>

`CL = 0A` = `0000 1010`. SAR (1 lugar): sale `b0 = 0`, entra copia del signo (0) → `0000 0101` = `05`. `CH` no cambia → **`CX = 0005`** (10 dividido 2 = 5).

Banderas: sí, afecta. `CF = 0` (el bit que salió), y por el resultado `Z = 0` y `S = 0` (la hoja de la cátedra marca que SAR modifica S, Z, P y C).

</details>
</details>

<details>
<summary>🟠 <strong>9.F</strong> — 2021-12-09 P17: se quiere saber el signo de AX (16 bits) con una instrucción que coloque el signo en el carry. ¿Cuáles sirven? · 2021-12-09 P20: la instrucción ROL AX… (distractores: rotación a derecha; desplaza a derecha incluyendo CF; no puede asociarse al acumulador).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**P17)** El signo es el bit 15. Lo mandan al carry las que lo hacen **salir**: `SHL ax,1` y `RCL ax,1` (un lugar a la izquierda: sale el bit 15) y `SHR ax,16` (16 lugares a la derecha: el último bit que sale es el 15). (R oficial: esas tres.) `ROL ax,1` también lo deja en CF, pero no figuraba entre las opciones correctas.

**P20)** **Ninguna es correcta** (R oficial): ROL rota a la **izquierda**, **sin** incluir el CF en la calesita (eso es RCL), y se puede usar con cualquier registro.

</details>
</details>

<details>
<summary>🟠 <strong>9.G</strong> — 2025-02-11 P5: un registro tiene la suma de las notas de dos exámenes. ¿Qué instrucción usaría para obtener la nota final en formato sin signo y sin decimales? · 2025-02-11 P4: ¿qué tipo de instrucciones permiten insertar un bit en una cadena binaria alojada en un registro de CPU?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**P5)** La nota final es el promedio: dividir por 2, sin signo y sin decimales → **`SHR registro,1`** (desplazamiento lógico a la derecha).

**P4)** Las de **desplazamiento y rotación**. Los desplazamientos insertan un 0 (o el signo, en SAR); las rotaciones **a través del carry** (`RCL`, `RCR`) insertan el bit que haya en CF, o sea el que uno quiera (poniéndolo antes con `STC`/`CLC`). ⚠ Sin resolución oficial: si hay que elegir una sola respuesta, "instrucciones de desplazamiento y rotación de bits" cubre las dos lecturas.

</details>
</details>

El ítem 2022-05 C3 (`57h`: un ROR y dos ROL) está en el **Checkpoint**.

---

## 10. Preguntas de una línea (🟠)

### 10.1 Lo mínimo de la unidad de control

La **unidad de control (UC)** es el módulo de la CPU que lee cada instrucción de la memoria, la interpreta y genera las órdenes (microoperaciones) para ejecutarla. El **ciclo de instrucción** tiene dos fases que se alternan: **búsqueda** (*fetch*: trae la instrucción a la que apunta el puntero de instrucción y lo actualiza) y **ejecución** (*execute*). Su duración se mide en **ciclos de reloj**.

### Tu turno 10 (leer y memorizar)

<details>
<summary>🟠 <strong>10.A</strong> — 2021-12-09 P11: el tratamiento de las instrucciones de un computador es llevado a cabo de forma concreta por… · sin-fecha A7: ¿en qué unidad se mide el ciclo completo de una instrucción?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

La **UC** (unidad de control) (R oficial). En **ciclos de reloj** (R oficial).

</details>
</details>

<details>
<summary>🟠 <strong>10.B</strong> — 2021-12-09 P6: HLT (halt) indica a la CPU que debe…</summary>

<details>
<summary><strong>Respuesta</strong></summary>

"…detener la ejecución de las instrucciones del programa en curso" (R oficial). Angulo: se sale del estado de parada con un RESET o una interrupción.

</details>
</details>

<details>
<summary>🟠 <strong>10.C</strong> — 2024-12-03 P8: indique una instrucción en assembler que permita calcular el complemento a la base de un número alojado en AX.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

**`NEG AX`** (hoja de la cátedra: "Negate (two-complement)", `Op := 0 − Op`). Ojo: `NOT AX` solo invierte los bits (complemento a la base menos 1, o complemento a 1).

</details>
</details>

<details>
<summary>🟠 <strong>10.D</strong> — 2025-02-11 P7: ¿qué ocurre luego de ejecutar XOR BX,BX y DIV AX,BX?</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`XOR BX,BX` deja `BX = 0`. `DIV` intenta dividir por 0 → se produce una **excepción** de división por cero (la R oficial de sin-fecha-2 A9 clasifica la división por cero como excepción; es el vector 0, ver guía de interrupciones).

</details>
</details>

<details>
<summary>🟠 <strong>10.E</strong> — 2026-02-24 P15: comando assembler para llamar a la interrupción número 21 hexadecimal.</summary>

<details>
<summary><strong>Respuesta</strong></summary>

`INT 21h` (guía de la cátedra: "llamado al servicio de interrupción: `INT número`"; retorno con `IRET`).

</details>
</details>

---

## Resumen en una página

**Registros.** Cálculo: `EAX/AX/AH/AL` acumulador · `EBX/BX/BH/BL` base · `ECX/CX/CH/CL` **contador** · `EDX/DX/DH/DL` datos. Punteros: `SP/ESP` cima de pila, `BP/EBP` base de pila, `SI/DI` índices (indexado), `IP/EIP` puntero de instrucción (16 / 32 bits). Segmento (16 bits): `CS` código, `SS` pila, `DS` datos, `ES FS GS` datos extra. Modo real: base; modo protegido: selector.

**Dirección física (modo real).** `segmento × 10h + desplazamiento` = agregar un 0 al segmento y sumar. Resultado de 5 dígitos.

| Busco | Par |
|---|---|
| Instrucción | `CS:IP` |
| Dato `[xxxx]` | `DS:xxxx` |
| Pila | `SS:SP` |

**Pila.** `PUSH`: `SP − 2`. `POP`: `SP + 2`. Cima / "byte vacío" = `SS:SP` con el SP nuevo. Guarda registros y direcciones de retorno.

**IP.** Siempre apunta a la **siguiente**: `IP + tamaño`. Salto tomado: `IP = destino`. No tomado: `IP + tamaño`. `INT` + `IRET`: vuelve a `IP del INT + tamaño`, mismo `CS`.

**Tamaño y código.** `tamaño = dirección siguiente − dirección actual`. `COP = tamaño − DATA`. DATA en **little endian**: `0310` → `10 03`.

**Modos.** Número suelto → inmediato (operando en la instrucción). Solo registros → de registro. `[número]` → directo. `[registro]` → indirecto. `[base + índice × escala]` → indexado; escala ∈ {1, 2, 4, 8} = tamaño del elemento.

**CMP y saltos.** `CMP a,b` = `a − b` sin guardar: solo banderas. `Z=1` ⇔ iguales; `C=1` ⇔ `a < b` sin signo; `S` = signo del resultado. `JZ/JE` salta con `Z=1`, `JNZ/JNE` con `Z=0`, `JC` con `C=1`, `JS` con `S=1`. `MOV` y los saltos no tocan banderas. `SBB`/`ADC` usan `C`.

**Traza.** Tabla registro por registro, una instrucción por fila, destino = primer operando, todo en hexa. `LOOP`: `CX − 1` y salta si `CX ≠ 0` (tantas vueltas como CX). `XOR r,r` = 0. `NEG` = complemento a 2. `MOV [dir],AX` → `[dir] = AL`, `[dir+1] = AH`.

**Rotaciones** (el bit que sale va siempre a `CF`):

| | Izquierda | Derecha | Entra |
|---|---|---|---|
| Desplazamiento lógico | `SHL` (×2) | `SHR` (÷2 sin signo) | 0 |
| Desplazamiento aritmético | `SAL` = `SHL` | `SAR` (÷2 con signo) | 0 / copia del signo |
| Rotación | `ROL` | `ROR` | el bit que salió |
| Rotación con acarreo | `RCL` | `RCR` | el CF viejo |

Un ROR + dos ROL = un ROL del original.

## Errores típicos

1. **Usar `CS` para el dato.** El operando de `MOV AX,[2000]` está en `DS:2000`. `CS` es solo para la instrucción. (Error real del alumno en 2022-09 P9.)
2. **Sumar 2 en el PUSH.** PUSH **resta** 2; POP suma 2. (Error real en 2022-09 P10: puso `F002`.)
3. **Multiplicar el segmento por 10 decimal** o sumar sin correr. Es `× 10h`: se agrega un 0 hexa a la derecha.
4. **Dar el IP de la instrucción actual.** Salto no tomado o retorno de IRET: es `IP + tamaño`, no el mismo IP.
5. **ROL como si fuera SHL** (meter un 0 en lugar del bit que salió): `AB` → `56` en vez de `57`. (Error real en 2025-02-10 P9.) Y al revés: meter el carry en un ROL (eso es RCL).
6. **SAR como SHR.** En SAR el bit de la izquierda **se repite**; con un número que empieza en 1, entra un 1.
7. **Rotar el byte equivocado.** `SAR DL,1` con `DX = AB00` trabaja sobre `00`, no sobre `AB`.
8. **Modificar el operando en un CMP.** CMP no guarda nada; SUB sí. Y el destino es el **primero**: `SUB AH,BH` no cambia BH.
9. **Contar en decimal.** Después de `000F` viene `0010`. `F000 − 2 = EFFE`.
10. **Olvidarse del little endian** al escribir o leer código de máquina y al guardar un registro de 16 bits en memoria.
11. **Decidir un `JZ` con un flag viejo o imaginado.** Mirá la última instrucción aritmética: si no dio 0, no salta, por más que "el programa parezca querer saltar".
12. **Decir de memoria "MOV ocupa 3 bytes".** En un final fue 3 y en otro 4: se **resta** la dirección siguiente menos la actual.

## Checkpoint (≈ 15 min, con reloj)

Cinco preguntas **reales** de finales (no aparecen resueltas en los "Tu turno" de arriba). Sin apuntes ni calculadora. Cada una vale 1 punto, sin puntaje parcial: es el formato del final.

<details>
<summary>🔴 <strong>Checkpoint</strong> — 1) 2022-09 P9: dada MOV AX,[2000] y los registros AX=0110 BX=3000 CX=00AA IP=0500 SP=F000 CS=B050 DS=C200 SS=FF00, ¿cuál es la dirección segmentada y la dirección física donde se encuentra el operando? (y decí el modo de direccionamiento). 2) 2022-09 P10: con los mismos datos, valor que queda en SP luego de PUSH AX. 3) 2022-05 C3: dado 57h, hacer una rotación ROR y 2 ROL, y poner el resultado de cada una en hexadecimal. 4) 2023-03-07 P16: código 0FA7:0100 MOV AX,4 / 0FA7:0103 MOV CX,−1 / 0FA7:0106 SUB AX,CX. a) Valor hexadecimal de AX luego de las tres instrucciones. b) ¿Cuántos bytes ocupa el código de máquina de la segunda instrucción? 5) 2023-07 P8: se ejecuta INT 32, el IP apunta a 0500 y la instrucción pesa 2 bytes. ¿A dónde apunta IP al ejecutarse IRET?</summary>

<details>
<summary><strong>Resolución y puntaje</strong></summary>

**1) (1 punto)** Operando en memoria → `DS`, desplazamiento `2000`. Segmentada **`C200:2000`**; física `C2000 + 2000` = **`C4000`**. Modo: **directo** a memoria. ⚠ El alumno contestó `B050:2000` y `B2500` (usó `CS`): mal, y además `B0500 + 2000` da `B2500` solo por casualidad de la cuenta. Todos los demás registros del enunciado son distractores.

**2) (1 punto)** `PUSH` resta 2: `F000 − 2` = **`EFFE`**. ⚠ El alumno puso `F002` (sumó): mal.

**3) (1 punto)** `57` = `0101 0111`.

- ROR: sale `b0 = 1`, entra por la izquierda → `1010 1011` = **`AB`** (`CF = 1`).
- ROL: sale `b7 = 1`, entra por la derecha → `0101 0111` = **`57`** (`CF = 1`).
- ROL: sale `b7 = 0`, entra por la derecha → `1010 1110` = **`AE`** (`CF = 0`).

**4) (1 punto)** a) `MOV AX,4` → `AX = 0004`. `MOV CX,−1` → `CX = FFFF`. `SUB AX,CX` → `4 − (−1) = 5` → **`AX = 0005`**. (En hexa: `0004 − FFFF = 0005` con préstamo, `C = 1`.) b) La segunda está en `0103` y la tercera en `0106` → **3 bytes** (1 de código de operación + 2 del inmediato `FFFF`).

**5) (1 punto)** IRET vuelve a la instrucción siguiente al INT: `0500 + 2` = **`0502`** (coincide con el alumno).

**Puntaje:** 5 de 5 = el bloque está listo. 3 o 4 = repasá la sección de la que fallaste y rehacé su "Tu turno". Menos de 3 = releé §2, §8 y §9, que son las tres familias que más pesan.

</details>
</details>

Lo que sigue: los ítems de este bloque de los finales 2024-07-23, 2024-07-30 y 2025-07-29 (una traza, dos rotaciones, una dirección física, modos y FS/GS) quedan sin resolver a propósito, para el simulacro a ciegas.

---

*Guía generada el 2026-12-10. Fuentes: hoja "Resumen de las instrucciones que debo conocer del Capítulo 17 de Angulo", "Desplazamiento y Rotación de bits" (cátedra, 2020), "Guía de estudio relacionada con el Capítulo 17 / Práctica / Ejercicios de Final" (v5), Angulo caps. 7 y 17 (Manual de Microprocesadores de 32 bits), Quiroga cap. 7 (ciclo y formato de instrucción) y `final/examenes/INDICE.md` (24 finales, diciembre de 2021 a febrero de 2026). Los ejemplos guiados marcados "propio" son agregados; las trazas, rotaciones y direcciones se verificaron con Python.*
