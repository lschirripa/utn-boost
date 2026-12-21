**Formato del final:** 16 preguntas, se aprueba con 9, no hay puntaje parcial. En toda respuesta: **unidad** (bits, KB, ns), **base** (`h` o "decimal") y, en los V o F, la **justificación** (sin ella cuenta mal). Todas las cuentas de direcciones van en hexadecimal.

## 0 · Tabla de decisión: ¿qué me están pidiendo?

| El enunciado dice… | Herramienta | Dónde |
|---|---|---|
| rango en C2, mayor positivo, "¿entra en un word?" | $-2^{n-1}$ a $2^{n-1}-1$ | 1.2 |
| suma de dos hexa y flags S Z V C; "signo de los operandos"; "¿A > B?" | suma en binario con fila de acarreos | 1.3 |
| pasar a IEEE 754 / rangos de overflow y underflow / cero, infinito | 1 · 8 · 23, exceso 127 | 1.4 |
| "cómo queda guardado en memoria" un dato de varios bytes | little endian | 1.5 |
| memoria `m × n`: bits de dirección, MAR, MDR, capacidad, rango hexa, pastillas | $m=2^{k}$ | 2.1 |
| bits de etiqueta / línea / byte | $\log_2$ de bloque y de caché/bloque | 2.2 |
| caché dibujada → dirección del dato o tamaño de la MP | pegar etiqueta + línea + posición | 2.3 |
| política de sustitución, de escritura, sinónimo, componentes | definiciones | 2.4 |
| tiempo de acceso con % de aciertos | $h\,T_C+(1-h)(T_C+T_M)$ | 2.5 |
| selector → tabla, índice, RPL | 13 · 1 · 2 | 3.2 |
| base, dirección lineal, límite, bit G, "segmento de 4096 bytes" | lineal = base + desplazamiento | 3.3 |
| "¿la lineal es la física?" | solo sin paginación | 3.4 |
| partir la dirección lineal, dirección física con paginación | 10 · 10 · 12 | 3.5 |
| cantidad de frames / páginas de una imagen virtual | dividir; redondear por segmento | 3.6 |
| bit P, fallo de página, TLB | definiciones | 3.7 |
| dirección física de una instrucción, de un dato o de la pila | segmento × 10h + desplazamiento | 4.2 |
| valor de SP después de PUSH / POP / PUSHA | ∓ 2, ∓ 10h | 4.3 |
| "valor de IP después de…" | IP + tamaño, o destino | 4.4 |
| tamaño de la instrucción, código de máquina | dirección siguiente − actual | 4.5 |
| "¿qué modo de direccionamiento?" | mirar el operando | 4.6 |
| CMP + salto: ¿salta? | banderas de la última aritmética | 4.7 |
| "¿qué queda en AX?" con un código | tabla de traza | 4.8 |
| ROL, ROR, SHL, SHR, SAR, RCL, RCR | qué bit entra | 4.9 |
| IF, INTR, INTA, NMI, PIC, cantidad de interrupciones | definiciones | 5.1 |
| IP después de `INT n` + `IRET`; qué queda en la pila | IP + 2, CS igual | 5.2 |
| falta, trampa, aborto; número de vector | tabla | 5.3 |
| GHz → período, ciclo de máquina | $T=1/f$, × 8 | 6.1 |
| MUX, DEMUX, decodificador, biestables, sumadores | tabla | 6.2 |
| pipeline, superescalar, Flynn, predicción, DMA, hilos | una línea cada uno | 6.3 |

## 1 · Números

### 1.1 Lo que se escribe en el margen apenas empieza

| Hex | Bin | Hex | Bin | Hex | Bin | Hex | Bin |
|---|---|---|---|---|---|---|---|
| 0 | `0000` | 4 | `0100` | 8 | `1000` | C | `1100` |
| 1 | `0001` | 5 | `0101` | 9 | `1001` | D | `1101` |
| 2 | `0010` | 6 | `0110` | A | `1010` | E | `1110` |
| 3 | `0011` | 7 | `0111` | B | `1011` | F | `1111` |

