# Segmentación y paginación del x86 desde cero

> Fuentes: `fuentes/clases/u10-memorias/Copia de Capítulo 08-MEM-SEGM.doc` (Angulo, cap. 8: memoria segmentada), `Copia de Capítulo 09-PAGINACION.doc` (Angulo, cap. 9: paginación), `GUIA DE ESTUDIO SEGMENTACION 2022.docx` y `GUIA DE ESTUDIO PAGINACION 2022.docx` (guías de preguntas de la cátedra), `fuentes/clases/u10-memorias/C9.pdf` (Quiroga, cap. 9, apartado 9.8: memoria virtual, segmentación, paginación, TLB), `Capítulo 14-INTERRUPCIONES.doc` (Angulo, cap. 14: solo los vectores 11, 12, 13 y 14 y el bit PE de CR0) y `examenes/INDICE.md` (24 finales). Todos los números verificados con Python. Generado 2026-12-10.
>
> **Cómo usarla:** leé de arriba abajo. Cada sección tiene la idea en criollo, la **receta**, un **ejemplo guiado** resuelto a la vista y **qué dejar escrito**. Los **Tu turno** son las preguntas reales de los finales: hacelas en papel y sin mirar; la corrección está plegada. En el final **no hay ayudamemoria**: todo lo que está marcado 🧠 va de memoria. Tiempo total: ≈ 5 h.
>
> **Qué es de la cátedra y qué es mío:** las definiciones, los tamaños de los campos y las respuestas marcadas `(R)` salen de las fuentes y de las resoluciones de la cátedra (finales `sin-fecha` y `sin-fecha-2`). Son agregados míos las explicaciones "en criollo", las recetas en pasos, el truco de separar hexa en binario, los ejemplos guiados con números propios (los marco) y el Checkpoint (preguntas reales con los números cambiados). Donde la fuente no alcanza para decidir una respuesta lo marco con ⚠.

---

> **🧭 Ruta corta (si vas contra reloj)** — núcleo ≈ 3 h
>
> - **Leyenda de los "tu turno":** 🔴 familia que se repite (obligatorio) · 🟠 salió una o dos veces · ⚪ extra o enunciado incompleto.
> - **Leé en este orden:** §1 (el mapa, 10 min) → **§7** partir la dirección lineal → **§3 y §4** selector y dirección lineal → **§9** las dos cuentas (frames y páginas) → **§6** ¿lineal = física? → **§5** el bloque del segmento de 4096 bytes → §2 y §8 (son frases de memoria) → "Resumen en una página".
> - **"Tu turno" obligatorios (🔴):** 3.A, 4.A, 5.A, 5.B, 6.A, 6.B, 7.A, 7.B, 8.B, 8.C, 9.A, 9.E, 9.F, 2.A, 2.B.
> - **Para sumar 2 o 3 preguntas alcanza con…** saber partir un selector (13 + 1 + 2 bits) y una dirección lineal (10 + 10 + 12 bits), sumar base + desplazamiento en hexa, dividir potencias de 2 y saber de memoria seis frases: qué tiene el registro de segmento en cada modo, 64 KB, "segmentación siempre, paginación optativa", "lineal = física si no hay paginación", bit P y TLB.
> - Los ítems de segmentación y paginación de los finales 2024-07-23, 2024-07-30 y 2025-07-29 **no están acá**: quedan para el simulacro a ciegas.

## 0. Qué te toman

Este bloque es el tema más preguntado del final: aparece en **22 de los 24 finales** (`#Paginacion` en 20, `#Segmentacion` en 17, `#ModosProcesador` en 8) y suele ocupar **2 o 3 de las 16 preguntas**. No hay puntaje parcial: cada pregunta está bien o mal. La mayoría son familias que se repiten cambiando los números.

| Familia de pregunta | Qué te piden | Finales | Sección |
|---|---|---|---|
| **Partir la dirección lineal** | Con 2 niveles: a qué tablas accede, índices (10/10), desplazamiento (12), qué parte coincide con la física, bits del descriptor de página | 2021-12-09 (×2), 2023-03-07, 2023-12-19, 2024-02-27, 2024-07-30, 2025-07-29, sin-fecha-3 → **7 finales** | §7 |
| **Selector:desplazamiento** | A qué tabla accede (GDT/LDT), índice en binario, RPL, dirección lineal = base + desplazamiento (o al revés: sacar la base) | 2023-03-07, 2024-07-23, 2024-07-30, 2025-12-02, sin-fecha-3 → **5 finales** | §3 y §4 |
| **Frames = memoria / tamaño de página** | Cuántos frames, o al revés: tamaño de la RAM | 2022-09, 2024-12-03, 2024-12-10, 2025-02-10, 2026-02-24 → **5 finales** | §9 |
| **¿Lineal = física?** | V o F con justificación; "¿cómo está gestionada la memoria?"; "¿es optativa la segmentación?"; modelo plano; unidades de la MMU | 2022-09 (×2), 2023-03-07 (×2), 2023-12 1er (×2), 2024-07-30 → **4 finales, 7 preguntas** | §6 |
| **Registro de segmento en cada modo** | Qué contiene en modo real y en modo protegido; en qué modo apunta a un descriptor; afirmación correcta sobre IA-32 | 2021-12-09, 2024-02-21, 2024-07-30, sin-fecha, sin-fecha-2 → **5 finales** | §2 |
| **Bit P, fallo de página, excepciones de memoria virtual** | Qué indica P; vector 14 (quién lo detecta); nombrar 2 excepciones de memoria virtual; sustituir una página de código | 2021-12-09, 2022-05 (×2), 2023-12-19, 2024-12-10, 2025-12-02, sin-fecha-3 → **6 finales** | §8 |
| **Descriptor de segmento y tablas** | Qué se guarda por segmento en la LDT (base 32, límite 20, atributos 12); bit G; qué es la LDT; tamaño que direcciona el desplazamiento | 2022-05, 2022-09, 2023-12 1er, 2025-02-18, 2025-07-29 → **5 finales** | §4 |
| **Bloque "segmento de código de 4096 bytes"** | Segmentación pura: bit P en la 3ra instrucción, bit G, campo límite, selector, dirección del último byte | sin-fecha (4 puntos), sin-fecha-2 (3 puntos), 2025-02-18 → **3 finales** | §5 |
| **Imagen virtual: ¿cuántas páginas?** | Segmentos de código, datos y pila con sus tamaños; páginas de 4 KB o 4 MB | 2025-02-18, 2025-12-02, 2025-12-16 → **3 finales** (los tres últimos años) | §9 |
| **TLB** | Qué es y qué guarda; qué mecanismo reduce la sobrecarga de la paginación | 2024-02-21, 2025-07-29, sin-fecha → **3 finales** | §8 |
| **Tamaño máximo del segmento en modo real** | 64 KB, justificando | 2022-09, 2023-12-19 → 2 finales | §2 |
| **FS y GS** | Cuántos bits tienen y para qué sirven | 2023-12 1er, 2024-07-30 → 2 finales | §2 |
| Desplazamiento que supera el límite | Qué ocurre | 2024-12-10 → 1 final | §5 |
| Registros de control | Cómo se llaman los registros que definen modo, paginación y tamaño de página | 2025-02-18 → 1 final | §2 |

El final 2024-07-16 solo se conoce por temas: "segmentación; paginación" (una pregunta de cada una).

**Lectura rápida:** hay tres tipos de pregunta. (1) **Partir un número hexa en campos** (selector y dirección lineal): es mecánico, se aprende en una hora. (2) **Dos cuentas con potencias de 2** (frames y páginas). (3) **Frases de memoria** que se contestan en un renglón. Ninguna pide entender un sistema operativo.

## 1. El mapa completo: de la dirección virtual a la física

### 1.1 La idea en criollo

Un programa nunca usa direcciones de la RAM. Usa **direcciones virtuales**: "el byte número tanto **de tal segmento**". El procesador tiene adentro una unidad de hardware, la **MMU** (unidad de gestión de memoria), que traduce esa dirección virtual a la dirección real de la RAM (**dirección física**). La MMU tiene dos etapas, una atrás de la otra:

1. La **unidad de segmentación** averigua dónde empieza el segmento (su **base**) y le suma el desplazamiento. Lo que sale se llama **dirección lineal**.
2. La **unidad de paginación** (si está encendida) corta esa dirección lineal en pedazos, busca en dos tablas en qué lugar de la RAM está la página y arma la **dirección física**.

Todo el tema es este dibujo. Aprendételo hasta poder hacerlo de memoria:

