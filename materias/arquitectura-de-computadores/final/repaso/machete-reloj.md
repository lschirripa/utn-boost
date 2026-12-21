Versión del machete para el reloj: cada `##` es una pantalla (una imagen). Texto plano, sin LaTeX. Se exporta con `tools/md_to_reloj.py`.

## Hexa ↔ binario
0 `0000` · 8 `1000`
1 `0001` · 9 `1001`
2 `0010` · A `1010`
3 `0011` · B `1011`
4 `0100` · C `1100`
5 `0101` · D `1101`
6 `0110` · E `1110`
7 `0111` · F `1111`

## Potencias y tipos
K 2¹⁰ · M 2²⁰ · G 2³⁰ · T 2⁴⁰
2⁴ = 16 · 2⁷ = 128 · 2⁸ = 256
2¹⁰ = 1024 · 2¹² = 4096
2¹⁵ = 32 768 · 2¹⁶ = 65 536
byte 8 · word 16
dword 32 · qword 64
1 hexa = 4 bits
máx. con k dígitos: Bᵏ − 1

## Enteros de n bits
sin signo: 0 a 2ⁿ − 1
**C2**: −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1
**C1**: ±(2ⁿ⁻¹ − 1), dos ceros
C2 = invertir y sumar 1
`7F` = +127 · `80` = −128
`7FFF` = +32 767 · `8000` = −32 768
no entra: 2ⁿ⁻¹
escribir TODOS los bits

## Flags
**S** = bit más alto del resultado
**Z** = resultado todo ceros
**C** = acarreo que sale
→ overflow SIN signo
**V** = último acarreo ≠ penúltimo
→ overflow CON signo
V = 1 solo si los operandos tienen igual signo

## Flags: lecturas
V1 S1 C0 → dos positivos
V1 S0 C1 → dos negativos
A − B = A + C2(B)
CMP = resta sin guardar
Z = 1 → iguales
resta: V1 S0 → A > B
resta: V1 S1 → A < B
sumador: C = 1 → A ≥ B
ADC / SBB usan el C

## IEEE 754
simple: 1 · 8 · 23, exceso 127
doble: 1 · 11 · 52, exceso 1023
1. signo (1 = negativo)
2. a binario
3. normalizar 1,M × 2ᴾ
4. característica = P + 127
5. mantisa sin el `1,`
6. 32 bits de corrido, cortar de a 4

## IEEE: valores
cero: `00000000` y `80000000`
+∞: `7F800000`
+1: `3F800000`
exponente: −126 a +127
doble: −1022 a +1023
underflow: |x| < 2⁻¹²⁶ (sin el 0)
overflow: |x| ≥ 2¹²⁸
doble: 2⁻¹⁰²² y 2¹⁰²⁴

## Endian y códigos
**little** (Intel): byte menos significativo en la dirección más baja
se invierten BYTES, no dígitos
`0310` → `10 03`
no aplica a 1 solo byte
ASCII 7 bits, dígitos `30`–`39`
BCD: 4 bits por dígito

## Memoria m × n
m = 2ᵏ posiciones, n bits
bits de dirección / bus / **MAR** = k
datos / **MDR** = n
capacidad = m · n bits (÷ 8 bytes)
potencial con k bits = 2ᵏ
pastillas = total / pastilla, todo en BITS

## Rango en hexa
k bits → k/4 letras `F`
resto 1 → `1` adelante
resto 2 → `3` adelante
resto 3 → `7` adelante
desde `00…0`, igual cantidad de dígitos
al revés: contar bits del tope → m = 2ᵏ → × n

## Caché: partir la dirección
**etiqueta | línea | byte**
total = log₂ (MP)
byte = log₂ (bloque)
línea = log₂ (caché / bloque)
etiqueta = el resto
n vías: líneas con UNA vía
tot. asociativa: sin línea
capacidad = líneas × bytes × vías