- K = $2^{10}$ · M = $2^{20}$ · G = $2^{30}$ · T = $2^{40}$. Multiplicar = sumar exponentes; dividir = restar.
- $2^{4}=16$ · $2^{7}=128$ · $2^{8}=256$ · $2^{10}=1024$ · $2^{12}=4096$ · $2^{15}=32\,768$ · $2^{16}=65\,536$.
- byte 8 bits · word 16 · doubleword 32 · quadword 64. Un dígito hexa = 4 bits.
- Máximo con $k$ dígitos en base $B$: $B^{k}-1$. Con $n$ bits: $2^{n}$ combinaciones.
- Cambio de base: a decimal, dígito × peso; desde decimal, divisiones sucesivas (parte entera) y multiplicaciones (fracción); entre binario y hexa, grupos de 4 **desde la coma**.

### 1.2 Enteros con signo

| Formato, $n$ bits | Rango |
|---|---|
| sin signo | $0$ a $2^{n}-1$ |
| complemento a 2 (auténtico) | $-2^{n-1}$ a $2^{n-1}-1$ |
| complemento a 1 (restringido) | $\pm(2^{n-1}-1)$, con dos ceros (`00…0` y `11…1`) |

1. Complemento a 2 de un número: invertir todos los bits y sumar 1.
2. Leer un número en C2: si empieza en 0 es positivo y se lee directo; si empieza en 1, complementarlo y ponerle el signo menos.
3. Escribir siempre **todos los bits del formato** (un word son 16, aunque el número sea chico).

- Mayor positivo: `7F` (byte), `7FFF` (word). Más negativo: `80` = −128, `8000` = −32 768.
- Primer positivo que no entra: $2^{n-1}$.

### 1.3 Suma como la hace la ALU y flags

1. Pasar los dos operandos a binario, uno debajo del otro.
2. Sumar de derecha a izquierda anotando la fila de acarreos.
3. Leer los flags del resultado.

| Fila | b7 | b6 | … | b0 |
|---|---|---|---|---|
| acarreos | $c_8$ (sale) | $c_7$ | … | |
| A | | | | |
| B | | | | |
| resultado | | | | |

| Flag | Vale 1 cuando… | Sirve para |
|---|---|---|
| S | el bit más alto del resultado es 1 | signo del resultado |
| Z | el resultado es todo ceros | iguales |
| C | sale acarreo del último bit ($c_8$) | overflow **sin** signo |
| V | último acarreo ≠ penúltimo ($c_8\neq c_7$) | overflow **con** signo |

- V solo puede dar 1 si los dos operandos tienen el mismo signo. Por eso, con los flags dados: V=1, S=1, C=0 ⇒ sumaron dos positivos; V=1, S=0, C=1 ⇒ dos negativos.
- Sin signo se mira C; con signo se mira V. En una suma con signo el acarreo final se desprecia: C=1 no es error.
- Resta: $A-B=A+C2(B)$. CMP es una resta que no guarda el resultado. Z=1 ⇒ iguales.
- "¿A > B?" con los flags de la resta: V=1 y S=0 ⇒ $A>B$; V=1 y S=1 ⇒ $A<B$. En el sumador, C=1 ⇒ $A\ge B$ (en x86, el C de SUB y CMP es préstamo: al revés).
- SBB y ADC usan el C anterior.

### 1.4 IEEE 754

| | Signo | Característica | Mantisa | Exceso |
|---|---|---|---|---|
| simple (32) | 1 | 8 | 23 | 127 |
| doble (64) | 1 | 11 | 52 | 1023 |

Decimal → hexa:

1. Signo: 0 positivo, 1 negativo.
2. Pasar el valor absoluto a binario (entera por divisiones, fracción por multiplicaciones).
3. Normalizar: $1{,}M\times 2^{P}$.
4. Característica = $P+127$, en 8 bits.
5. Mantisa = lo que sigue a la coma, completando con ceros hasta 23. El `1,` de adelante **no** se guarda.
6. Escribir los 32 bits de corrido y cortar de a 4. Los grupos no coinciden con los campos.