```text
 DIRECCIÓN VIRTUAL (lógica)            46 bits = 14 de selector + 32 de desplazamiento
 ┌──────────────────────────────┐   ┌────────────────────────────────┐
 │ registro de segmento (16 b)  │ : │   desplazamiento (32 bits)     │
 │ ÍNDICE (13) │ TI (1)│ RPL (2)│   │   EIP, ESP o dato de la instr. │
 └──────┬───────────┬───────────┘   └───────────────┬────────────────┘
        │           │                               │
        │      TI=0 → GDT (global)                  │
        │      TI=1 → LDT (local, de la tarea)      │
        ▼                                           │
 ┌─────────────────────────────────────────┐        │     UNIDAD DE SEGMENTACIÓN
 │ DESCRIPTOR de segmento (64 bits)        │        │     (siempre activa)
 │ BASE (32) │ LÍMITE (20) │ ATRIBUTOS (12)│        │
 └─────┬───────────────────────────────────┘        │
       │   controla: P = 1 y desplazamiento ≤ límite│
       └──────────────►  BASE + DESPLAZAMIENTO  ◄───┘
                                 │
                                 ▼
                  DIRECCIÓN LINEAL (32 bits)
                                 │
          ┌──────────────────────┴──────────────────────┐
          │ paginación APAGADA                          │ paginación ENCENDIDA (bit PG de CR0)
          ▼                                             ▼
  lineal = FÍSICA                  ┌────────────┬────────────┬────────────────┐
  (segmentación pura)              │ DIRECTORIO │   TABLA    │ DESPLAZAMIENTO │   UNIDAD DE
                                   │  10 bits   │  10 bits   │    12 bits     │   PAGINACIÓN
                                   └─────┬──────┴─────┬──────┴───────┬────────┘   (optativa)
                              CR3 ──► directorio      │              │
                                   de tablas de pág.  │              │
                                         └──► tabla de páginas       │
                                                      └──► FRAME (20 bits) ++ desplazamiento (12 bits)
                                                                     │
                                                                     ▼
                                                        DIRECCIÓN FÍSICA (32 bits)
```

### 1.2 Vocabulario que usa la cátedra

| Término | Qué es | Bits |
|---|---|---|
| **Dirección virtual** (o lógica) | `selector:desplazamiento`. Es la que entra a la MMU | 46 (14 + 32) |
| **Dirección lineal** | La que calcula la **unidad de segmentación** | 32 |
| **Dirección física** | La que calcula la **unidad de paginación**; es la que va a la RAM | 32 |
| **MMU** | Unidad que calcula la dirección física. La componen la **unidad de segmentación** y la **unidad de paginación** | |
| **Segmento** | Bloque lógico de **tamaño variable** con información de la misma clase (código, datos o pila) | hasta 4 GB |
| **Página** | Trozo de **tamaño fijo** (4 KB o 4 MB) en que se divide un segmento | |
| **Frame** (marco) | Cada uno de los trozos, del tamaño de una página, en que queda dividida la RAM | |
| **Memoria virtual** | El disco usado para simular más memoria que la que hay: espacio virtual de `2⁴⁶` = 64 TB contra `2³²` = 4 GB de memoria física | |

Qué registro pone el **desplazamiento** de la dirección virtual (salió en 2021-12-09 y sin-fecha-2): **EIP** si se busca una instrucción (selector CS), **ESP** si se accede a la pila (selector SS), y el campo de dato de la instrucción si se accede a un dato (selector DS, ES, FS o GS).

## 2. Modo real y modo protegido

### 2.1 La idea

El procesador arranca siempre en **modo real**: se comporta como un 8086 de 16 bits, sin protección. El sistema operativo lo pasa a **modo protegido**, que es donde existen la memoria virtual, la multitarea y la paginación. La diferencia que te toman es **qué significa el número que hay en el registro de segmento** (CS, DS, SS, ES, FS, GS) en cada modo.

| | Modo real | Modo protegido |
|---|---|---|
| El registro de segmento contiene… | la **base** del segmento (se multiplica por 16) | un **selector**: apunta a un **descriptor** en una tabla (GDT o LDT) |
| Desplazamiento | 16 bits (IP, SP) | 32 bits (EIP, ESP) |
| Dirección que se arma | física = registro de segmento × 16 + desplazamiento (20 bits) | lineal = base del descriptor + desplazamiento (32 bits) |
| Memoria direccionable | 1 MB | 4 GB físicos, 64 TB virtuales |
| Tamaño máximo de un segmento | **64 KB** | 4 GB |
| Memoria virtual, multitarea, paginación | **No** | **Sí** |

### 2.2 Las frases que hay que saber 🧠

- **Modo real:** los registros de segmento contienen la "**base**" de la dirección segmentada. **Modo protegido:** contienen el **selector** (R de la cátedra, sin-fecha A3).
- **Tamaño máximo de un segmento en modo real: 64 KB**, porque el desplazamiento es de **16 bits** (`2¹⁶` = 65 536 posiciones). Siempre con la justificación.
- En modo real **no** hay memoria virtual, **no** hay multitarea y **no** hay paginación. La paginación "solo opera en modo protegido".
- **FS y GS:** son registros de segmento de **16 bits**, como los otros cuatro. Son segmentos de datos "**extra**" (igual que ES): permiten tener activos hasta cuatro segmentos de datos (DS, ES, FS, GS) sin recargar los registros de segmento, lo que ahorra tiempo. Solo se usan si la instrucción los nombra explícitamente (por defecto los datos van con DS).
- **Registros de control (CR0, CR2, CR3…):** ahí se define el modo de trabajo. El bit **PE** de **CR0** en 1 pasa a modo protegido; el bit **PG** de **CR0** en 1 habilita la paginación; **CR3** apunta al directorio de tablas de páginas; **CR2** guarda la dirección lineal que provocó un fallo de página.

> ⚠ **Tamaño de página (4 KB o 4 MB):** Angulo dice que lo define un bit llamado SIZ que "solo existe en CR3". En el manual de Intel ese bit está en otro registro de control (CR4). La pregunta del final pide **cómo se denominan** esos registros: la respuesta segura es "**registros de control**" (CR0 a CR4), sin jugarte por cuál.

### Tu turno 2

<details>
<summary>🔴 <strong>2.A (sin-fecha A3)</strong> — Finalidad de los registros de segmento en modo real y en modo protegido.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R de la cátedra):** en modo real contienen la "base" de la dirección segmentada; en modo protegido contienen el selector.

Si querés completarla en un renglón: el selector no es una dirección, es un índice que apunta al descriptor del segmento en la GDT o la LDT, y la base sale de ese descriptor.

</details>

</details>

<details>
<summary>🔴 <strong>2.B (2022-09 P5 y 2023-12-19 P11)</strong> — ¿Cuál es el tamaño máximo de un segmento de código en un procesador trabajando en modo real? Justifíquelo.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** 64 KB. El desplazamiento dentro del segmento de código lo da IP, que tiene 16 bits, así que solo puede direccionar `2¹⁶` = 65 536 bytes = 64 KB.

Coincide con lo que contestaron los dos alumnos (64 KiB, "el desplazamiento viene dado por IP de 16 bits", corregida como bien).

</details>

</details>

<details>
<summary>🟠 <strong>2.C (2021-12-09 P3, opción múltiple)</strong> — Seleccionar la afirmación correcta para la arquitectura IA-32: a) en modo real se puede usar memoria virtual; b) en modo real se puede trabajar en multitarea; c) en modo real hay páginas de 4 KB; d) en modo protegido el desplazamiento es de 16 bits; e) en modo protegido el procesador puede trabajar en multitarea.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R):** e) en modo protegido el procesador puede trabajar en multitarea.

Por qué caen las otras: a), b) y c) son cosas que solo existen en modo protegido (memoria virtual, multitarea y paginación); d) es falsa porque en modo protegido el desplazamiento es de 32 bits (el de 16 es el del modo real).

</details>

</details>

<details>
<summary>🟠 <strong>2.D (2024-02-21 P7)</strong> — ¿En qué modo la dirección segmentada apunta a un descriptor?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** en modo protegido. El registro de segmento contiene un selector, cuyo índice apunta a un descriptor de segmento en la GDT o la LDT. (En modo real contiene directamente la base.)

</details>

</details>

<details>
<summary>🔴 <strong>2.E (2023-12 1er llamado P2)</strong> — ¿Cuántos bits tienen los registros FS y GS y para qué sirven?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** 16 bits cada uno. Son registros de segmento de datos "extra" (como ES): referencian segmentos de datos adicionales al de DS, de modo que se puede acceder a hasta cuatro segmentos de datos (DS, ES, FS, GS) sin modificar los registros de segmento. Se usan cuando la instrucción los nombra explícitamente, por ejemplo `MOV EAX, GS:5555`.

</details>

</details>

<details>
<summary>🟠 <strong>2.F (2025-02-18 P8)</strong> — ¿Cómo se denominan los registros donde se define si se usa modo real o protegido, paginación y páginas de 4 KB o 4 MB?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** registros de control (CR0, CR2, CR3, CR4). En CR0 están el bit PE (modo protegido) y el bit PG (paginación).

⚠ Sobre el tamaño de página, Angulo habla de un bit SIZ "en CR3" y el manual de Intel lo pone en CR4. La pregunta pide el nombre del grupo: con "registros de control" está contestada.

</details>

</details>

<details>
<summary>⚪ <strong>2.G (sin-fecha-2 A4)</strong> — ¿Cómo se denominan los registros que se pueden usar como registros "base"?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R de la cátedra):** registros de segmento.

</details>

</details>

## 3. El selector: índice, TI y RPL

### 3.1 La idea

En modo protegido el registro de segmento tiene 16 bits que se leen así:

```text
 bit 15                                3    2    1   0
 ┌──────────────────────────────────────┬────┬───────┐
 │            ÍNDICE (13 bits)          │ TI │  RPL  │
 └──────────────────────────────────────┴────┴───────┘
```