## Caché dibujada
1. leer etiqueta, línea, posición
2. cada uno a binario con TODOS sus bits (línea 5 de 32 = `00101`)
3. pegar etiqueta + línea + posición
4. cortar de a 4 desde la DERECHA
MP = 2^(etiq + línea + pos)

## Caché: definiciones
1 vía = correspondencia directa
sustitución en directa: **ninguna**
n vías / tot. asoc.: LRU, FIFO, Random
acierta por vecindad espacial y temporal
componentes: memoria de etiquetas, de datos, controlador
coherencia: MESI

## Escritura, tiempo, RAM
inmediata (write through): caché y MP a la vez
obligada (write back): solo caché, MP después
T = h·Tc + (1 − h)·(Tc + Tm)
DRAM: condensador, refresco, lenta, MP
SRAM: biestable, rápida, caché

## MMU: el camino
virtual `selector:desplaz.` (46)
→ **segmentación** (siempre)
→ lineal (32)
→ **paginación** (optativa, PG de CR0)
→ física (32)
MMU = las dos unidades, dentro de la CPU
CR0 PE, PG · CR2 dir. del fallo · CR3 directorio

## Real vs protegido
reg. de segmento: 16 bits en los dos
real: guarda la **base**
protegido: guarda el **selector**
real: desplaz. 16 → 64 KB, 1 MB, sin paginar
protegido: desplaz. 32, hasta 4 GB
paginar: primero PE, después PG

## Selector (16 bits)
**índice 13 | TI 1 | RPL 2**
TI 0 → GDT · TI 1 → LDT
RPL 0 = máximo privilegio
índice = selector / 8
último hexa:
0–3 GDT · 4–7 LDT
8–B GDT · C–F LDT
GDTR → GDT · LDTR → LDT

## Descriptor (64 bits)
base 32 + límite 20 + atributos 12
**lineal = base + desplaz.**
base = lineal − desplaz.
P = 1 presente
G = 0 bytes (máx. 1 MB)
G = 1 páginas de 4 KB (máx. 4 GB)
desplaz. > límite → vector 13

## Segmento / lineal = física
4096 bytes = `1000h`:
P = 1 · G = 0 · límite `01000`
último byte = base + `FFF`
lineal = física ⇔ sin paginación (segmentación pura)
con paginación: NO
la segmentación nunca se apaga
solo paginar = modelo plano

## Paginación
4 KB: **10 | 10 | 12**
4 MB: 10 | 22
pasar la lineal a BINARIO
CR3 → directorio (1024) → tabla (1024) → frame
física = frame (5 hexa) + 3 hexa bajos de la lineal
entrada: 32 bits = 20 + 12

## Frames y páginas
frames = memoria / página
4 KB = 2¹²
1 GB → 256 K
4 GB → 1 M
8 GB → 2 M
imagen virtual: redondear hacia arriba CADA segmento y después sumar

## Bit P y TLB
P = 0 → fallo de página, **vector 14**
detecta: unidad de paginación
resuelve: sistema operativo
dirección en CR2
mem. virtual: segmento no presente (11) y fallo de página (14)
D = 1 → guardar antes de sacar
TLB: caché de las últimas 32 traducciones

## Registros
AX acumulador · BX base
**CX contador** · DX datos
SP cima de pila · BP base de pila
SI, DI índices · IP instrucción
CS código · SS pila · DS datos
ES FS GS datos extra
E… = 32 bits · AH/AL mitades

## Dirección física (real)
**segmento × 10h + desplaz.**
= agregar un 0 y sumar en hexa
resultado: 5 dígitos
instrucción → `CS:IP`
dato `[xxxx]` `[BX]` → `DS`
pila → `SS:SP`
CS nunca para un dato

## Pila
PUSH: SP − 2 (resta ANTES, después escribe)
POP: SP + 2 (lee, después suma)
PUSHA / POPA: ∓ `10h` (8 registros generales)
PUSHF / POPF: ∓ 2 (flags)
`F000` − 2 = `EFFE`
cima = `SS:SP` nuevo