Hexa → decimal: el camino inverso; $P$ = característica − 127.

- Cero: `00000000h` y `80000000h`. $+\infty$: `7F800000h`. $+1$: `3F800000h`.
- Exponente de −126 a +127 (doble: −1022 a +1023).
- Underflow: $\lvert x\rvert<2^{-126}$, sin contar el 0. Overflow: $\lvert x\rvert\ge 2^{128}$. Doble: $2^{-1022}$ y $2^{1024}$.

### 1.5 Endian y códigos

- Little endian (Intel): el byte menos significativo en la dirección más baja. Se invierte el orden de los **bytes**, no de los dígitos. Big endian: como se lee.
- No aplica a un dato de un solo byte.
- ASCII: 7 bits; los dígitos van de `30h` a `39h`. Unicode: todos los alfabetos. BCD: 4 bits por dígito decimal.

## 2 · Memoria y caché

### 2.1 Memoria `m × n`

`m` = cantidad de posiciones, `n` = bits por posición.

| Piden | Cuenta |
|---|---|
| bits de dirección, líneas del bus de direcciones, tamaño del MAR | escribir $m=2^{k}$; la respuesta es $k$ |
| líneas de datos, tamaño del MDR | $n$ |
| capacidad | $m\cdot n$ bits; dividido 8, bytes |
| tamaño potencial con $k$ bits de dirección | $2^{k}$ posiciones |
| cantidad de pastillas | total en bits / pastilla en bits |

Rango en hexa:

1. $k$ = bits de dirección.
2. $k/4$ = cantidad de `F`. Si sobran bits, va un dígito más adelante: resto 1 → `1`, resto 2 → `3`, resto 3 → `7`.
3. El rango va desde `00…0` (misma cantidad de dígitos) hasta ese número.

Al revés (dan el rango): contar los bits de la última dirección → $m=2^{k}$ → multiplicar por $n$.

- En pastillas, pasar todo a bits antes de dividir: "8 MB" son bytes y "512K × 4" son bits.

### 2.2 Partir la dirección: etiqueta / línea / byte

| Etiqueta | Línea | Byte (posición) |
|---|---|---|
| lo que queda | $\log_2(\text{caché}/\text{bloque})$ | $\log_2(\text{bloque})$ |

1. Total de bits = $\log_2$ del tamaño de la **memoria principal**.
2. Byte = $\log_2$ del tamaño del bloque (o línea).
3. Línea = $\log_2$ de la cantidad de líneas = caché / bloque. La memoria principal no entra en esta cuenta.
4. Etiqueta = total − línea − byte.

| Organización | Qué cambia |
|---|---|
| correspondencia directa | la receta de arriba |
| asociativa de $n$ vías | las líneas se cuentan con el tamaño de **una vía** (caché / $n$) |
| totalmente asociativa | no hay campo línea: etiqueta = total − byte; la etiqueta identifica el bloque de la memoria principal |

- Capacidad de la caché = líneas × bytes por línea × vías.

### 2.3 Caché dibujada

1. Leer del dibujo la etiqueta, el número de línea y la posición del dato dentro de la línea.
2. Pasar cada uno a binario **con todos los bits de su campo** (la línea 5 de 32 es `00101`).
3. Pegar etiqueta, línea y posición, en ese orden.
4. Agrupar de a 4 **desde la derecha** y pasar a hexa.

- Tamaño de la memoria principal = $2^{\text{etiqueta}+\text{línea}+\text{posición}}$.

### 2.4 Definiciones que se preguntan

| Pregunta | Respuesta |
|---|---|
| sinónimo de asociativa de una vía | correspondencia directa |
| política de sustitución en correspondencia directa | ninguna: cada bloque tiene una sola línea posible |
| políticas de sustitución (n vías, totalmente asociativa) | LRU, FIFO, Random |
| escribe a la vez en caché y memoria principal | escritura inmediata (*write through*) |
| escribe solo en caché y actualiza después | escritura obligada o diferida (*write back*) |
| por qué acierta la caché | vecindad (localidad) espacial y temporal |
| 3 componentes de un sistema caché | memoria de etiquetas, memoria de datos y controlador |
| DRAM | condensador, necesita refresco, más lenta, más capacidad: memoria principal |
| SRAM | biestable, rápida y cara: caché |
| coherencia de caché entre núcleos | protocolo MESI: Modified, Exclusive, Shared, Invalid |