- **ÍNDICE (13 bits de más peso):** número de entrada dentro de la tabla de descriptores. Con 13 bits hay hasta 8 K descriptores por tabla.
- **TI (bit 2), indicador de tabla:** `TI = 0` → **GDT** (tabla global, segmentos comunes a todas las tareas). `TI = 1` → **LDT** (tabla local, segmentos propios de la tarea en curso).
- **RPL (bits 1 y 0):** nivel de privilegio del peticionario, de 0 a 3. **00 es el máximo privilegio** y 11 el mínimo. No interviene en el cálculo de la dirección.

La cátedra llama "selector" a los 14 bits de más peso (índice + TI): por eso la dirección virtual tiene 14 + 32 = 46 bits.

🧠 Regla para no confundir TI: **0 = Global, 1 = Local** (la G va antes que la L, el 0 antes que el 1).

### 3.2 Receta: partir un selector en hexa

1. Pasá los 4 dígitos hexa a binario, de a 4 bits por dígito (16 bits en total).
2. Los **3 bits de la derecha** son `TI` (el primero de los tres) y `RPL` (los otros dos).
3. Los **13 bits de la izquierda** son el índice. Si te piden "el valor binario del índice", copiás esos 13 bits. Si lo piden en decimal, lo convertís.
4. Escribí la conclusión: "accede a la GDT (o LDT), entrada número tanto, con nivel de privilegio tanto".

**Atajo (mío):** solo el **último dígito hexa** decide TI y RPL. Escribilo en 4 bits `b3 b2 b1 b0`: `b2` es TI y `b1 b0` es RPL. El `b3` es el último bit del índice.

| Último dígito hexa | 0, 8 | 1, 9 | 2, A | 3, B | 4, C | 5, D | 6, E | 7, F |
|---|---|---|---|---|---|---|---|---|
| TI | 0 (GDT) | 0 (GDT) | 0 (GDT) | 0 (GDT) | 1 (LDT) | 1 (LDT) | 1 (LDT) | 1 (LDT) |
| RPL | 0 | 1 | 2 | 3 | 0 | 1 | 2 | 3 |

### Ejemplo guiado 1: selector `2B5C` (números míos)

**Paso 1.** `2` = `0010`, `B` = `1011`, `5` = `0101`, `C` = `1100`. Todo junto: `0010 1011 0101 1100`.

**Paso 2.** Los 3 bits de la derecha son `100`: `TI = 1`, `RPL = 00`.

**Paso 3.** Los 13 de la izquierda: `0010101101011` = 1387 en decimal.

**Respuesta:** accede a la **LDT** (TI = 1), descriptor número 1387 (índice binario `0010101101011`), con RPL = 0 (máximo privilegio).

**Qué dejar escrito:** los 16 bits con las dos rayitas que separan los campos, y la frase "TI = 1 → LDT". Sin el binario a la vista no se puede corregir.

### Tu turno 3

<details>
<summary>🔴 <strong>3.A (sin-fecha-3 P5)</strong> — Modo protegido, selector <code>0013H</code>: índice de la GDT, bit TI (local o global) y RPL (nivel).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** `0013` = `0000 0000 0001 0011`.

**Paso 2.** Tres bits de la derecha: `011` → `TI = 0`, `RPL = 11`.

**Paso 3.** Trece bits de la izquierda: `0000000000010` = 2.

**Respuesta:** índice = 2 (tercera entrada de la tabla, porque se cuenta desde 0); TI = 0 → tabla **global** (GDT); RPL = 3 (el nivel de menor privilegio).

</details>

</details>

<details>
<summary>⚪ <strong>3.B (2025-12-02 P14 a P16, enunciado sin datos)</strong> — Código assembler en modo protegido: valor binario del selector para ejecutar la instrucción; valor de TI y qué significa; dirección física de una instrucción en 32 bits.</summary>

<details>
<summary><strong>Resolución</strong></summary>

El relato no trae los números, así que queda como variante de la familia. Lo que hay que saber hacer: (1) el selector para ejecutar una instrucción es el contenido de **CS**, pasado a binario; (2) TI es el bit 2: 0 = GDT, 1 = LDT; (3) la dirección de la instrucción es base del segmento de código + **EIP** (§4), y es la física si no hay paginación.

</details>

</details>

## 4. El descriptor de segmento y la dirección lineal

### 4.1 La idea

Cada segmento tiene una "ficha" de **8 bytes (64 bits)** llamada **descriptor**, guardada en una tabla (GDT o LDT). El selector dice qué ficha mirar; la ficha dice dónde empieza el segmento, cuánto mide y qué se puede hacer con él.

| Campo | Bits | Qué guarda |
|---|---|---|
| **BASE** | 32 | Dirección lineal donde **comienza** el segmento |
| **LÍMITE** | 20 | **Tamaño** del segmento |
| **ATRIBUTOS** (derechos de acceso) | 12 | P, DPL, S, tipo, A, G, D/B, AVL |

🧠 **32 + 20 + 12 = 64.** Es la respuesta a "¿qué información se guarda por cada segmento en la LDT?".

Los atributos que se toman:

- **P (presencia):** `P = 1` → el segmento está cargado en la memoria principal. `P = 0` → está ausente: la unidad de segmentación genera una excepción y el sistema operativo lo trae del disco.
- **G (granularidad):** dice en qué unidad está expresado el límite. `G = 0` → en **bytes** (tamaño máximo 1 MB, porque `2²⁰` bytes = 1 MB). `G = 1` → en **páginas de 4 KB** (tamaño máximo 1 M × 4 KB = 4 GB).
- **DPL:** nivel de privilegio del segmento (0 a 3). **S:** segmento normal (1) o del sistema (0). **Tipo:** código, datos o pila, y si se puede leer, escribir o ejecutar. **A:** accedido. Con nombrarlos alcanza.

Las tablas:

- **GDT** (tabla global de descriptores): descriptores de los segmentos del **área global**, comunes a todas las tareas. La apunta el registro **GDTR**.
- **LDT** (tabla local de descriptores): descriptores de los segmentos **propios de una tarea** (su código, sus datos, su pila). Hay una LDT por tarea; la de la tarea en curso la apunta el registro **LDTR**, que cambia en cada conmutación de tarea. La crea, actualiza y elimina el sistema operativo; la consulta la MMU.
- Cada tabla tiene como máximo 8 K descriptores de 8 bytes (64 KB).

### 4.2 Receta: dirección lineal = base + desplazamiento

$$
\text{dirección lineal} = \text{BASE del descriptor} + \text{desplazamiento}
$$

1. Del selector sacá tabla e índice (§3). Con eso "se accede" al descriptor.
2. Del descriptor tomá la **base** (te la dan).
3. Sumá base + desplazamiento **en hexadecimal**, de derecha a izquierda, con 8 dígitos.
4. Si la paginación está apagada, esa dirección lineal ya es la física.

**Variante al revés** (te dan la lineal y el desplazamiento y piden la base): base = lineal − desplazamiento.

**Sumar en hexa sin errores:** dígito a dígito desde la derecha; si la suma pasa de 15 (F), restás 16 y te llevás 1. Recordá A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

### Ejemplo guiado 2: `2B5C:00001A2C` con base `00403000` (números míos)

**Paso 1.** El selector `2B5C` ya está partido en el ejemplo guiado 1: LDT, índice 1387, RPL 0.

**Paso 2.** Base del descriptor: `00403000`. Desplazamiento: `00001A2C`.

**Paso 3.** Suma:

```text
   0040 3000
 + 0000 1A2C
 -----------
   0040 4A2C
```

De derecha a izquierda: 0 + C = C; 0 + 2 = 2; 0 + A = A; 3 + 1 = 4; el resto queda igual.

**Respuesta:** accede a la LDT; dirección lineal = `00404A2C`. (Esta misma dirección la seguimos en §7.)

**Qué dejar escrito:** "TI = 1 → LDT" y la suma en columna. Si piden la dirección **física** y el enunciado dice segmentación pura (o no menciona paginación), aclaralo: "sin paginación, lineal = física".

### Tu turno 4

<details>
<summary>🔴 <strong>4.A (2023-03-07 P2)</strong> — El registro de segmento de un acceso a una instrucción vale <code>CBF2</code>, la dirección lineal es <code>AFA0566D</code> y el desplazamiento <code>0000466D</code>. Indicar a qué tabla accede, con qué valor binario del índice y cuál es la dirección de comienzo (BASE) del segmento.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** `CBF2` = `1100 1011 1111 0010`.

**Paso 2.** Tres bits de la derecha: `010` → `TI = 0`, `RPL = 10` (nivel 2).

**Paso 3.** Trece bits de la izquierda: `1100101111110` (6526 en decimal).

**Paso 4.** Base = lineal − desplazamiento:

```text
   AFA0 566D
 − 0000 466D
 -----------
   AFA0 1000
```

**Respuesta:** accede a la **GDT** (TI = 0); índice = `1100101111110`; BASE = `AFA01000`.

Control: `AFA01000` + `0000466D` = `AFA0566D` ✓.

</details>

</details>

<details>
<summary>🟠 <strong>4.B (2022-09 P8)</strong> — ¿Qué información se guarda por cada segmento en la LDT cuando el procesador trabaja en modo protegido?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** su descriptor de segmento, de 64 bits (8 bytes): 32 bits de base, 20 bits de límite y 12 bits de atributos.

Coincide con la respuesta del alumno, corregida como bien.

</details>

</details>