## IP y tamaño
IP apunta a la SIGUIENTE
salto tomado: IP = destino
no tomado: IP + tamaño
INT n + IRET: IP + 2, CS igual
tamaño = dir. siguiente − actual
COP = tamaño − DATA
DATA en little endian

## Modos
número suelto → inmediato
solo registros → de registro
`[número]` → directo
`[registro]` → indirecto
`[base + índice × escala]` → indexado
escala 1, 2, 4, 8 = tamaño del elemento

## CMP y saltos
CMP a,b = a − b sin guardar
Z = 1 → a = b
C = 1 → a < b (sin signo)
JZ / JE: Z = 1
JNZ / JNE: Z = 0
JC: C = 1 · JS: S = 1
MOV y saltos no tocan flags
mirar la ÚLTIMA aritmética

## Traza
una fila por instrucción
destino = PRIMER operando
todo en hexa
LOOP: CX − 1, salta si CX ≠ 0
XOR r,r → 0
NEG = complemento a 2
`MOV [d],AX` → [d] = AL, [d+1] = AH
¿opera sobre DL o DH?

## Rotaciones
sale → siempre a CF. Entra:
SHL / SHR → 0
SAR → copia del signo
ROL / ROR → el bit que salió
RCL / RCR → el CF viejo
SHL = ×2 · SHR = ÷2
SAL = SHL
1 ROR + 2 ROL = 1 ROL

## Interrupciones
256 vectores (0 a 255)
habilita: **IF = 1** (solo INTR)
internas: ninguna bandera
IF mientras atiende: 0
NMI: externa, no mira IF, vector 2
INTR solicita · INTA responde
PIC / APIC recibe los IRQ
número: bus de datos D0–D7

## Rutina e IRET
rutina de atención, residente, termina en IRET
real: tabla de vectores, CS:IP, 4 bytes, dirección 4·n
protegido: IDT, 8 bytes, IDTR
se apilan flags, CS, IP
INT n = 2 bytes → IP + 2
`INT 0A` = vector 10

## Excepciones
**falta**: se corrige, vuelve a la MISMA instrucción
**trampa**: después de ejecutar, vuelve a la SIGUIENTE
**aborto**: muy grave, no se localiza la instrucción
"2 de memoria virtual" = nombres, no tipos

## Vectores
0 división por cero
2 NMI
3 punto de ruptura
4 INTO
11 segmento no presente
13 protección general
14 fallo de página
32–255 usuario

## Reloj
T = 1 / f
T [ns] = 1 / f [GHz]
ciclo de máquina = 8 · T
instrucción = k · 8 · T
reloj = ciclo menor
máquina = ciclo mayor
multiplicar antes de redondear
1 ns = 10⁻⁹ s

## MUX y compañía
n = líneas de selección
MUX: 2ⁿ entradas → 1 salida
DEMUX: 1 entrada → 2ⁿ salidas
decodificador n × 2ⁿ
BCD a 7 segmentos: 4 → 7
codificador teclado: 10 → 4
bus de b bits: uno por línea

## Biestables y sueltos
R-S: 11 inválida · J-K: 11 complementa
T: 0 mantiene, 1 complementa
D: copia la entrada
n biestables T: cuenta 0 a 2ⁿ − 1
half adder: 2 bits
full adder: 3 entradas, 2 salidas
minitérmino = producto (1)
maxitérmino = suma (0)
XOR distintas · XNOR iguales

## Pipeline
etapas que se superponen
obstáculos: dependencia de datos y saltos
superescalar: varias unidades iguales → más de 1 instrucción por ciclo
predicción estática: compilación, reglas fijas
dinámica: ejecución, historia (BTB)

## Flynn y sueltos
SISD von Neumann · SIMD vectorial
MISD · MIMD multinúcleo
hilo: pertenece a UN proceso
DMA: E/S ↔ memoria sin la CPU, avisa por interrupción
bus: compartido, uno por vez, arbitraje
UC trata instrucciones; ALU, datos