Sustitución = qué línea saco. Escritura = cuándo actualizo la memoria principal. Son preguntas distintas.

### 2.5 Tiempo de acceso

$$
T=h\cdot T_C+(1-h)\cdot(T_C+T_M)
$$

$h$ = proporción de aciertos (90 % → 0,9), $T_C$ = tiempo de la caché, $T_M$ = tiempo de la memoria principal.

## 3 · Segmentación y paginación

### 3.1 El camino

Dirección virtual `selector:desplazamiento` (46 bits) → **unidad de segmentación** (siempre activa) → dirección **lineal** (32) → **unidad de paginación** (optativa, bit PG de CR0) → dirección **física** (32). Las dos unidades forman la **MMU**, que está dentro del procesador.

| | Modo real | Modo protegido |
|---|---|---|
| el registro de segmento (16 bits en los dos) guarda | la base | el selector |
| desplazamiento | 16 bits → segmento máximo 64 KB | 32 bits → segmento de hasta 4 GB |
| memoria | 1 MB | 4 GB física, memoria virtual |
| paginación, multitarea | no | sí |

- Registros de control: CR0 (PE, PG) · CR2 (dirección que provocó el fallo de página) · CR3 (base del directorio de páginas).
- Para paginar: primero PE (modo protegido) y después PG. En modo real no se puede.
- 64 KB se justifica por el desplazamiento de 16 bits, no por el bus.

### 3.2 Selector (16 bits)

| Índice | TI | RPL |
|---|---|---|
| 13 bits | 1 bit | 2 bits |

1. Pasar el selector a binario (16 bits).
2. Los 2 bits de la derecha son el RPL (0 = máximo privilegio).
3. El bit siguiente es TI: 0 → GDT (global), 1 → LDT (local).
4. Los 13 de la izquierda son el índice = selector / 8, sin resto.

- Atajo con el último dígito hexa: 0 a 3 → GDT · 4 a 7 → LDT · 8 a B → GDT · C a F → LDT.
- La GDT se ubica con GDTR; la LDT (una por tarea), con LDTR.

### 3.3 Descriptor y dirección lineal

Descriptor de segmento: 64 bits = base 32 + límite 20 + atributos 12.

$$
\text{lineal}=\text{base}+\text{desplazamiento}\qquad\text{base}=\text{lineal}-\text{desplazamiento}
$$

- P = 1: segmento presente en memoria.
- G = 0: el límite se mide en bytes (máximo 1 MB). G = 1: en páginas de 4 KB (máximo 4 GB).
- Desplazamiento mayor que el límite: excepción de protección general (vector 13). No se accede.
- **Segmento de 4096 bytes** (`1000h`), segmentación pura: P = 1 · G = 0 · límite `01000` · último byte = base + `FFF`.

### 3.4 ¿La lineal es la física?

| Situación | Nombre | ¿Lineal = física? |
|---|---|---|
| paginación apagada | segmentación pura | sí |
| paginación encendida | segmentación paginada | no |
| "solo paginación" | modelo plano: un único segmento, base 0 y límite máximo | la segmentación sigue activa |

La segmentación no es optativa y nunca se apaga.

### 3.5 Paginación

| Página | Directorio | Tabla | Desplazamiento |
|---|---|---|---|
| 4 KB | 10 | 10 | 12 |
| 4 MB | 10 | no hay | 22 |

1. Pasar la dirección lineal a binario (32 bits). Los campos de 10 bits no coinciden con dígitos hexa.
2. Cortar 10 · 10 · 12.
3. CR3 → directorio (1024 entradas) → tabla de páginas (1024 entradas) → frame.
4. Física = frame (20 bits, 5 dígitos hexa) seguido del desplazamiento (12 bits, los 3 dígitos hexa bajos **de la lineal**).