<details>
<summary>🔴 <strong>4.C (2025-02-18 P5)</strong> — "El bit de granularidad expresa que el campo límite debe ser expresado en un byte o 4 KB". Justificar si es falso.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** es **verdadero**. El bit G indica la unidad en que está expresado el límite de 20 bits: con G = 0 el tamaño está en bytes (segmento de hasta 1 MB) y con G = 1 en páginas de 4 KB (segmento de hasta 4 GB).

Ojo con la trampa: G no dice "cuánto mide" el segmento ni si la página es de 4 KB o 4 MB; solo la unidad del campo límite.

</details>

</details>

<details>
<summary>🟠 <strong>4.D (2023-12 1er llamado P15, enunciado de memoria)</strong> — ¿Qué marca la LDT?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** la LDT (tabla local de descriptores) contiene los descriptores de los segmentos propios de una tarea (su área local). Hay una por tarea, y la de la tarea en curso está apuntada por el registro LDTR. Cada entrada es un descriptor de 64 bits (base, límite, atributos).

</details>

</details>

<details>
<summary>⚪ <strong>4.E (2022-05 A1)</strong> — Indique la organización de memoria que divide el espacio de memoria en bloques de longitud variable.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** segmentación. (La de bloques de longitud **fija** es la paginación.) Coincide con el alumno, corregida como bien.

</details>

</details>

## 5. El bloque "segmento de código de 4096 bytes" y el control del límite

### 5.1 La idea

Es un ejercicio de 3 o 4 puntos que la cátedra repite: "un proceso se ejecuta en un sistema con memoria virtual **puramente segmentada**; su primer segmento de código tiene **4096 bytes**". Con ese único dato hay que contestar cuatro o cinco cosas sobre el descriptor. Todas salen de §4 más una cuenta:

$$
4096 = 2^{12} = 1000_{16}
$$

🧠 4096 bytes son `1000` en hexa. Entonces los desplazamientos válidos dentro del segmento van de `000` a `FFF` (el último byte es el número 4095 = `FFF`, porque se cuenta desde 0).

### 5.2 Receta: las cinco respuestas

| Te preguntan | Respuesta | Por qué |
|---|---|---|
| **Bit P cuando se ejecuta la tercera instrucción** | `P = 1` | Si ya se está ejecutando la tercera instrucción, el segmento ya está cargado en la memoria principal (se cargó al acceder a la primera). |
| **Bit G** | `G = 0` | El tamaño (4096) entra de sobra en 20 bits expresado en **bytes**. G = 1 sería para medirlo en páginas de 4 KB. |
| **Campo límite** | `01000` en hexa (R de la cátedra) | El límite expresa el tamaño del segmento: 4096 = `1000`, escrito en 20 bits (5 dígitos hexa). |
| **Qué valor del selector permite acceder** | El campo **índice** (13 bits de más peso) apunta a la entrada de la tabla donde está el descriptor del segmento; el bit **TI** (bit 2) indica en qué tabla | Ver ⚠ abajo. |
| **Dirección física del último byte**, dada la base | base + `FFF` | Último byte = base + tamaño − 1 = base + `1000` − 1. Como es segmentación pura, lineal = física. |

> ⚠ **Sobre el selector:** la resolución de la cátedra (sin-fecha B2 b) dice "el índice de tabla; TI, bit 2, en 0, indicando la tabla de descriptores", pero el valor de TI se lee mal en la foto. Por la teoría de Angulo, un segmento propio de una tarea está en la LDT (TI = 1) y uno del área global en la GDT (TI = 0). Lo que no puede faltar es: **índice = 13 bits que eligen el descriptor; TI = bit 2 que elige la tabla**.
>
> ⚠ **Sobre el límite:** la cátedra pone `01000` (el tamaño). En el procesador real el campo guarda el último desplazamiento válido (`00FFF`). En el final va lo de la cátedra.

### 5.3 ¿Y si el desplazamiento supera el límite?

Antes de sumar, la unidad de segmentación **controla** (son los cuatro chequeos de Angulo): que la dirección esté dentro del tamaño del segmento, que el segmento esté presente, que el nivel de privilegio permita el acceso y que la operación (leer, escribir, ejecutar) esté permitida.

Si el desplazamiento es mayor que el límite, **no se accede a memoria**: la unidad de segmentación genera una **excepción por violación de la protección** y toma el control el sistema operativo. En la tabla de vectores es la **excepción de protección general (vector 13)** ("exceso del límite del segmento" al acceder con CS, DS, ES, FS o GS); si el segmento es el de pila, es la excepción de pila (vector 12).

**Por qué en paginación no hay campo límite:** las páginas son todas del mismo tamaño fijo, así que no hay nada que controlar. El descriptor de página es "similar a un descriptor de segmento, pero sin el campo límite".

### Ejemplo guiado 3: segmento de 4096 bytes con base `00 4A 30 00` (números míos)

**Último byte:**

```text
   004A 3000
 + 0000 0FFF
 -----------
   004A 3FFF
```

**Respuestas:** P = 1; G = 0; límite = `01000`; último byte en `004A3FFF`. El primer byte del segmento está en `004A3000` (la base) y el segmento ocupa de `004A3000` a `004A3FFF`.

**Error clásico:** sumar `1000` en vez de `FFF`. `004A4000` ya es el primer byte **de afuera** del segmento.

### Tu turno 5

<details>
<summary>🔴 <strong>5.A (sin-fecha B2, 4 puntos)</strong> — Un proceso se ejecuta en un sistema con memoria virtual puramente segmentada; su primer segmento de código tiene 4096 bytes. a) Valor del campo P cuando se ejecuta la tercera instrucción. b) Qué valor del selector permite acceder al segmento. c) Valor del bit G. d) Si la base es <code>32 42 70 00</code>, dirección física del último byte.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** `P = 1`: el segmento está presente en la memoria principal (ya se ejecutaron instrucciones de él).

**b)** El índice de tabla: los 13 bits de más peso del selector apuntan al descriptor del segmento, y el bit TI (bit 2) indica la tabla de descriptores.

**c)** `G = 0`: el tamaño del segmento se expresa en bytes.

**d)** `32427000` + `00000FFF` = `32427FFF`.

**Respuesta (coincide con la R de la cátedra):** a) 1; b) índice de tabla y TI; c) 0, en bytes; d) `32 42 7F FF`.

</details>

</details>

<details>
<summary>🔴 <strong>5.B (sin-fecha-2 B3, 3 puntos)</strong> — Memoria virtual puramente segmentada, primer segmento de código de 4096 bytes. a) Valor del campo límite del descriptor. b) Bit P al ejecutar la tercera instrucción. c) Si la base es <code>00 00 10 00</code>, dirección física del último byte.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** 4096 = `1000` en hexa; en los 20 bits del campo: `01000`.

**b)** `P = 1`.

**c)** `00001000` + `00000FFF` = `00001FFF`.

**Respuesta (coincide con la R de la cátedra):** a) `01000` hexa; b) 1; c) `00001FFF`.

</details>

</details>

<details>
<summary>🔴 <strong>5.C (2025-02-18 P12, reconstruido de memoria)</strong> — Sistema con segmentación pura cuyo segmento es de 4096 bytes. a) Al ejecutar la 3ra instrucción, estado del flag P. b) Valor de G. c) Qué marca el campo límite y por qué en paginación no se utiliza. d) La dirección [base] era <code>32 70 00</code>: cómo queda la dirección [del último byte].</summary>

<details>
<summary><strong>Resolución</strong></summary>

**a)** `P = 1` (segmento presente en memoria principal).

**b)** `G = 0` (límite expresado en bytes).

**c)** El campo límite marca el **tamaño del segmento**; sirve para controlar que el desplazamiento no se salga del segmento. En paginación no se usa porque todas las páginas tienen el mismo tamaño fijo (4 KB): no hay tamaño que guardar ni que controlar.

**d)** Es el mismo bloque que 5.A. Quien lo rindió anotó la base como `32 70 00`; con la base del final original, `32 42 70 00`, el último byte está en `32 42 7F FF`. Si la base fuera literalmente `00 32 70 00`, sería `00 32 7F FF`. En los dos casos la regla es la misma: base + `FFF`.

</details>

</details>

<details>
<summary>🟠 <strong>5.D (2024-12-10 A7)</strong> — Durante la traducción de dirección virtual a física la unidad de segmentación detecta que el desplazamiento supera el campo límite del descriptor. ¿Qué ocurre?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** no se realiza el acceso. La unidad de segmentación genera una excepción por violación de la protección (el desplazamiento cae fuera del segmento): es la excepción de protección general, vector 13. El control pasa a la rutina del sistema operativo que la atiende.

⚠ No hay resolución oficial de este ítem. La respuesta sale de Angulo cap. 8 (figura 8.16: "excepción, violación") y del cap. 14 (vector 13: "exceso del límite del segmento").

</details>

</details>

## 6. ¿Cuándo la dirección lineal es la física?

### 6.1 La idea

Mirá el dibujo de §1: la paginación es la segunda etapa y **se puede apagar**. La segmentación es la primera y **no se puede apagar nunca**.

🧠 Las cuatro frases:

1. **La unidad de segmentación está siempre activada.** No es optativa: "Intel basa el control de la memoria en la segmentación".
2. **La unidad de paginación es optativa.** Se enciende poniendo en 1 el bit **PG** del registro de control **CR0**, y solo funciona en modo protegido.
3. **Paginación apagada → dirección lineal = dirección física.** A esto se lo llama **segmentación pura**. Motivo: la unidad de segmentación ubica segmentos completos, con sus posiciones consecutivas, directamente en la memoria principal; no hay otra traducción después.
4. **Paginación encendida → dirección lineal ≠ dirección física.** Es **segmentación paginada**: cada segmento se divide en páginas que se ubican en cualquier frame libre de la RAM, así que la unidad de paginación tiene que traducir la lineal a física. (Solo los 12 bits de menos peso quedan iguales, §7.)

### 6.2 El modelo plano

Si un sistema quiere trabajar **solo con paginación**, no puede apagar la segmentación. Lo que hace es "simular" que no está: carga todos los registros de segmento con selectores de descriptores con **base `00000000`** y **límite máximo** (4 GB). Así toda la memoria se ve como **un único segmento** que ocupa un espacio continuo o lineal. Eso es el **modelo plano**.

### 6.3 Qué dejar escrito en un V o F

El enunciado suele decir "justifique en 2 renglones; sin justificar se considera mal". Estructura que funciona: **(1)** veredicto, **(2)** quién calcula qué: "la unidad de segmentación calcula la dirección lineal; como la de paginación está desactivada (o activada), la lineal coincide (o no coincide) con la física, porque…".

| Segmentación | Paginación | ¿Lineal = física? | Nombre |
|---|---|---|---|
| encendida | apagada | **Sí** | segmentación pura |
| encendida | encendida | **No** | segmentación paginada |
| "apagada" | encendida | No existe: la segmentación no se apaga. Se usa el **modelo plano** | |

### Tu turno 6

<details>
<summary>🔴 <strong>6.A (2023-03-07 P5)</strong> — Si la unidad de segmentación está encendida y la de paginación no, la dirección lineal coincide con la física. ¿V o F? Justifique en 2 renglones (sin justificar se considera mal).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** **Verdadero.** La unidad de segmentación traduce la dirección virtual a dirección lineal (base + desplazamiento). Como la unidad de paginación está desactivada, no hay una segunda traducción: esa dirección lineal es directamente la dirección física con la que se accede a la memoria principal (segmentación pura).

</details>

</details>

<details>
<summary>🔴 <strong>6.B (2022-09 P13 y 2023-12 1er llamado P9)</strong> — ¿Cómo está gestionada la memoria si la dirección lineal es igual a la dirección física? / Si decimos que la dirección lineal es igual a la física, ¿de qué método hablamos?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** segmentación pura: solo actúa la unidad de segmentación y la unidad de paginación está desactivada.

Coincide con el alumno de 2022-09 ("segmentada pura", corregida como bien).

</details>

</details>

<details>
<summary>🟠 <strong>6.C (2023-12 1er llamado P8)</strong> — ¿Es optativo tener activada la unidad de segmentación?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** No. La unidad de segmentación está siempre activada y no puede desactivarse. La que es optativa es la unidad de paginación (se habilita con el bit PG de CR0).

</details>

</details>

<details>
<summary>🟠 <strong>6.D (2023-03-07 P4)</strong> — ¿Cómo se denomina el procedimiento cuando solo se precisa trabajar con paginación: al estar siempre activa la segmentación, toda la memoria física se considera como un único segmento que ocupa un espacio continuo o lineal?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** modelo plano.

El enunciado es casi textual de Angulo (cap. 8): "es preciso que toda la memoria física se considere como un único segmento […]. El modelo plano permite esta posibilidad".

</details>

</details>

<details>
<summary>🟠 <strong>6.E (2022-09 P11)</strong> — ¿Qué unidades componen la MMU?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** la unidad de segmentación y la unidad de paginación. Coincide con el alumno, corregida como bien.

</details>

</details>

## 7. Paginación: partir la dirección lineal

### 7.1 La idea

Con la paginación encendida, cada segmento se corta en **páginas de 4 KB** y la RAM en **frames** del mismo tamaño. Una página puede caer en cualquier frame, así que hace falta anotar "la página tal está en el frame cual". Con 4 GB y páginas de 4 KB hay un millón de páginas: una sola tabla de un millón de entradas ocuparía 4 MB por tarea. Por eso Intel usa **dos niveles**:

1. El **directorio de tablas de páginas**: una tabla de 1 K (1024) entradas. Hay uno por tarea y su base está en el registro de control **CR3**.
2. Cada entrada del directorio apunta a una **tabla de páginas**, también de 1 K entradas.
3. Cada entrada de la tabla de páginas dice en qué **frame** está la página.

La dirección lineal de 32 bits trae adentro los tres datos que hacen falta:

```text
 bit 31            22 21            12 11             0
 ┌──────────────────┬────────────────┬────────────────┐
 │ DIRECTORIO (10)  │   TABLA (10)   │ DESPLAZ. (12)  │
 └──────────────────┴────────────────┴────────────────┘
   qué entrada del    qué entrada de   qué byte dentro
   directorio         la tabla de pág. de la página
```

- 10 bits porque cada tabla tiene `2¹⁰` = 1024 entradas.
- 12 bits porque una página de 4 KB tiene `2¹²` = 4096 bytes.
- **El desplazamiento no se traduce**: los 12 bits de menos peso de la dirección lineal son los mismos 12 bits de menos peso de la dirección física. Lo que cambia son los 20 de arriba: se reemplazan por el número de frame.

🧠 **10 / 10 / 12.** Y con páginas de **4 MB**: **10 / 22** (10 bits de directorio y 22 de desplazamiento; no hay tabla de páginas, porque 4 MB = `2²²`).

### 7.2 La entrada del directorio y de la tabla de páginas

Las dos tienen el mismo formato: **32 bits = 20 + 12**.

| Parte | Bits | Qué es |
|---|---|---|
| Base | 20 de más peso | Los 20 bits altos de la dirección donde empieza la tabla de páginas (entrada de directorio) o el frame (entrada de tabla de páginas). Los 12 bajos de esa dirección son siempre 0 |
| Atributos | 12 de menos peso | **P** presente, **R/W** lectura/escritura, **U/S** usuario/supervisor, **A** accedido, **D** sucio (dirty), PCD, PWT y 3 bits libres para el sistema operativo |

La cátedra llama a esta entrada **descriptor de página**: "similar a un descriptor de segmento, pero sin el campo límite". Tiene **32 bits** (contra los 64 del descriptor de segmento).

Como cada tabla tiene 1024 entradas de 4 bytes, **cada tabla ocupa 4 KB: exactamente una página**.

### 7.3 Receta: partir una dirección lineal en hexa

1. Pasá los 8 dígitos hexa a binario (32 bits).
2. Cortá: **10 bits** de la izquierda, **10 bits** del medio, **12 bits** de la derecha.
3. Los 12 de la derecha son exactamente los **3 últimos dígitos hexa**: copialos sin hacer cuentas. Ese es el desplazamiento.
4. Los dos grupos de 10 bits pasalos a decimal (o dejalos en binario si no piden otra cosa): índice en el directorio e índice en la tabla de páginas.
5. Para armar la física: número de frame (20 bits = 5 dígitos hexa, sale de la entrada de la tabla de páginas) seguido de los 3 dígitos del desplazamiento.

**Atajo (mío):** para los dos grupos de 10 bits solo necesitás los 5 primeros dígitos hexa (20 bits). Escribilos en binario y partilos justo al medio.

### Ejemplo guiado 4: dirección lineal `00404A2C` (la del ejemplo guiado 2)

**Paso 1.** `0040 4A2C` = `0000 0000 0100 0000 0100 1010 0010 1100`.

**Paso 2.** Corto en 10 / 10 / 12:

```text
 0000000001 | 0000000100 | 101000101100
  directorio    tabla       desplazamiento
```

**Paso 3.** Desplazamiento = `A2C` (los tres últimos dígitos).

**Paso 4.** Directorio = `0000000001` = 1. Tabla = `0000000100` = 4.

**Recorrido:** CR3 da la base del directorio → entrada **1** del directorio → da la base de una tabla de páginas → entrada **4** de esa tabla → da el frame. Supongamos que esa entrada dice frame `00123` con P = 1:

**Paso 5.** Dirección física = `00123` seguido de `A2C` = `00123A2C`.

**Con páginas de 4 MB** la misma dirección se parte en 10 / 22: directorio = 1 y desplazamiento = `0000000100101000101100` = `004A2C`. Solo se accede al directorio.

**Qué dejar escrito:** los 32 bits con las dos rayas de corte, los nombres de los campos y, si preguntan "a qué tablas accede", los **nombres de las dos tablas** (directorio de tablas de páginas y tabla de páginas) con el índice de cada una.

### 7.4 Si te cambian el tamaño de página

La regla general (deducción mía a partir de los dos casos de Angulo): el desplazamiento tiene tantos bits como el exponente del tamaño de página, y **esos bits de menos peso son los que coinciden entre la dirección lineal y la física**.

| Tamaño de página | Potencia | Bits de desplazamiento (coinciden con la física) |
|---|---|---|
| 4 KB | `2¹²` | 12 (3 dígitos hexa) |
| 4 MB | `2²²` | 22 |
| en general `2ⁿ` bytes | | n |

### Tu turno 7