- Entrada de la tabla (descriptor de página): 32 bits = 20 de base + 12 de atributos (P, R/W, U/S, A, D).
- Los 3 últimos dígitos hexa son iguales en la lineal y en la física.

### 3.6 Frames y páginas

$$
\text{frames}=\frac{\text{memoria física}}{\text{tamaño de página}}
$$

- Con páginas de 4 KB ($2^{12}$): 1 GB → 256 K · 4 GB → 1 M · 8 GB → 2 M (restar exponentes).
- Páginas de una imagen virtual: dividir **cada segmento** por el tamaño de página, redondear hacia arriba y recién ahí sumar.

### 3.7 Bit P, fallo de página y TLB

- P = 1: la página está cargada en memoria física. P = 0: **fallo de página, vector 14**.
- Lo detecta la unidad de paginación; lo resuelve el sistema operativo trayendo la página del disco. La dirección queda en CR2.
- Excepciones de memoria virtual (por nombre): segmento no presente (11) y fallo de página (14). Las dos son faltas.
- Bit D = 1: la página se modificó y hay que guardarla en disco antes de sustituirla. El código nunca tiene D = 1.
- TLB: caché interna de poca capacidad con la traducción lineal → física de las últimas 32 páginas; reduce la sobrecarga de la paginación.

## 4 · CPU y assembler

### 4.1 Registros

| Grupo | Registros |
|---|---|
| cálculo | `EAX/AX/AH/AL` acumulador · `EBX/BX` base · `ECX/CX` **contador** · `EDX/DX` datos |
| punteros | `SP` cima de la pila · `BP` base de la pila · `SI`, `DI` índices · `IP` puntero de instrucción |
| segmento (16 bits) | `CS` código · `SS` pila · `DS` datos · `ES`, `FS`, `GS` datos extra |

Con `E` adelante son de 32 bits; `AH` y `AL` son las mitades alta y baja de `AX`.

### 4.2 Dirección física en modo real

$$
\text{física}=\text{segmento}\times 10\text{h}+\text{desplazamiento}
$$

1. Elegir el par de registros según lo que se busca.
2. Agregarle un 0 hexa a la derecha al segmento.
3. Sumar el desplazamiento en hexa. El resultado tiene 5 dígitos.

| Busco | Segmentada |
|---|---|
| la instrucción | `CS:IP` |
| un dato, `[xxxx]` o `[BX]` | `DS:xxxx` |
| la pila | `SS:SP` |

`CS` es solo para la instrucción; el operando en memoria va con `DS`.

### 4.3 Pila

| Instrucción | SP | Qué mueve |
|---|---|---|
| `PUSH` | − 2 (primero resta, después escribe en `SS:SP`) | un registro a la pila |
| `POP` | + 2 (primero lee, después suma) | de la pila a un registro |
| `PUSHA` / `POPA` | − 10h / + 10h | los 8 registros generales |
| `PUSHF` / `POPF` | − 2 / + 2 | el registro de flags |

- La cuenta va en hexa: `F000` − 2 = `EFFE`.
- Cima de la pila = `SS:SP` con el SP nuevo.

### 4.4 IP

- IP apunta siempre a la instrucción **siguiente**: IP + tamaño de la actual.
- Salto tomado: IP = destino. Salto no tomado: IP + tamaño.
- `INT n` + `IRET`: vuelve a IP del `INT` + 2, con el mismo CS.

### 4.5 Tamaño y código de máquina

$$
\text{tamaño}=\text{dirección siguiente}-\text{dirección actual}\qquad\text{COP}=\text{tamaño}-\text{DATA}
$$

- El dato va en little endian: `0310` se guarda `10 03`.
- No hay tamaños de memoria ("MOV ocupa 3"): siempre se resta.

### 4.6 Modos de direccionamiento

| El operando es… | Modo |
|---|---|
| un número suelto (`MOV AX,5`) | inmediato: el dato está en la instrucción |
| solo registros (`MOV AX,BX`) | de registro |
| `[número]` | directo |
| `[registro]` | indirecto por registro |
| `[base + índice × escala]` | indexado; escala 1, 2, 4 u 8 = tamaño del elemento |