<details>
<summary>🔴 <strong>7.A (2023-03-07 P9)</strong> — Dada la dirección lineal <code>A1289CFE</code> que entra a la unidad de paginación (activa): a) a qué tablas accede suponiendo 2 niveles de acceso; b) cuántos bits tiene el descriptor de página; c) qué parte de la dirección lineal coincide con la física con páginas de 4 KB.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** `A128 9CFE` = `1010 0001 0010 1000 1001 1100 1111 1110`.

**Paso 2.** Corto en 10 / 10 / 12:

```text
 1010000100 | 1010001001 | 110011111110
  directorio    tabla       desplazamiento
```

**a)** Accede primero al **directorio de tablas de páginas** (apuntado por CR3), en la entrada `1010000100` = 644; y después a la **tabla de páginas** que indica esa entrada, en la entrada `1010001001` = 649.

**b)** El descriptor de página (entrada de la tabla de páginas) tiene **32 bits**: 20 de base del frame y 12 de atributos.

**c)** Coinciden los **12 bits de menos peso**: el desplazamiento dentro de la página, `CFE` (`110011111110`). Los 20 de más peso se reemplazan por el número de frame.

</details>

</details>

<details>
<summary>🔴 <strong>7.B (sin-fecha-3 P9)</strong> — Paginación, dirección lineal <code>00401005H</code>: índice de tabla de directorio de páginas, de tabla de páginas y desplazamiento. ¿Qué indica el bit P = 0?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** `0040 1005` = `0000 0000 0100 0000 0001 0000 0000 0101`.

**Paso 2.**

```text
 0000000001 | 0000000001 | 000000000101
```

**Respuesta:** índice en el directorio = 1; índice en la tabla de páginas = 1; desplazamiento = `005`.

**P = 0** indica que la página **no está cargada en la memoria física**. Se genera una excepción de fallo de página (vector 14) y el sistema operativo trae la página desde el disco, pone P = 1 y se reintenta el acceso (§8).

</details>

</details>

<details>
<summary>🟠 <strong>7.C (2021-12-09 P10, opción múltiple)</strong> — Seleccionar el esquema que se aplica para traducir la dirección lineal con páginas de 4 KB: a) tres campos (directorio 10 / tabla 10 / desplazamiento 12); b) dos campos (directorio 10 / desplazamiento 22).</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R):** a) tres campos, 10 / 10 / 12. El esquema de dos campos (10 / 22) es el de las páginas de 4 MB.

</details>

</details>

<details>
<summary>🟠 <strong>7.D (2021-12-09 P4, opción múltiple)</strong> — La tabla directorio de páginas… a) tiene entradas para referenciar a tablas de página; b) tiene 4096 entradas; c) está apuntada por LDTR.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R):** a) tiene entradas para referenciar a tablas de página.

Las otras: tiene 1024 entradas (1 K), no 4096 (4096 son los **bytes** que ocupa); y la apunta **CR3**, no LDTR (LDTR apunta a la tabla local de descriptores de segmento).

</details>

</details>

<details>
<summary>🔴 <strong>7.E (2024-02-27 P8)</strong> — Paginación de 2 niveles: a cuáles tablas se accede al buscar una página.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** primero al directorio de tablas de páginas (su base está en CR3; se entra con los 10 bits de más peso de la dirección lineal) y después a la tabla de páginas que indica esa entrada (se entra con los 10 bits centrales). La entrada de la tabla de páginas da el frame.

</details>

</details>

<details>
<summary>🟠 <strong>7.F (2023-12-19 P2, reconstruido de memoria)</strong> — Dirección lineal <code>00000B5B</code> y el inicio del frame en <code>00000123</code>: dirección física de la página.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** De la dirección lineal solo sirve el desplazamiento: los 12 bits de menos peso, `B5B`.

**Paso 2.** La física se arma con el frame (20 bits) seguido del desplazamiento (12 bits). Tomando `00123` como número de frame:

**Respuesta:** `00123B5B`.

⚠ El enunciado está reconstruido de memoria y es ambiguo: si `00000123` fuera la dirección de comienzo del frame (y no su número), no sería múltiplo de 4 KB, que es lo que exige la teoría. Por eso lo leo como número de frame. La regla que evalúa es la misma: **frame ++ desplazamiento, sin sumar ni traducir los 12 bits bajos**.

</details>

</details>

## 8. Bit P, fallo de página, excepciones y TLB

### 8.1 El bit P y el fallo de página

- **Bit P (presencia)** de una entrada de la tabla de páginas (o del directorio): `P = 1` → **la página está cargada en la memoria física**. `P = 0` → no está.
- Si `P = 0`, la **unidad de paginación** lo detecta y se genera la excepción de **fallo de página** (page fault), que es el **vector 14**. Esa excepción llama a una rutina del **sistema operativo**, que trae la página desde el disco (la memoria virtual) a un frame de la RAM, escribe en la entrada los 20 bits del frame y pone `P = 1`. Después la CPU **reintenta** el acceso.
- La dirección lineal que provocó el fallo queda guardada en el registro de control **CR2**: de ahí saca el sistema operativo qué página tiene que traer.
- Con dos niveles puede haber **dos fallos de página**: uno porque falta la tabla de páginas (P = 0 en el directorio) y otro porque falta la página.

🧠 Quién hace qué: **detecta** la unidad de paginación (hardware, MMU); **resuelve** el sistema operativo (software).

### 8.2 Las excepciones de la memoria virtual

Lo mismo le pasa a un segmento. La pregunta "nombre 2 excepciones relacionadas con la gestión de memoria virtual" se contesta con:

| Excepción | Vector | Quién la detecta | Cuándo |
|---|---|---|---|
| **Fallo de segmento** (segmento no presente, segment fault) | **11** | unidad de segmentación | bit P = 0 en el descriptor de segmento |
| **Fallo de página** (page fault) | **14** | unidad de paginación | bit P = 0 en la entrada del directorio o de la tabla de páginas |

Las dos son excepciones (interrupciones internas) del tipo **falta**: se detectan, se **corrigen** (el sistema operativo trae lo que faltaba) y se **vuelve a ejecutar la instrucción que las provocó**. Las otras dos que rozan el tema: protección general (vector 13, por ejemplo desplazamiento fuera del límite) y excepción de pila (vector 12).

### 8.3 Sustituir una página: el bit D

Cuando la RAM está llena, el sistema operativo saca una página para hacer lugar. Mira el bit **D (sucio)**:

- `D = 1`: la página fue escrita → antes de sacarla hay que **guardarla en disco** para no perder los cambios.
- `D = 0`: no fue modificada → se puede **sobrescribir directamente**, porque en disco hay una copia idéntica.

Una página de **código** nunca se escribe ("en ningún caso se puede escribir un segmento de código"), así que siempre tiene D = 0.

### 8.4 La TLB

Traducir una dirección con dos niveles cuesta **dos accesos a memoria** (directorio y tabla de páginas) antes del acceso al dato. Para no pagarlos siempre existe la **TLB** (Translation Lookaside Buffer, "buffer de traducción anticipada" o "tabla de traducción de direcciones lineales"):

🧠 **Es una memoria caché pequeña y muy rápida, dentro del procesador, que guarda la traducción de dirección lineal a dirección física de las últimas 32 páginas accedidas.**

- En cada acceso la CPU consulta primero la TLB. Si la página está (acierto), obtiene la dirección física en pocos nanosegundos, sin ir a las tablas.
- Si no está (fallo), se recorre directorio y tabla de páginas, y la traducción se guarda en la TLB.
- Es de acceso por contenido (memoria asociativa, CAM). La cátedra aclara en su guía: "no estudie estructura y funcionamiento de la TLB". Con la definición alcanza.
- Es **el mecanismo que reduce la sobrecarga de la paginación**.

### Tu turno 8

<details>
<summary>🟠 <strong>8.A (2021-12-09 P8, opción múltiple)</strong> — En la tabla de páginas, si el bit P es 1 indica que…</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R):** la página está cargada en la memoria física.

</details>

</details>

<details>
<summary>🔴 <strong>8.B (2022-05 A7 y C6)</strong> — Indique el nombre de 2 excepciones que se relacionan con la gestión de memoria virtual.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** fallo de segmento (segmento no presente, vector 11) y fallo de página (page fault, vector 14).

**El alumno contestó "falta, aborto" y se la corrigieron como mal:** esos son **tipos** de excepción (falta, trampa, aborto), no nombres de excepciones. Lo que se pide es qué excepciones concretas dispara la memoria virtual: la ausencia de un segmento y la ausencia de una página.

</details>

</details>

<details>
<summary>🔴 <strong>8.C (2023-12-19 P12)</strong> — Vector 14: ¿qué unidad de la CPU lo detecta? ¿De dónde se saca la información para resolverla?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** el vector 14 es el fallo de página. Lo detecta la **unidad de paginación** de la MMU, al encontrar P = 0 en la entrada del directorio o de la tabla de páginas. La página faltante se trae desde el **disco (memoria virtual)** con una rutina del sistema operativo; la dirección lineal que provocó el fallo queda guardada en el registro de control **CR2**.

⚠ La segunda parte es ambigua (enunciado de memoria): "de dónde se saca la información" puede apuntar a CR2 (qué dirección falló) o al disco (de dónde viene la página). Poné las dos cosas: entran en un renglón.

</details>

</details>

<details>
<summary>🟠 <strong>8.D (2025-12-02 P5)</strong> — ¿Qué tipo de interrupción es cuando no hay un segmento o una página?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** una **excepción** (interrupción interna, la genera el propio procesador) de tipo **falta**: se detecta, el sistema operativo la corrige trayendo el segmento o la página que faltaba, y se vuelve a ejecutar la instrucción que la provocó. Son el fallo de segmento (vector 11) y el fallo de página (vector 14).

</details>

</details>

<details>
<summary>🔴 <strong>8.E (sin-fecha A6 y 2024-02-21 P2)</strong> — ¿Qué es el buffer de traducción anticipada (TLB) y qué información guarda? / Definición de TLB.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta (R de la cátedra):** es una memoria de reducida capacidad que guarda la dirección lineal y la dirección física de las últimas 32 páginas accedidas.

Para una definición completa agregá: es una caché ultrarrápida interna al procesador que evita los dos accesos a memoria (directorio y tabla de páginas) en cada traducción.

</details>

</details>

<details>
<summary>🟠 <strong>8.F (2024-12-10 A6)</strong> — ¿Hay alguna consideración que contemplar antes de sustituir una página almacenada en RAM cuyo contenido es CÓDIGO? Justifique.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Respuesta:** no hace falta guardarla en disco antes de sustituirla. Antes de reemplazar una página se mira el bit D (sucio): si fue escrita hay que salvarla en la memoria virtual. Una página de código no se modifica (el código no se puede escribir), su bit D está en 0 y en disco hay una copia idéntica, así que se puede sobrescribir directamente.

⚠ No hay resolución oficial. La respuesta combina dos frases de Angulo: la del bit D (cap. 9) y "en ningún caso se puede escribir un segmento de código" (cap. 8).

</details>

</details>

## 9. Las dos cuentas: frames y páginas de una imagen virtual

### 9.1 Frames = memoria / tamaño de página

La RAM se divide en frames del tamaño de una página. La cuenta es una división de potencias de 2.

🧠 Tabla de prefijos: **K = `2¹⁰`**, **M = `2²⁰`**, **G = `2³⁰`**. Página de 4 KB = `2¹²` bytes; página de 4 MB = `2²²` bytes.

**Receta:**

1. Pasá la memoria a potencia de 2 en **bytes** (ojo si la dan como matriz o con celdas de varios bytes: primero calculá los bytes totales).
2. Pasá la página a potencia de 2.
3. **Restá los exponentes.**
4. Volvé a escribir el resultado con prefijo (K, M) y decí qué es: "frames".

$$
\text{cantidad de frames} = \frac{\text{tamaño de la memoria}}{\text{tamaño de la página}}
$$

**Al revés:** tamaño de la RAM = cantidad de frames × tamaño de página (se **suman** los exponentes). Y "cuántos bits hacen falta para numerar los frames" = el exponente del resultado.

### Ejemplo guiado 5: RAM de 4 GB con páginas de 4 KB (guía de paginación de la cátedra)

**Paso 1.** 4 GB = `2²` × `2³⁰` = `2³²` bytes.

**Paso 2.** 4 KB = `2¹²` bytes.

**Paso 3.**

$$
\frac{2^{32}}{2^{12}} = 2^{20}
$$

**Respuesta:** `2²⁰` = 1 M de frames (1 048 576). Para identificar el número de frame hacen falta **20 bits** (por eso la entrada de la tabla de páginas guarda 20 bits de base).

### 9.2 ¿En cuántas páginas queda dividida una imagen virtual?

La **imagen virtual** de un programa es su copia en disco dividida en secciones (segmentos de código, de datos y de pila), lista para ir cargándose de a pedazos. En segmentación paginada **cada segmento se divide en páginas por separado**: una página pertenece a un solo segmento, no se comparte entre dos.

**Receta:**

1. Pasá **todo a la misma unidad** que la página (cuidado con B, KB y MB mezclados).
2. **Para cada segmento:** tamaño / tamaño de página, **redondeado hacia arriba**. Un segmento de 100 bytes ocupa 1 página entera.
3. **Sumá** las páginas de todos los segmentos.

$$
\text{páginas} = \sum_{\text{segmentos}} \left\lceil \frac{\text{tamaño del segmento}}{\text{tamaño de la página}} \right\rceil
$$

El símbolo ⌈ ⌉ es "redondear hacia arriba".

### Ejemplo guiado 6: código de 9000 bytes, datos de 20 KB y pila de 512 bytes, páginas de 4 KB (números míos)

| Segmento | Tamaño | Tamaño / 4096 | Páginas |
|---|---|---|---|
| Código | 9000 B | 2,197 | **3** |
| Datos | 20 KB = 20 480 B | 5 | **5** |
| Pila | 512 B | 0,125 | **1** |
| **Total** | | | **9** |

**Respuesta:** 9 páginas.

**Error clásico:** sumar primero todos los tamaños (29 992 B) y dividir una sola vez: da 7,32 → 8 páginas. Está mal porque junta en una misma página pedazos de segmentos distintos.

**Qué dejar escrito:** la tablita con una fila por segmento y el redondeo a la vista.

### Tu turno 9

<details>
<summary>🔴 <strong>9.A (2022-09 P14 y 2025-02-10 P12)</strong> — ¿En cuántos frames de página se puede dividir una memoria de 8 GB si la página es de 4 KB?</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1.** 8 GB = `2³` × `2³⁰` = `2³³` bytes. **Paso 2.** 4 KB = `2¹²` bytes.

**Paso 3.**

$$
\frac{2^{33}}{2^{12}} = 2^{21} = 2 \cdot 2^{20}
$$

**Respuesta:** 2 M de frames (2 097 152). Coincide con el alumno de 2022-09 ("2M", corregida como bien).

</details>

</details>

<details>
<summary>🔴 <strong>9.B (2024-12-10 A8)</strong> — ¿En cuántos frames queda dividida una memoria de 1 GB si la página es de 4 KB?</summary>

<details>
<summary><strong>Resolución</strong></summary>

$$
\frac{2^{30}}{2^{12}} = 2^{18} = 2^{8} \cdot 2^{10}
$$

**Respuesta:** 256 K frames (262 144).

</details>

</details>

<details>
<summary>🔴 <strong>9.C (2024-12-03 P10)</strong> — RAM constituida por 256 K marcos de página con páginas de 4 KBytes: tamaño de la RAM.</summary>

<details>
<summary><strong>Resolución</strong></summary>

Es la cuenta al revés: se multiplican (se suman los exponentes). 256 K = `2⁸` × `2¹⁰` = `2¹⁸` marcos.

$$
2^{18} \cdot 2^{12} = 2^{30}
$$

**Respuesta:** `2³⁰` bytes = 1 GB.

</details>

</details>

<details>
<summary>🟠 <strong>9.D (2026-02-24 P11, reconstruido de memoria)</strong> — Memoria de 256 × 256 con celdas de 32 bits: cuántos frames para que entre completa en una RAM de páginas de 4 KB.</summary>

<details>
<summary><strong>Resolución</strong></summary>

**Paso 1 — bytes totales.** 256 × 256 = `2⁸` × `2⁸` = `2¹⁶` celdas. Cada celda tiene 32 bits = 4 bytes = `2²` bytes. Total: `2¹⁸` bytes = 256 KB.

**Paso 2.**

$$
\frac{2^{18}}{2^{12}} = 2^{6}
$$

**Respuesta:** 64 frames.

⚠ El enunciado es de memoria; leo "256 × 256" como 65 536 celdas. La trampa que evalúa es no olvidarse de pasar las celdas de 32 bits a bytes (× 4) antes de dividir.

</details>

</details>

<details>
<summary>🔴 <strong>9.E (2025-02-18 P11)</strong> — Sistema con segmentación paginada, páginas de 4 KB: 1 segmento de pila de 200 B, 2 de código de 2048 B y 1 de datos de 64 KB. ¿Cuántas páginas se necesitan?</summary>

<details>
<summary><strong>Resolución</strong></summary>

| Segmento | Tamaño | Tamaño / 4096 | Páginas |
|---|---|---|---|
| Pila | 200 B | 0,05 | 1 |
| Código 1 | 2048 B | 0,5 | 1 |
| Código 2 | 2048 B | 0,5 | 1 |
| Datos | 64 KB | 16 | 16 |
| **Total** | | | **19** |

**Respuesta:** 19 páginas.

Si se sumaran los tamaños antes de dividir daría 18 (69 832 B / 4096 = 17,05): es el error típico. Cada segmento ocupa sus propias páginas.

</details>

</details>

<details>
<summary>🔴 <strong>9.F (2025-12-16 P3)</strong> — Imagen virtual de un programa de 201 MB de código, 256 MB de datos y 100 B reservados para la pila: ¿en cuántas páginas de 4 MB se puede dividir?</summary>

<details>
<summary><strong>Resolución</strong></summary>

| Segmento | Tamaño | Tamaño / 4 MB | Páginas |
|---|---|---|---|
| Código | 201 MB | 50,25 | 51 |
| Datos | 256 MB | 64 | 64 |
| Pila | 100 B | casi 0 | 1 |
| **Total** | | | **116** |

**Respuesta:** 116 páginas de 4 MB.

Sumando todo antes de dividir daría 115 (457 MB + 100 B → 114,25): mal por el mismo motivo que en 9.E.

</details>

</details>