### 4.7 CMP, banderas y saltos

`CMP a,b` calcula $a-b$ y no guarda nada: solo cambia las banderas.

| Bandera tras `CMP a,b` | Significa |
|---|---|
| Z = 1 | $a=b$ |
| C = 1 | $a<b$ sin signo |
| S | signo del resultado |

| Salto | Salta si |
|---|---|
| `JZ` / `JE` | Z = 1 |
| `JNZ` / `JNE` | Z = 0 |
| `JC` | C = 1 |
| `JS` | S = 1 |

Para decidir un salto, mirar la **última instrucción aritmética**: `MOV` y los saltos no tocan banderas.

### 4.8 Trazar un código

| Instrucción | AX | BX | CX | Z C S | IP |
|---|---|---|---|---|---|
| estado inicial | | | | | |
| una fila por instrucción ejecutada | | | | | |

- El destino es el **primer** operando. Todo en hexa. Baja a la fila siguiente lo que no cambió.
- `LOOP`: CX − 1 y salta si CX ≠ 0 (da tantas vueltas como vale CX al entrar).
- `XOR r,r` deja el registro en 0. `NEG` = complemento a 2. `ADC`/`SBB` suman o restan también el C.
- `MOV [dir],AX`: `[dir]` = AL y `[dir+1]` = AH (little endian).
- Mirar sobre qué mitad opera: `SAR DL,1` con DX = `AB00` trabaja sobre `00`.

### 4.9 Rotaciones y desplazamientos

El bit que sale va siempre a CF. Lo que cambia es **qué entra** por el otro lado.

| | Izquierda | Derecha | Entra |
|---|---|---|---|
| desplazamiento lógico | `SHL` (× 2) | `SHR` (÷ 2 sin signo) | 0 |
| desplazamiento aritmético | `SAL` = `SHL` | `SAR` (÷ 2 con signo) | 0 / copia del bit de signo |
| rotación | `ROL` | `ROR` | el bit que salió |
| rotación con acarreo | `RCL` | `RCR` | el CF viejo |

1. Escribir el operando en binario con todos sus bits.
2. Mover un lugar por vez, tantas veces como diga el contador.
3. Volver a hexa.

- `SHR AX,2` divide por 4. Un ROR y dos ROL equivalen a un ROL del original.

## 5 · Interrupciones y excepciones

### 5.1 Definiciones

| Pregunta | Respuesta |
|---|---|
| cantidad de interrupciones | 256 (vectores 0 a 255) |
| bandera que habilita las interrupciones, y con qué valor | IF = 1 (solo las externas enmascarables, las de INTR) |
| bandera que habilita las interrupciones **internas** | ninguna: son excepciones y se atienden siempre |
| valor de IF mientras se atiende una | 0 |
| ¿la NMI consulta IF? | no: es externa y no enmascarable; vector 2 |
| señal con la que pide un dispositivo | INTR (solicita, no habilita) |
| señal con la que responde la CPU | INTA |
| quién recibe los IRQ y los gestiona | PIC (APIC) |
| por dónde llega el número de interrupción | bus de datos, D0 a D7, en el ciclo INTA |
| programa que atiende | rutina de atención de interrupción, residente en memoria, termina con `IRET` |
| qué apunta a la rutina, modo real | tabla de vectores: CS e IP, 4 bytes, en la dirección $4\cdot n$ |
| qué apunta a la rutina, modo protegido | IDT: descriptor de 8 bytes, ubicada con IDTR |

### 5.2 Qué se apila y qué hace IRET

- Al atender se apilan **flags, CS e IP** de retorno.
- `INT n` ocupa 2 bytes (`CD nn`): tras `IRET`, IP = IP del `INT` + 2 y CS queda igual. Sumar en hexa.
- El `n` está en hexa: `INT 0A` es el vector 10.

### 5.3 Excepciones

| Tipo | Qué pasa | Retorna a |
|---|---|---|
| falta | se detecta antes y se puede corregir | la **misma** instrucción (se reintenta) |
| trampa | se genera después de ejecutar la instrucción | la **siguiente** |
| aborto | error muy grave; no se localiza la instrucción | no retorna |