<details>
<summary>⚪ <strong>9.G (2025-12-02 P13, enunciado sin datos)</strong> — Imagen virtual con un segmento de datos, uno de código y uno de pila (tamaños en bytes): ¿en cuántas páginas queda dividida?</summary>

<details>
<summary><strong>Resolución</strong></summary>

El relato no trae los números ("sacado de los ejercicios de los parciales de 2025"). Es la misma receta de 9.E y 9.F: dividir cada segmento por el tamaño de página, redondear hacia arriba cada uno y sumar. Practicala con el ejemplo guiado 6 y con el Checkpoint.

</details>

</details>

## Resumen en una página

**El camino:** dirección virtual `selector:desplazamiento` (46 bits) → **unidad de segmentación** (siempre activa) → dirección **lineal** (32) → **unidad de paginación** (optativa, bit PG de CR0) → dirección **física** (32). Las dos unidades forman la **MMU**.

**Modos:**

- Modo real: el registro de segmento tiene la **base**; desplazamiento de 16 bits → segmento máximo **64 KB**; 1 MB; sin memoria virtual, multitarea ni paginación.
- Modo protegido: el registro de segmento tiene el **selector**; desplazamiento de 32 bits; segmento de hasta 4 GB.
- FS y GS: 16 bits, segmentos de datos extra. Registros de control: CR0 (PE, PG), CR2 (dirección del fallo), CR3 (base del directorio).

**Selector (16 bits):** `ÍNDICE (13) | TI (1) | RPL (2)`. TI = 0 → GDT; TI = 1 → LDT. RPL 0 = máximo privilegio. Último dígito hexa: 0–3 → GDT, 4–7 → LDT, 8–B → GDT, C–F → LDT.

**Descriptor de segmento (64 bits):** base 32 + límite 20 + atributos 12. P = 1 presente. G = 0 límite en bytes (máx. 1 MB); G = 1 en páginas de 4 KB (máx. 4 GB). GDT → GDTR; LDT (una por tarea) → LDTR.

**Dirección lineal = base + desplazamiento.** Base = lineal − desplazamiento.

**Segmento de 4096 bytes (`1000` hexa), segmentación pura:** P = 1 · G = 0 · límite `01000` · último byte = base + `FFF`.

**Desplazamiento > límite:** excepción por violación de protección (protección general, vector 13). No se accede.

**Lineal = física** ⇔ paginación apagada ⇔ segmentación pura. Con paginación encendida no coinciden (segmentación paginada). La segmentación **no** es optativa. Solo paginación → **modelo plano** (base 0, límite máximo, un único segmento).

**Dirección lineal con páginas de 4 KB:** `DIRECTORIO (10) | TABLA (10) | DESPLAZAMIENTO (12)`. Con 4 MB: `10 | 22`. Los 12 bits bajos (3 dígitos hexa) son iguales en la lineal y en la física. CR3 → directorio (1 K entradas) → tabla de páginas (1 K entradas) → frame. Entrada o descriptor de página: **32 bits** = 20 de base + 12 de atributos (P, R/W, U/S, A, D). Física = frame (20 bits) seguido del desplazamiento (12 bits).

**Bit P de página:** 1 = cargada en memoria física; 0 → **fallo de página, vector 14**, lo detecta la unidad de paginación, lo resuelve el sistema operativo trayendo la página del disco. **Excepciones de memoria virtual:** fallo de segmento (11) y fallo de página (14); son faltas. Bit D = 1 → guardar en disco antes de sustituir; el código nunca tiene D = 1.

**TLB:** caché interna de reducida capacidad con la traducción lineal → física de las últimas 32 páginas; reduce la sobrecarga de la paginación.

**Frames** = memoria / página (restar exponentes): 1 GB → 256 K; 4 GB → 1 M; 8 GB → 2 M (páginas de 4 KB). **Páginas de una imagen virtual:** redondear hacia arriba **cada segmento** y sumar.

## Errores típicos

1. **Invertir TI.** 0 es GDT (global) y 1 es LDT (local).
2. **Tomar 14 o 16 bits como índice.** El índice son los 13 de más peso; si lo pasás a decimal sin sacar los 3 últimos bits te da 8 veces más.
3. **Partir la dirección lineal de a dígitos hexa.** Los campos de 10 bits no coinciden con dígitos: hay que pasar a binario. Lo único que sale directo es el desplazamiento (3 últimos dígitos).
4. **Sumar `1000` para el último byte** del segmento de 4096 bytes. Es base + `FFF`.
5. **Decir que con las dos unidades encendidas lineal = física.** Solo coinciden si la paginación está apagada.
6. **Decir que la segmentación es optativa** o que "se apaga" para paginar. Nunca se apaga: se usa el modelo plano.
7. **Contestar tipos de excepción** (falta, aborto) cuando piden nombres de excepciones de memoria virtual (fallo de segmento, fallo de página).
8. **Confundir quién detecta con quién resuelve** el fallo de página: detecta la unidad de paginación, resuelve el sistema operativo.
9. **Sumar los segmentos antes de dividir** en la cuenta de páginas. Se redondea segmento por segmento.
10. **Mezclar unidades** (B, KB, MB) o dividir bits por bytes en la cuenta de frames.
11. **Decir que el directorio tiene 4096 entradas** o que lo apunta LDTR: tiene 1024 y lo apunta CR3.
12. **Justificar 64 KB con el bus o con la memoria de 1 MB.** La justificación es el desplazamiento de 16 bits.
13. **No justificar un V o F.** Sin justificación se considera mal aunque el veredicto esté bien.

## Checkpoint

Cinco preguntas con formato de final, para hacer **con reloj: 15 minutos**, en papel y sin mirar nada. No es una hoja real: son enunciados reales de este bloque con los números cambiados (la 3 es textual). Cada una vale 1 punto, sin puntaje parcial. **Con 4 bien, el bloque está listo; con 3, repasá la sección que falló.**

1. El registro de segmento de un acceso a una instrucción vale `0F27`, la dirección lineal es `0804A3F0` y el desplazamiento `000023F0`. Indicar a qué tabla accede, con qué valor binario del índice y cuál es la dirección de comienzo (BASE) del segmento.
2. Dada la dirección lineal `C0A81234` que entra a la unidad de paginación (activa): a) a qué tablas accede suponiendo 2 niveles de acceso; b) cuántos bits tiene el descriptor de página; c) qué parte de la dirección lineal coincide con la física con páginas de 4 KB.
3. Si la unidad de segmentación está encendida y la de paginación no, la dirección lineal coincide con la física. ¿V o F? Justifique en 2 renglones.
4. ¿En cuántos frames queda dividida una memoria de 16 GB si la página es de 4 KB?
5. Sistema con segmentación paginada y páginas de 4 KB: un segmento de código de 10 KB, uno de datos de 5000 B y uno de pila de 100 B. ¿Cuántas páginas se necesitan?

<details>
<summary><strong>Corrección del Checkpoint</strong></summary>

**1) (variante de 2023-03-07 P2)** `0F27` = `0000 1111 0010 0111`. Tres bits de la derecha: `111` → TI = 1, RPL = 3. Índice: `0000111100100` (484). Base = `0804A3F0` − `000023F0` = `08048000`.

**Respuesta:** accede a la **LDT**; índice `0000111100100`; BASE = `08048000`.

**2) (variante de 2023-03-07 P9)** `C0A8 1234` = `1100 0000 1010 1000 0001 0010 0011 0100`.

```text
 1100000010 | 1010000001 | 001000110100
```

**a)** Directorio de tablas de páginas, entrada `1100000010` (770), y tabla de páginas, entrada `1010000001` (641). **b)** 32 bits (20 de base + 12 de atributos). **c)** Los 12 bits de menos peso: `234`.

**3) (2023-03-07 P5, textual)** **Verdadero.** La unidad de segmentación calcula la dirección lineal (base + desplazamiento); como la unidad de paginación está desactivada no hay otra traducción, y la dirección lineal es la dirección física (segmentación pura).

**4) (variante de la familia de frames)** 16 GB = `2³⁴` bytes; 4 KB = `2¹²` bytes.

$$
\frac{2^{34}}{2^{12}} = 2^{22}
$$

**Respuesta:** 4 M de frames (4 194 304).

**5) (variante de 2025-02-18 P11)** Código: 10 240 / 4096 = 2,5 → 3. Datos: 5000 / 4096 = 1,22 → 2. Pila: 100 / 4096 → 1.

**Respuesta:** 3 + 2 + 1 = **6 páginas**. (Sumando antes de dividir daría 4: mal.)

</details>

Cuando termines esta guía, los ítems de segmentación y paginación de los finales 2024-07-23, 2024-07-30 y 2025-07-29 te esperan en el simulacro: son de estas mismas familias.

---

*Guía generada el 2026-12-10. Fuentes: Angulo, capítulos 8 (memoria segmentada) y 9 (paginación), y del capítulo 14 solo los vectores 11 a 14 y el bit PE de CR0; guías de estudio de segmentación y de paginación 2022 de la cátedra; Quiroga, capítulo 9, apartado 9.8; y `examenes/INDICE.md` (24 finales, con las resoluciones de la cátedra de `sin-fecha` y `sin-fecha-2`). Los ejemplos guiados 1 a 4 y 6 y el Checkpoint usan números propios; el ejemplo guiado 5 es de la guía de paginación. Descomposiciones de selectores y direcciones, sumas en hexadecimal y cuentas de potencias verificadas con Python.*