| Vector | Qué es |
|---|---|
| 0 | división por cero (`XOR BX,BX` + `DIV BX`) |
| 2 | NMI |
| 3 | punto de ruptura |
| 4 | `INTO` (si hay overflow) |
| 11 | segmento no presente |
| 13 | protección general |
| 14 | fallo de página |
| 32 a 255 | de usuario |

Si piden "2 excepciones de memoria virtual" van los **nombres** (fallo de página y segmento no presente), no los tipos.

## 6 · Lógica, reloj y sueltos

### 6.1 Reloj

$$
T=\frac{1}{f}\qquad T\,[\text{ns}]=\frac{1}{f\,[\text{GHz}]}\qquad T_{\text{máquina}}=8\cdot T\qquad T_{\text{instrucción}}=k\cdot 8\cdot T
$$

- Ciclo de reloj = ciclo menor. Ciclo de máquina = ciclo mayor = 8 ciclos de reloj. Ciclo de instrucción = fetch + execute.
- Multiplicar antes de redondear. Mirar si piden ns o segundos ($1\ \text{ns}=10^{-9}\ \text{s}$).

### 6.2 Circuitos

Con $n$ líneas de selección:

| Circuito | Entradas de datos | Selección | Salidas |
|---|---|---|---|
| MUX (muchos → uno) | $2^{n}$ | $n$ | 1 |
| DEMUX (uno → muchos) | 1 | $n$ | $2^{n}$ |
| decodificador $n\times 2^{n}$ | $n$ | | $2^{n}$, una sola en 1 |
| decodificador BCD a 7 segmentos | 4 | | 7 |
| codificador (teclado a BCD) | 10 | | 4 |

- En un bus de $b$ bits va un MUX o DEMUX por cada línea.
- Biestables: R-S (11 inválida) · J-K (11 complementa) · T = J-K con J = K (0 mantiene, 1 complementa) · D = copia la entrada.
- Contador: $n$ biestables T cuentan de 0 a $2^{n}-1$ y vuelven a 0.
- Half adder: suma 2 bits. Full adder: 2 bits y el acarreo anterior (3 entradas, 2 salidas).
- Minitérmino: producto de todas las variables (vale 1). Maxitérmino: suma de todas (vale 0).
- XOR: 1 si son distintas. XNOR: 1 si son iguales.

### 6.3 Una línea cada uno

| Pregunta | Respuesta |
|---|---|
| pipeline | la ejecución se divide en etapas que se superponen entre instrucciones |
| obstáculos del pipeline | dependencia de datos y saltos (no "interrupciones") |
| superescalar | varias unidades funcionales del mismo tipo: más de una instrucción por ciclo de reloj |
| predicción estática / dinámica | en compilación, reglas fijas / en ejecución, según la historia de los saltos (BTB) |
| ejecución especulativa / predicación | ejecuta todas las trayectorias / todas se ejecutan aunque dependan del predicado |
| taxonomía de Flynn | flujo de instrucciones × flujo de datos, simple o múltiple: SISD (von Neumann), SIMD (vectorial), MISD, MIMD (multinúcleo) |
| ¿un hilo en varios procesos? | no: un hilo pertenece a un proceso; un proceso puede tener varios hilos |
| DMA | transfiere entre E/S y memoria sin la CPU, que solo cede el bus; avisa con una interrupción |
| bus contra punto a punto | el bus es compartido: transmite uno por vez, hace falta arbitraje y los demás esperan |
| unidad de control | trata las instrucciones (la ALU opera los datos) |
| driver | programa que conoce el periférico, residente en memoria |

---
*Generado el 2026-12-21 desde los resúmenes de las guías 01 a 07 (`apuntes/md/`), `estrategia.md` y `examenes/INDICE.md` (24 finales). Sin fuente de cátedra, marcados así en la guía 07: el protocolo MESI y la expresión "punto a punto". Iterar sobre este .md; el HTML está en `exports/machete.html`.*
