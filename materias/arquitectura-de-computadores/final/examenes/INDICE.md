# Índice de finales — Arquitectura de Computadores

> **Para qué sirve:** los finales son fotos del examen, capturas de foros/chats donde alguien los reconstruyó de memoria y un PDF de un cuestionario del aula. Ninguno tiene capa de texto útil. Este archivo es la transcripción curada de cada final, con **tags por tema**, para buscar sin re-leer las imágenes.
>
> **Cómo buscar** (desde esta carpeta, `examenes/`):
> ```bash
> grep -n "#Cache" INDICE.md              # todos los ítems de caché
> grep -n "#Assembler" INDICE.md          # trazas de código
> grep -B1 "#IEEE754" INDICE.md           # punto flotante
> grep -n "^## " INDICE.md                # listar todos los finales por fecha
> grep -c "RECICLADO" INDICE.md           # cuántos ítems se repiten
> ```
> **Mantenimiento:** un final nuevo se suma con `/indexar-examenes` (mismos tags, tabla tag→fechas y reciclados actualizados).

## Leyenda de tags

`#Conversiones` `#ComplementoA2` `#SumaFlags` `#IEEE754` `#Endian` `#Codigos` `#TiposDeDato` `#Unidades` `#Reloj` `#LogicaDigital` `#Registros` `#Assembler` `#Rotaciones` `#SaltosIP` `#Pila` `#ModoDireccionamiento` `#DirFisicaModoReal` `#CodigoMaquina` `#Interrupciones` `#Excepciones` `#DimMemoria` `#Cache` `#Segmentacion` `#Paginacion` `#ModosProcesador` `#Pipeline` `#Paralelismo` `#UC` `#ES`

> Convención: cada pregunta es una línea `- **Pn)** enunciado … → #Tag #Tag`. `(R: …)` es la respuesta **oficial** (cuestionario del aula o corrección del docente); `(r. alumno: …)` es lo que contestó quien lo rindió, sin garantía. «≈» marca un detalle dudoso de la foto. **(memoria)** en el encabezado = el final está reconstruido de memoria por quien lo rindió: el enunciado es aproximado y pueden faltar preguntas.

---

## 2021-12-09  ·  `2021-12-09_Final.pdf`  ·  virtual, opción múltiple (20 preguntas, 40 min)

- **P1)** Una instrucción de salto condicionado… (R: requiere de una consulta al registro de estado o registro de banderas). → #SaltosIP #Registros
- **P2)** Un aborto es un tipo de excepción… (R: que se detecta sin localizar la instrucción que lo provoca). → #Excepciones
- **P3)** Seleccionar la afirmación correcta para la arquitectura IA-32 (R: en modo protegido el procesador puede trabajar en multitarea; distractores: modo real con memoria virtual, modo real multitarea, páginas de 4 KB en modo real, desplazamiento de 16 bits en modo protegido). → #ModosProcesador
- **P4)** La tabla directorio de páginas… (R: tiene entradas para referenciar a tablas de página; distractores: 4096 entradas, apuntada por LDTR). → #Paginacion
- **P5)** En las posiciones `00000h`–`00003h` hay `4Ah 65h 78h FBh`. ¿Qué cantidad es (en hexa) si está en little endian? (R: `FB78654Ah`). → #Endian
- **P6)** HLT (halt) indica a la CPU que debe… (R: detener la ejecución de las instrucciones del programa en curso). → #Assembler
- **P7)** Se codificó `+246` en BCD packed en 4 nibbles, con signo según tabla ASCII; se mandan por puerto serie y el receptor muestra dos caracteres ASCII de 8 bits. ¿Qué muestra? (R: `"$"` y `"k"`). → #Codigos
- **P8)** En la tabla de páginas, si el bit P es 1 indica que… (R: la página está cargada en la memoria física). → #Paginacion **[RECICLADO]**
- **P9)** ¿Qué cadenas hexa pueden representar el CERO en IEEE 754 simple precisión? (R: `0x00000000` y `0x80000000`). → #IEEE754 **[RECICLADO]**
- **P10)** Seleccionar el esquema que se aplica para traducir la dirección lineal con páginas de 4 KB: tres campos (directorio 10 / tabla 10 / desplazamiento 12) o dos campos (directorio 10 / desplazamiento 22) (R: tres campos). → #Paginacion
- **P11)** El tratamiento de las instrucciones de un computador es llevado a cabo de forma concreta por… (R: UC). → #UC
- **P12)** En una "dirección virtual", el desplazamiento para acceder a un dato de la pila (acceso LIFO) es… (R: ESP). → #Pila #Registros
- **P13)** La atención de un dispositivo es posible cuando se ejecuta su driver o controlador… (R: y ese programa es residente en memoria). → #Interrupciones #ES
- **P14)** Un registro EIP… (R: aloja el valor del campo desplazamiento de algunas direcciones virtuales). → #Registros
- **P15)** Número decimal 8 almacenado en 1 byte: ¿cuál es su C2 o complemento auténtico? (R: `11111000`). → #ComplementoA2
- **P16)** Se ejecuta `mov ax,0110h` y luego la instrucción de código `050110H` (en el IR), que deja en `ax` el word `1111H`. ¿Qué afirmaciones son verdaderas? (R: la instrucción es `add ax,1001H`; el campo DATA del IR es `1001H`; el código de operación es `05H`; el carry queda en 0). → #CodigoMaquina #Endian #Assembler
- **P17)** Se quiere saber el signo de `ax` (16 bits) con una instrucción que coloque el signo en el carry. ¿Cuáles sirven? (R: `SHL ax,1`, `SHR ax,16`, `RCL ax,1`). → #Rotaciones
- **P18)** Reloj de 21 GHz, ciclo de máquina de 8 ciclos de clock: período de un ciclo de máquina (R: `0,3810 ns`). → #Reloj **[RECICLADO]**
- **P19)** Código en modo real: `0600:0100 MOV BX,3h` / `0103 MOV AX,Dh` / `0106 INC AX` / `0107 DEC BX` / `0108 JZ 010C` / `010A JMP 0106h` / `010C ADD AX,BX` / `010E RET`. Valor de AX y BX al finalizar (R: `AX=0010`, `BX=0000`). → #Assembler #SaltosIP **[RECICLADO]**
- **P20)** La instrucción `ROL AX`… (R: ninguna es correcta; distractores: rotación a derecha, desplaza a derecha incluyendo CF, no puede asociarse al acumulador). → #Rotaciones

## 2022-05  ·  `2022-05_Final.jpg` (foto) + `2022-05_Final-resuelto.jpg` + `2022-05_Final-parte2.jpg`  ·  día sin dato

> La foto muestra una carilla (17 ítems visibles; se aprueba con 10 puntos: 17→10, 16→9, 15→8, 13 y 14→7, 11 y 12→6, 10→6). La "parte 2" es el relato de otro alumno con 3 preguntas de la otra carilla o de otro tema.

- **A1)** Indique la organización de memoria que divide el espacio de memoria en bloques de longitud variable (r. alumno, bien: segmentación). → #Segmentacion
- **A2)** ¿Cuántos bits son significativos para direccionar una memoria de 8 Gigabytes? (r. alumno, bien: `2³·2³⁰ = 2³³` → 33 bits). → #DimMemoria
- **A3)** ¿Cómo se denomina el registro identificado como "contador" del conjunto de los registros de cálculo? (r. alumno, bien: CX). → #Registros **[RECICLADO]**
- **A4)** ¿Cuál es el equivalente decimal del máximo número representable con 3 símbolos hexadecimales? (r. alumno, bien: `FFF = 4095`). → #Conversiones
- **A5)** Técnica empleada en el diseño de procesadores, basada en la división de la ejecución de las instrucciones en etapas (r. alumno, bien: pipeline). → #Pipeline
- **A6)** En la clasificación de arquitecturas paralelas, ¿qué quiere decir SIMD? (el alumno la dejó en blanco: mal). → #Paralelismo
- **A7)** Indique el nombre de 2 excepciones que se relacionan con la gestión de memoria virtual (r. alumno, mal: "≈ falta, aborto"). → #Excepciones #Paginacion **[RECICLADO]**
- **A8)** Denominación genérica dada a cualquier técnica que permite mantener la memoria caché actualizada para las necesidades de información del procesador (en blanco: mal). → #Cache
- **B)** Registros: `AX=000A BX=000B CX=001D DX=0000 SP=003C BP=0300 SI=0002 DI=0000 DS=0050 ES=0C98 SS=0060 CS=0400 IP=0103`, banderas `NV UP EI PL NZ NA PO NC`. Se ejecuta `CMP AX,BX` (AX y BX signados):
  - **B1)** Valor de AX luego de la ejecución, en binario, decimal y hexadecimal (r. alumno, bien a medias: `000A`, 10, `1010`). → #Assembler #Conversiones
  - **B2)** Valor de las banderas Zero y Signo (r. alumno: `Z=0`, `S=1`). → #SumaFlags #Assembler
  - **B3)** Valor de IP si la próxima instrucción a ejecutar es `JS 010A` (jump on sign) (r. alumno: `IP=010A` porque `S=1`). → #SaltosIP
  - **B4)** Si un operando está definido como palabra: cantidad de bits del formato palabra o WORD y expresar en octal el primer y último valor del rango (r. alumno: 16 bits, `[0; ≈177777]`). → #TiposDeDato #Conversiones
  - **B5)** ¿Cuál es el primer número POSITIVO que no se puede representar en el formato de binario signado? Indíquelo en decimal (r. alumno, mal: 65536). → #ComplementoA2
  - **B6)** ¿Cuántas posiciones de memoria ocupa una organización de memoria de `1024 × 8`? (r. alumno: 1 KB). → #DimMemoria
  - **B7–B9)** MP de 32 Megabytes asociada a una caché de 128 Kilobytes dividida en bloques de 16 bytes, mapeo de una vía: bits de Etiqueta, Línea y Palabra o Byte (r. alumno: 8 / 13 / 4 ≈). → #Cache **[RECICLADO]**
- **Parte 2 (otro alumno, memoria):**
  - **C3)** Te daban `57h`: hacer una rotación ROR y 2 ROL, y poner el resultado de cada una en hexadecimal. → #Rotaciones **[RECICLADO]**
  - **C5)** MP de `64T × 16`: capacidad de la MP expresada en TB y rango de direcciones en hexadecimal. → #DimMemoria **[RECICLADO]**
  - **C6)** Nombre de 2 excepciones que se relacionen con la gestión de memoria virtual. → #Excepciones #Paginacion **[RECICLADO]**

## 2022-09  ·  `2022-09_Final.jpg` (foto) + `2022-09_Final-resuelto.jpg`  ·  día sin dato

> 16 preguntas, "para aprobar se deben sumar 10 puntos de un total de 16" (16→10, 15→9, 14→8, 13 y 12→7, 11 y 10→6). El resuelto está corregido por el docente (B = bien, R = regular, NO = mal); nota 7.

- **P1)** Realice la operación `109 + (−7)` en binario de 8 bits (complemento a la base para los negativos) e indique el valor de los flags S V Z C (r. alumno, B–: `01100110`, `C=1 S=0 Z=0 V=0`). → #SumaFlags #ComplementoA2
- **P2)** Dado el hexadecimal `C0C00000` en IEEE 754 simple precisión, indicar a qué número decimal corresponde (r. alumno, B: −6). → #IEEE754
- **P3)** En operaciones aritméticas con números binarios **sin signo**, ¿cuál flag se debe verificar para saber si hubo o no overflow? (r. alumno, NO: "V u OF"; la correcta es el carry). → #SumaFlags
- **P4)** Rango de valores en decimal de números binarios de 10 bits en complemento restringido o a la base −1 (r. alumno, B ≈: `[−1023; 1023]`; con 10 bits la fórmula de la cátedra da `[−511; 511]`, ver guía 01). → #ComplementoA2
- **P5)** ¿Cuál es el tamaño máximo de un segmento de código en un procesador trabajando en modo real? Justifíquelo (r. alumno, B: 64 KiB, el desplazamiento viene dado por IP de 16 bits). → #ModosProcesador #Segmentacion **[RECICLADO]**
- **P6)** En la técnica de pipeline mencione por lo menos 2 obstáculos que producen demoras en la secuencia (r. alumno, NO: "interrupciones, excepciones"). → #Pipeline
- **P7)** ¿Qué cantidad de interrupciones hay disponibles en el procesador? (r. alumno, B: 256). → #Interrupciones **[RECICLADO]**
- **P8)** ¿Qué información se guarda por cada segmento en la LDT cuando el procesador trabaja en modo protegido? (r. alumno, B: su descriptor de segmento de 64 bits: 32 de base, 20 de límite, 12 de atributos). → #Segmentacion
- **P9)** Dada `MOV AX,[2000]` y los registros `AX=0110 BX=3000 CX=00AA IP=0500 SP=F000 CS=B050 DS=C200 SS=FF00`: ¿cuál es la dirección segmentada y la dirección física donde se encuentra el operando? (r. alumno, B–: `B050:2000` y `B2500`; ojo, el operando está en DS). → #DirFisicaModoReal #ModoDireccionamiento
- **P10)** Con los mismos datos, valor que queda en SP luego de `PUSH AX` (r. alumno, R: `F002`; lo correcto es restar 2). → #Pila
- **P11)** ¿Qué unidades componen la MMU? (r. alumno, B: unidad de segmentación y unidad de paginación). → #Segmentacion #Paginacion
- **P12)** MP de 1 GB asociada a una caché de 256 KB dividida en bloques de 8 bytes, mapeo de una vía o correspondencia directa: bits de Etiqueta / Línea / Palabra o Byte (r. alumno, B: 12 / 15 / 3). → #Cache **[RECICLADO]**
- **P13)** ¿Cómo está gestionada la memoria si la dirección lineal es igual a la dirección física? (r. alumno, B: segmentada pura). → #Segmentacion #Paginacion **[RECICLADO]**
- **P14)** ¿En cuántos frames de página se puede dividir una memoria de 8G si la página es de 4K? (r. alumno, B: 2M). → #Paginacion #DimMemoria **[RECICLADO]**
- **P15)** El flip flop de tipo D, ¿en qué valor queda la salida si la entrada se coloca en "0"? (r. alumno, B: 0). → #LogicaDigital
- **P16)** Indique el rango de direcciones (en hexadecimal) para acceder a una memoria de `1M × 8` (r. alumno, B: `[00000, FFFFF]`). → #DimMemoria **[RECICLADO]**

## 2023-03-07  ·  `2023-03-07_Final.jpg` (foto)

> 16 preguntas. Puntaje: 16→10, 15→9, 14→8, 13→8, 12→7, 11→7, 10→6, 9→6, 8→5, 7 y 6→4, resto→2.

- **P1)** ¿Cómo se detecta un desbordamiento en complemento a 2 cuando se hace una operación de suma? → #SumaFlags #ComplementoA2
- **P2)** El registro de segmento de un acceso a una instrucción vale `CBF2`, la dirección lineal es `AFA0566D` y el desplazamiento `0000466D`. Indicar a qué tabla accede, con qué valor binario del índice y cuál es la dirección de comienzo (BASE) del segmento. → #Segmentacion **[RECICLADO]**
- **P3)** Un CPU envía la dirección de memoria por 24 líneas del bus de direcciones. ¿Cuál es el valor en hexadecimal de la dirección física de la última palabra que se puede acceder? → #DimMemoria
- **P4)** ¿Cómo se denomina el procedimiento cuando solo se precisa trabajar con paginación: al estar siempre activa la segmentación, toda la memoria física se considera como un único segmento que ocupa un espacio continuo o lineal? → #Segmentacion #Paginacion
- **P5)** Si la unidad de segmentación está encendida y la de paginación no, la dirección lineal coincide con la física. ¿V o F? Justifique en 2 renglones (sin justificar se considera mal). → #Segmentacion #Paginacion **[RECICLADO]**
- **P6)** Doubleword almacenado en little endian: `N: 00h`, `N+1: 01h`, `N+2: 40h`, `N+3: FFh`. Exprese en hexa el valor e indique si, tomado como real IEEE 754, corresponde a un número positivo (justificar). → #Endian #IEEE754
- **P7)** Efectuar `127 − 66` con registros de 8 bits. Indique en binario el resultado y los flags S, V, C y Z. → #SumaFlags
- **P8)** ¿Cómo se denomina la estructura de datos que se usa para resguardar la dirección de retorno cuando se ejecuta RET o IRET? → #Pila
- **P9)** Dada la dirección lineal `A1289CFE` que entra a la unidad de paginación (activa): a) a qué tablas accede suponiendo 2 niveles de acceso, b) cuántos bits tiene el descriptor de página, c) qué parte de la dirección lineal coincide con la física con páginas de 4 KB. → #Paginacion **[RECICLADO]**
- **P10)** Caché de 256 KB asociativa de n vías con 32 bytes por línea; cada vía almacena 32 KB y la MP es de 4 GB. ¿Cuántos bits tendrá la etiqueta? → #Cache
- **P11)** Indique a qué instrucción retorna una excepción de tipo Falta. → #Excepciones
- **P12)** Indique el modo de direccionamiento de la instrucción `INC AX`. → #ModoDireccionamiento **[RECICLADO]**
- **P13)** Para una caché asociativa de una vía complete: a) también es denominada …; b) cada bloque de memoria principal se corresponde …; c) a bloques consecutivos de la memoria principal les corresponde … → #Cache **[RECICLADO]**
- **P14)** Los registros de pila son `SS=073F` y `SP=FAF0`: dirección segmentada y física de la cima de la pila luego de una instrucción POP. → #Pila #DirFisicaModoReal
- **P15)** Si decimos que una interrupción puede detectarse y corregirse, ¿a cuál interrupción nos referimos? → #Excepciones
- **P16)** Código: `0FA7:0100 MOV AX,4` / `0FA7:0103 MOV CX,−1` / `0FA7:0106 SUB AX,CX`. a) Valor hexadecimal de AX luego de las tres instrucciones. b) ¿Cuántos bytes ocupa el código de máquina de la segunda instrucción? → #Assembler #CodigoMaquina

## 2023-07  ·  `2023-07_Final.png` (memoria) + `2023-07_Final-resolucion.png`  ·  día sin dato

- **P1)** `AH=38`, `BH=43`, se ejecuta `SUB AH,BH`: ¿qué valor tiene BH luego? (r. alumno: 43, no cambia). → #Assembler
- **P2)** Programa en C++ con precios de millones de pesos y la variable declarada `short`: ¿hay algún problema? ¿Cómo lo solucionaría? (r. alumno: no alcanzan los bits; usar `long`). → #TiposDeDato
- **P3)** `CL=AF` (hexa), se ejecuta `ROR CL,1`: valor de CL. → #Rotaciones **[RECICLADO]**
- **P4)** Sistema pensado para usarse desde Argentina hasta China: ¿qué codificación utilizaría? (r. alumno: Unicode / UTF-8). → #Codigos **[RECICLADO]**
- **P5)** `0,125₁₀` en punto flotante simple, luego en hexadecimal y luego en little endian. → #IEEE754 #Endian
- **P6)** La siguiente instrucción es `JZ 0100`, el IP apunta a `0500` y la instrucción pesa 3 bytes: si el salto no se ejecuta, valor de IP (r. alumno: `0503`). → #SaltosIP **[RECICLADO]**
- **P7)** `CMP AH,30` y al ejecutarse `Z=1`: ¿qué valor tiene AH? (r. alumno: 30). → #Assembler #SumaFlags **[RECICLADO]**
- **P8)** Se ejecuta `INT 32`, el IP apunta a `0500` y la instrucción pesa 2 bytes: a dónde apunta IP al ejecutarse IRET (r. alumno: `0502`). → #Interrupciones #SaltosIP **[RECICLADO]**
- **P9)** `MOV AX,DE` / `MOV BX,DE` / `XOR AX,BX` / `MOV [0200],AX`: valor de la dirección `0200` (la correcta es 0). → #Assembler
- **P10)** [no la recuerda].
- **P11)** Formato de 4 bits en complemento auténtico: rango en decimal (r. alumno: `[−8; 7]`). → #ComplementoA2
- **P12)** Dirección segmentada `1530:0200`, instrucción `MOV [BX + SI*4], AX`: indique la dirección física (r. alumno: `15500`). → #DirFisicaModoReal
- **P13)** Explique el formato de la norma IEEE-754. → #IEEE754
- **P14)** Memoria de `1024K × 8`: mayor representación y rango en hexadecimal. → #DimMemoria **[RECICLADO]**
- **P15)** Después de una suma en binario con signo el resultado da overflow y los flags `S=1`, `C=0`; represente el número límite en decimal para formato de 8 bits (r. alumno: 127). → #SumaFlags #ComplementoA2
- **P16)** Represente con una letra `2^30` (r. alumno: G). → #Unidades

## 2023-12 (1er llamado)  ·  `2023_Final.jpg` (memoria, solo temas)  ·  día sin dato

- **P1)** Una suma sencilla en hexadecimal. → #Conversiones #SumaFlags
- **P2)** ¿Cuántos bits tienen los registros FS y GS y para qué sirven? → #Registros
- **P3)** ¿Cuántas interrupciones hay en un procesador? → #Interrupciones **[RECICLADO]**
- **P4)** Cuando se llama a una INT, ¿qué queda almacenado en la pila? → #Interrupciones #Pila
- **P5)** Cálculo de cuántos nanosegundos tarda una memoria caché con 90 % de acierto. → #Cache **[RECICLADO]**
- **P6)** Rango de representación para un exponente en precisión simple. → #IEEE754 **[RECICLADO]**
- **P7)** Set de instrucciones y valor final de AX y BX. → #Assembler
- **P8)** ¿Es optativo tener activada la unidad de segmentación? → #Segmentacion
- **P9)** Si decimos que la dirección lineal es igual a la física, ¿de qué método hablamos? → #Segmentacion #Paginacion **[RECICLADO]**
- **P10)** Resolver el tamaño de una memoria y calcular el rango de direcciones. → #DimMemoria **[RECICLADO]**
- **P11)** Un ejercicio de número negativo a octal. → #Conversiones #ComplementoA2
- **P12)** ¿Qué es una interrupción enmascarable? → #Interrupciones
- **P13)** Diferencia entre un full adder y un half adder. → #LogicaDigital
- **P14)** Mostraban una instrucción assembler: indicar qué método de direccionamiento usaba. → #ModoDireccionamiento **[RECICLADO]**
- **P15)** ¿Qué marca la LDT? → #Segmentacion

## 2023-12-19  ·  `2023-12-19_Final.png` (memoria)  ·  3er llamado, tema 2

- **P1)** a) ¿En qué área de almacenamiento se encuentra un interrupt handler cuando la PC está apagada? b) ¿Qué apunta al interrupt handler cuando la PC está prendida? (r. alumno: vector de interrupción en la IDT). → #Interrupciones
- **P2)** Dirección lineal `00000B5B` y el inicio del frame en `00000123`: dirección física de la página. → #Paginacion
- **P3)** ¿Qué bandera importa en la operación `SBB destino, origen`? (r. alumno: C). → #Assembler #SumaFlags
- **P4)** Rango de overflow de IEEE 754 doble precisión. → #IEEE754 **[RECICLADO]**
- **P5)** ¿Se puede representar 1024 (decimal) en formato signado de 11 bits? Escribir en binario y en hexadecimal. → #ComplementoA2 #Conversiones
- **P6)** `AL = 10000000` y `CF = 0`: realizar ROL y RCR (ambos sobre el valor original); resultado en AL y el carry. → #Rotaciones **[RECICLADO]**
- **P7)** Poner TODOS los nombres que puede tomar el registro contador en arquitectura de 32 bits (r. alumno: ECX, CX, CL, CH). → #Registros **[RECICLADO]**
- **P8)** `CX=000A`, `AX=0000`, `IP=0100`: qué registros afecta cada instrucción: a) `JC 0200` (carry en 1), b) `SUB CX,AX`. → #Assembler #SaltosIP
- **P9)** `80h` como entero signado de 8 bits: valor en decimal (r. alumno: −128). → #ComplementoA2
- **P10)** ¿Qué FF puede reemplazar al FF D por sus entradas? ¿Qué entradas son? (r. alumno: JK con entradas negadas). → #LogicaDigital
- **P11)** Tamaño máximo del segmento en modo real (r. alumno: 64 KB). → #ModosProcesador #Segmentacion **[RECICLADO]**
- **P12)** Vector 14: ¿qué unidad de la CPU lo detecta? ¿De dónde se saca la información para resolverla? → #Excepciones #Paginacion **[RECICLADO]**
- **P13)** ¿Qué sucede con las INT? Tipo, para qué sirven, qué hacen. ¿Qué hace la interrupción INT 0? → #Interrupciones
- **P14)** Ciclo de reloj de menos de 1 ns ≈ y ciclo de máquina de 8 unidades de tiempo: cuánto tarda una instrucción de 2 ciclos de máquina y cuál es la frecuencia. → #Reloj **[RECICLADO]**

## 2024-02-21  ·  `2024-02-21_Final.png` (memoria, solo temas)

- **P1)** Caché: buscar el número de línea según el tamaño de la caché, su organización y el tamaño de la memoria principal. → #Cache **[RECICLADO]**
- **P2)** Definición de TLB. → #Paginacion
- **P3)** Definición de escritura inmediata. → #Cache
- **P4)** Punto flotante: sacar el número decimal a partir de un hexadecimal. → #IEEE754
- **P5)** Assembler con varias instrucciones (sobre todo MOV): cómo quedan los registros; y, suponiendo una instrucción que compare 2 registros, cómo se actualizan. → #Assembler
- **P6)** Dar la dirección lógica de la próxima instrucción con los datos de distintos registros. → #DirFisicaModoReal #SaltosIP
- **P7)** ¿En qué modo la dirección segmentada apunta a un descriptor? → #Segmentacion #ModosProcesador

## 2024-02-27  ·  `2024-02-27_Final.png` (memoria)

- **P1)** ¿Cuántos ciclos de reloj por nanosegundo se hacen con X GHz? ("dijo Quiroga que esto entra en todos los finales"). → #Reloj **[RECICLADO]**
- **P2)** Multiplexor (el ejercicio de trenes que va de 1 vía a n vías). → #LogicaDigital
- **P3)** Caché asociativa de 1 vía: cuál es el sinónimo (correspondencia directa) y qué algoritmo se usa para el reemplazo de líneas, justificando (no se usa ninguno). → #Cache **[RECICLADO]**
- **P4)** ¿Qué formato conviene para un sistema de stock con stock negativo y máximo de 100 unidades? (signado de 8 bits). → #TiposDeDato #ComplementoA2
- **P5)** Sitio web que se puede usar en cualquier parte del mundo: ¿ASCII, Unicode o UTF-8? Justificar (Unicode o UTF-8). → #Codigos **[RECICLADO]**
- **P6)** Si `cmp ah,01` dio los flags C, S y V = 0, ¿qué valores podría haber en AH? (r.: `[2 a 7F]`; con solo esos tres flags también entra `01`, ver guía 01). → #Assembler #SumaFlags **[RECICLADO]**
- **P7)** Una bomba cuyo contador tiene el hexadecimal `7F800000` en coma flotante: ¿por qué se puede tomar con calma la desactivación? (representa infinito positivo). → #IEEE754
- **P8)** Paginación de 2 niveles: a cuáles tablas se accede al buscar una página. → #Paginacion **[RECICLADO]**
- **P9)** Formato de 8 bits signado: una operación dio en hexadecimal `00` y el flag V quedó en 1. ¿Cuál es el número decimal que se quiso representar? → #SumaFlags #ComplementoA2

## 2024-07-16  ·  `2024-07-16_Final.png` (memoria, solo temas)  ·  1er llamado

- 16 ejercicios de 1 o 2 puntos: punto flotante; suma binaria con los estados de los flags como la hace la ALU; 2 ejercicios de assembler; direccionamiento de memorias; segmentación; paginación; 2 ejercicios de interrupciones; memoria caché. → #IEEE754 #SumaFlags #Assembler #DimMemoria #Segmentacion #Paginacion #Interrupciones #Cache

## 2024-07-23  ·  `2024-07-23_Final.jpg` (foto)

- **P1)** Exprese en potencias de 2 el rango de underflow para IEEE 754 de simple precisión e indique qué valor dentro de ese rango queda excluido (1 punto). → #IEEE754 **[RECICLADO]**
- **P2)** Código en modo real: `01C0:0100 MOV BX,000B` / `0103 MOV AX,0000` / `0106 INC AX` / `0107 DEC BX` / `0108 JZ 010C` / `010A JMP 0107 ≈` / `010C ADD AX,BX`. Indique cuántas veces se ejecuta la instrucción DEC y cuál es el valor final de AX (1 punto). → #Assembler #SaltosIP **[RECICLADO]**
- **P3 y P4)** Suma de dos variables en formato de 16 bits (negativos en C2); banderas resultantes `Z=0 S=0 V=1 C=1` (2 puntos). *) ¿Cuál es correcta?: a) se sumaron dos positivos, b) dos negativos, c) dos de distinto signo. **) Rango de representación de dicho formato en potencias de 2. → #SumaFlags #ComplementoA2 **[RECICLADO]**
- **P5)** Se accede a una instrucción con la dirección virtual segmentada `8C66:0000AA44`. a) ¿A qué tabla de descriptores de segmento se accede? b) Si el campo base del descriptor es `80004000`, determine la dirección lineal (1 punto). → #Segmentacion **[RECICLADO]**
- **P6)** ¿Cuántas pastillas necesito para implementar 8 MB de memoria con pastillas de `512K × 4`? (1 punto). → #DimMemoria **[RECICLADO]**
- **P7)** Una memoria de 8 MB (se direcciona a byte) tiene un rango de direcciones en hexadecimal … → #DimMemoria **[RECICLADO]**
- **P8)** Reloj de 4 GHz, ciclo de máquina de 8 ciclos de clock: período de un ciclo de máquina en segundos (1 punto). → #Reloj **[RECICLADO]**
- **P9)** Representar `−4` en punto flotante IEEE 754 (1 punto). → #IEEE754
- **P10)** Caché totalmente asociativa con etiqueta de 15 bits: ¿cuántos bytes (se direcciona a byte) deberá tener la línea si la MP es de 1 MB? (1 punto). → #Cache
- **P11)** Registro de 8 bits con el hexadecimal `2B`: se ejecuta ROR una vez y luego ROL 2 veces. Contenido final en hexadecimal (1 punto). → #Rotaciones **[RECICLADO]**
- **P12)** Método de sustitución de una línea de caché en una organización de correspondencia directa o asociativa de una vía (1 punto). → #Cache **[RECICLADO]**
- **P13)** ¿Cómo se denominan los programas que se ejecutan en la CPU cuando se atiende una interrupción externa? (1 punto). → #Interrupciones **[RECICLADO]**
- **P14)** Modo de direccionamiento en el que el operando está directamente definido en el campo de referencia a dato de la instrucción (1 punto). → #ModoDireccionamiento **[RECICLADO]**
- **P15)** Para establecer la condición de desigualdad entre dos operandos, ¿qué operación entre los operandos se realiza? (1 punto). → #Assembler #SumaFlags
- **P16)** ¿Qué bandera se utiliza para habilitar las interrupciones internas? (1 punto). → #Interrupciones #Excepciones **[RECICLADO]**

## 2024-07-30  ·  `2024-07-30_Final.jpg` (foto)

> 16 preguntas. Grilla: 16→10, 15→9, 14→8, 13→8, 12→7, 11→6, 10→6, 9→6 ≈, 8→5, 7→4, 6→3, 5→2, 4→2, ≤3→1.

- **P1)** Luego de una operación `A − B` con variables ENTERAS NO SIGNADAS los flags dieron `V=1 C=1 Z=0 S=0`. ¿`A > B`? Justificar. → #SumaFlags **[RECICLADO]**
- **P2)** Cantidad de bits de una variable definida como real en doble precisión: nombre de cada campo, bits de cada uno y total. → #IEEE754 **[RECICLADO]**
- **P3)** Memoria de `256 K × 16 bits`: bits necesarios para direccionarla y capacidad total en KBytes. → #DimMemoria **[RECICLADO]**
- **P4)** ¿Qué identifica una etiqueta en una memoria caché totalmente asociativa? → #Cache
- **P5)** Si la unidad de segmentación y la de paginación están encendidas, la dirección lineal coincide con la física. ¿V o F? Justifique en 2 renglones. → #Segmentacion #Paginacion **[RECICLADO]**
- **P6)** Variable A de 8 bits, entera signada (complemento a dos), `A=11101001`: cómo queda representada como real en simple precisión, en hexadecimal. → #IEEE754 #ComplementoA2
- **P7)** Se muestra la línea 5 (de 32 líneas) de la memoria de datos de una caché de correspondencia directa: `Dato7..Dato0 = AA C6 34 CD 3F F7 2B 55`; la etiqueta de 8 bits de la línea 5 es `A9`. a) Dirección física de la RAM si hay acierto y el dato leído es `F7`. b) Tamaño de la memoria principal. → #Cache **[RECICLADO]**
- **P8)** ¿A qué apunta un registro de segmento cuando el procesador trabaja en modo protegido? → #Segmentacion #ModosProcesador **[RECICLADO]**
- **P9)** Dirección lineal `A1289CFE` que entra a la unidad de paginación (activa): a) a qué tablas accede con 2 niveles de acceso; b) qué parte de la dirección lineal coincide con la física con páginas de 16 KB. → #Paginacion **[RECICLADO]**
- **P10)** Se accede a una instrucción con la dirección virtual segmentada `8C62:0000CAB5`. a) ¿A qué tabla de descriptores se accede? b) Si el campo base del descriptor es `40004000`, determine la dirección lineal. → #Segmentacion **[RECICLADO]**
- **P11)** ¿Cuál es la utilidad de los registros FS y GS? → #Registros **[RECICLADO]**
- **P12)** ¿Cómo se denomina el flag que indica si una interrupción puede o no ser atendida? ¿Qué valor toma para habilitar la atención? → #Interrupciones **[RECICLADO]**
- **P13)** ¿Qué sucede con la estructura pipeline si, ante una instrucción de salto, se cumple el mismo? → #Pipeline
- **P14)** Registros `CS=A500 DS=C800 SS=073F IP=0200 SP=FA00`; la siguiente instrucción es `ADD AX,[1000]`. Indicar las direcciones físicas donde se encuentra la instrucción y donde está el dato. → #DirFisicaModoReal **[RECICLADO]**
- **P15)** Modo de direccionamiento de la instrucción del punto anterior. → #ModoDireccionamiento **[RECICLADO]**
- **P16)** Si decimos que una interrupción puede detectarse y corregirse, ¿a cuál interrupción nos referimos? → #Excepciones **[RECICLADO]**

## 2024-12-03  ·  `2024-12-03_Final.jpg` (foto) + `2024-12-03_Final.png` (relato de otro alumno)

> 16 preguntas. Calificación por puntos: ≤4→2, 5→3, 6→4, 7→4, 8→5, 9→6, 10→6, 11→6, 12→7, 13→8, 14→8, 15→9, 16→10.

- **P1)** Registro `DX=AB00`: luego de `SAR DL,1`, ¿cuál es el valor de DX en hexadecimal? ¿Y el del CF? → #Rotaciones **[RECICLADO]**
- **Código para P2–P7:** `0CA5:02EE MOV AX,C010` / `0CA5:02F1 ADD AX,3FEF ≈` / `0CA5:02F4 PUSH AX` / `0CA5:02F6 ≈ JZ 0310` / `0CA5:02F9 ≈ MOV CL,50` / `0CA5:02FC MOV BX,[0500]` / `0CA5:0310 MOV AL,C8` / `0CA5:0312 MOV [2020],AX`. Estado inicial: `AX=0000 BX=FEFF CX=0040 DX=00AA IP=0205 ≈ CS=0CA5 DS=0E00 SS=0CA5 SP=0C00`.
  - **P2)** Dirección segmentada y física donde se encuentra el primer byte de la instrucción `JZ 0310` en código de máquina. → #DirFisicaModoReal #CodigoMaquina
  - **P3)** Tamaño de la instrucción `JZ 0310` (bytes) y cuántos corresponden al código de operación y al operando. → #CodigoMaquina
  - **P4)** Suponiendo que el código de operación del salto condicionado a `Z=1` es `B4`, escriba la instrucción en código de máquina (las direcciones van en little endian). → #CodigoMaquina #Endian
  - **P5)** Dirección física donde se almacena en memoria el operando de `MOV BX,[0500]`. → #DirFisicaModoReal **[RECICLADO]**
  - **P6)** Valor decimal de AL cuando se ejecute la instrucción señalada por `IP=0310`, considerando el dato como signado. → #Assembler #ComplementoA2
  - **P7)** Qué valores se almacenan en las direcciones consecutivas de memoria a partir del desplazamiento `2020` al ejecutar todo el código. → #Assembler #Endian
- **P8)** Indique una instrucción en assembler que permita calcular el complemento a la base de un número alojado en AX. → #Assembler #ComplementoA2
- **P9)** ¿Es verdad que existen solo dos registros del procesador para determinar el campo desplazamiento de una dirección virtual cuando se accede a una estructura alojada en el segmento SS? Si es negativo justifique; si es afirmativo indique cuáles (r. alumno: SP y BP). → #Pila #Registros **[RECICLADO]**
- **P10)** RAM constituida por 256 K marcos de página con páginas de 4 KBytes: tamaño de la RAM. → #Paginacion #DimMemoria **[RECICLADO]**
- **P11)** Para la memoria anterior, cantidad de líneas del bus de direcciones para accederla. → #DimMemoria
- **P12)** Variable A definida como natural (entera SIN signo) almacenada como `11001011`: valor decimal. → #Conversiones
- **P13)** ¿Cómo resultaría la misma variable representada en un procesador de 16 bits? → #TiposDeDato #Conversiones
- **P14)** Escriba un maxitérmino cualquiera para una función de 4 variables. → #LogicaDigital
- **P15)** Indique dos formatos utilizados para variables reales: cada campo y la cantidad de bits de cada uno. → #IEEE754 **[RECICLADO]**
- **P16)** Para el número 123 en base 25, indique el valor en base 5. → #Conversiones **[RECICLADO]**

## 2024-12-10  ·  `2024-12-10_Final.jpg` (foto)  ·  ⚠ fecha tachada en la hoja; la fecha sale del nombre del archivo

> Formato con apartados: A (9 preguntas concisas, mínimo 5 puntos) y B (resolver, 9 puntos, mínimo 5). Hay que aprobar cada apartado y sumar 10. Puntaje: 17→10, 16 y 15→9, 14→8, 13→7, 12→6, 11→5, 10→4.

- **A1)** Para la sentencia `VECTOR(I) = 3` indique por lo menos 2 registros de CPU que podrían estar implicados en el modo de direccionamiento de su código de máquina. → #ModoDireccionamiento #Registros
- **A2)** Un registro de 32 bits almacena `80AA23BBh`. Represéntela si es posible en notación little-endian; en caso contrario indique su valor decimal como información signada. → #Endian #ComplementoA2
- **A3)** ¿Qué significa DRAM? Ventaja o desventaja respecto de la SRAM en relación con su capacidad de almacenamiento. → #DimMemoria
- **A4)** ¿Cómo se denomina la división lógica de un disco magnético que establece la mínima cantidad de bytes que se acceden para leer o escribir? → #ES
- **A5)** Nombre dos instrucciones assembler asociadas a CONSULTA de banderas y dos que MODIFIQUEN banderas. → #Assembler #SumaFlags
- **A6)** ¿Hay alguna consideración que contemplar antes de sustituir una página almacenada en RAM cuyo contenido es CÓDIGO? Justifique. → #Paginacion
- **A7)** Durante la traducción de dirección virtual a física la unidad de segmentación detecta que el desplazamiento supera el campo límite del descriptor. ¿Qué ocurre? → #Segmentacion #Excepciones
- **A8)** ¿En cuántos frames queda dividida una memoria de 1 GB si la página es de 4 KB? → #Paginacion #DimMemoria **[RECICLADO]**
- **A9)** ¿Cómo se denomina el bloque de lógica que permite encauzar la información de una única vía de entrada en 2ⁿ líneas de salida? → #LogicaDigital **[RECICLADO]**
- **B1) (4 puntos)** Registros `CX=000A BX=0B0A IP=0008 CS=0032 SS=0090 SP=4532`: a) valor de CX luego de `SAR CL` y si afecta alguna bandera; b) dirección segmentada que apunta al byte vacío de la pila; c) con BX y CX enteros signados, valor final de BX luego de `SUB BX,CX`; d) con el valor actual de CX, cuántas veces LOOP decrementa el registro hasta salir de la estructura repetitiva. → #Rotaciones #Pila #Assembler **[RECICLADO]**
- **B2) (2 puntos)** Represente `+1` en entero signado formato palabra y en punto flotante de precisión simple, ambos en hexadecimal. → #IEEE754 #ComplementoA2
- **B3) (3 puntos)** `AB55:0103 INT 2` genera el código de máquina `CD02`: a) con qué se asocia el número (el 2) en relación con la IDT o tabla de vectores; inferir el código de `INT 3`; b) expresar verbalmente a qué dirección se salta; c) con la cantidad de bytes del código de máquina, dirección segmentada de la instrucción a la que se retorna luego del IRET. → #Interrupciones #CodigoMaquina #SaltosIP **[RECICLADO]**

## 2025-02-10  ·  `2025-02-10_Final.png` (memoria)  ·  el archivo llegó nombrado 2026-02-10, pero el texto dice "Final 10/02/2025"

- **P1)** Suma de A y B enteros signados (C2) con flags `V=1 S=0 Z=0 C=0` después de la suma. Elija: a) dos positivos, b) dos negativos, c) signos distintos, d) ninguna (según quien lo rindió: b). → #SumaFlags #ComplementoA2 **[RECICLADO]**
- **P2)** V o F, justifique: la señal INTR es la que avisa o habilita la llegada de una interrupción externa hacia la CPU (R: falso, eso lo hace el flag IF). → #Interrupciones **[RECICLADO]**
- **P3)** Mencione una instrucción en assembler que salte si la dirección no es 30 ≈. → #SaltosIP #Assembler
- **P4)** ¿Cómo se denominan los programas que se ejecutan en la CPU cuando se atiende una interrupción? (R: subrutina de atención de interrupción). → #Interrupciones **[RECICLADO]**
- **P5)** V o F, justifique: los Qword tienen 16 bits (R: falso, 64 bits). → #TiposDeDato
- **P6)** ¿Cuál es el registro que se usa para almacenar el contador de un loop? (R: CX). → #Registros **[RECICLADO]**
- **P7)** Defina el rango de valores para evitar underflow en simple precisión (r. alumno: `2^−126` a `−2^−126` ≈). → #IEEE754 **[RECICLADO]**
- **P8)** Mencione los registros que se usan para desplazarse en una pila (R: SS, SP, BP). → #Pila #Registros **[RECICLADO]**
- **P9)** `CL = AB` ≈: se le hace un ROR y luego 2 veces ROL. ¿Cómo queda CL? En hexa (r. alumno: 56; con `AB` da `57`, ver guía 02). → #Rotaciones **[RECICLADO]**
- **P10)** `2^32` direcciones y cada locación almacena 16 bits: rango de direcciones en hexa y capacidad de la RAM. → #DimMemoria **[RECICLADO]**
- **P11)** Diferencia fundamental entre CMP y SUB: a) CMP no modifica banderas, b) SUB solo sirve para comparar, c) CMP solo modifica banderas, d) ninguna (R: c). → #Assembler #SumaFlags
- **P12)** Memoria de 8 GB y páginas de 4 KB: ¿cuántos frames? → #Paginacion #DimMemoria **[RECICLADO]**
- **P13)** RAM de 8 GB ≈ y una matriz de `512 × 4 bits`: ¿cuántas pastillas se necesitan? → #DimMemoria **[RECICLADO]**
- **P14)** Mencione una política de sustitución para una caché de correspondencia directa (R: no tiene políticas de sustitución). → #Cache **[RECICLADO]**
- **P15)** Dibujo de una caché con un dato resaltado: dirección física en hexa (armar etiqueta + línea + columna del dato y pasar a hexa). → #Cache **[RECICLADO]**
- **P16)** ¿Cuál es la bandera que habilita las interrupciones internas? (R: ninguna; son excepciones y siempre se atienden. Poner IF está mal). → #Interrupciones #Excepciones **[RECICLADO]**

## 2025-02-11  ·  `2025-02-11_Final.jpg` (foto)  ·  ⚠ la fecha sale del nombre del archivo

> Arriba venía una tabla ASCII y una caché dibujada (no están en la foto): "te daban un valor, tenías que buscarlo en la tabla y poner su dirección física".

- **P1)** Escriba la dirección física para una organización de correspondencia directa cuyos datos correspondan al número ASCII 38. → #Cache #Codigos **[RECICLADO]**
- **P2)** Con la caché anterior: se lee una línea y después se modifica un byte de la misma. ¿Qué política de escritura se implementó si el valor se almacena en forma simultánea en la memoria de datos y en la RAM? → #Cache **[RECICLADO]**
- **P3)** ¿Algún registro de la CPU permite direccionar un dato alojado en el sector de datos de la caché? Si es afirmativo indique cuál; si no, por qué. → #Cache #Registros
- **P4)** ¿Qué tipo de instrucciones permiten insertar un bit en una cadena binaria alojada en un registro de CPU? → #Rotaciones
- **P5)** Un registro tiene la suma de las notas de dos exámenes: ¿qué instrucción usaría para obtener la nota final en formato sin signo y sin decimales? → #Rotaciones #Assembler
- **P6)** ¿Qué señal se activa en la CPU si un mensaje del programa avisa "conecte el dispositivo a una fuente de alimentación"? → #Interrupciones
- **P7)** ¿Qué ocurre luego de ejecutar `XOR BX,BX` y `DIV AX,BX`? → #Assembler #Excepciones
- **P8)** Sí o no: un dato numérico de tipo byte se almacena en RAM según la técnica LITTLE ENDIAN. Si es negativo justifique; si es positivo dé un ejemplo en hexadecimal. → #Endian
- **P9)** Si la instrucción es `INT 0A`, ¿en qué número de vector se aloja la dirección del servicio que atiende la interrupción? En decimal, e indique si corresponde a una excepción o a una interrupción externa. → #Interrupciones
- **P10)** Formato numérico MÁS adecuado para declarar la variable EDAD si luego se calcula el promedio de edades de una población. → #TiposDeDato
- **P11)** Si el rango de direcciones (hexadecimal) de una memoria de `M × 32` es `000–1FF`, ¿cuál es la capacidad en bytes? → #DimMemoria **[RECICLADO]**
- **P12)** Si el bus de direcciones tiene 16 líneas, ¿cuántas se usan para direccionar ese banco? ¿Cuál es el potencial de almacenamiento con bancos de esa dimensión? → #DimMemoria
- **P13)** `MOV reg1,reg2` y `MOV reg2,reg1` corresponden a `010101100010011100100001` y `010101100010011100010010`; formato: Verbo 16 bits / Registro fuente 4 bits / Registro destino 4 bits. ¿Cuál es el modo de direccionamiento del operando a mover? → #CodigoMaquina #ModoDireccionamiento
- **P14)** Valor HEXADECIMAL correspondiente al verbo. → #CodigoMaquina #Conversiones
- **P15)** Valor binario que identifica a reg1 y a reg2. → #CodigoMaquina
- **P16)** Si el formato de instrucciones es variable como en IA x86, ¿cuántos bytes ocupa RET si el set tiene 65536 instrucciones diferentes? → #CodigoMaquina

## 2025-02-18  ·  `2025-02-18_Final.png` (memoria)

- **P1)** Memoria principal de 2 GB con una caché directa de bloques de 32 b y 128 líneas: a) cantidad de bits que puede direccionar la memoria física medida en bytes; b) tamaño de la caché. → #Cache #DimMemoria **[RECICLADO]**
- **P3)** Hexa `43200000`: decimal en IEEE 754 (con opciones 160 / 180 / 120 / 140). → #IEEE754
- **P4)** Demux de 3×8, salidas 0–7; en L salían 1, 2, 3. Función de L (opción múltiple: `A·(B+~C)`, `A·(~B+C)`, `A·(B+C)`…). → #LogicaDigital
- **P5)** El bit de granularidad expresa que el campo límite debe ser expresado en un byte o 4 kb. Justificar si es falso. → #Segmentacion **[RECICLADO]**
- **P6)** Un hexa se guarda en las direcciones `0100`–`0103` en big endian: cómo queda en memoria. → #Endian
- **P7)** Qué flag y en qué estado está cuando se está atendiendo una interrupción. → #Interrupciones **[RECICLADO]**
- **P8)** Cómo se denominan los registros donde se define si se usa modo real o protegido, paginación y páginas de 4 kb o 4 mb. → #Registros #ModosProcesador
- **P9)** Espacio de direcciones de la memoria física de n bits: cómo se representa en potencia de 2. → #DimMemoria
- **P10)** Opción múltiple: cuáles se relacionan con "una interrupción que debe ser atendida y es crítico atenderla": Externa / Excepción / NMI / INTR / INT #. → #Interrupciones
- **P11)** Sistema con segmentación paginada, páginas de 4 kb: 1 segmento de pila de 200 b, 2 de código de 2048 y 1 de datos de 64 kb. ¿Cuántas páginas se necesitan? → #Paginacion #Segmentacion
- **P12)** Sistema con segmentación pura cuya última lectura fue de 4096 b: a) al ejecutar la 3ra instrucción, estado del flag P; b) valor de G; c) qué marca el campo límite y por qué en paginación no se utiliza; d) la última dirección fue `32 70 00`: cómo queda la dirección después de la instrucción. → #Segmentacion **[RECICLADO]**

## 2025-07-29  ·  `2025-07-29_Final.jpg` (foto) + `2025-07-29_Final-resolucion-1.png` / `-2.png` (dos resoluciones de alumnos; la 2 está corregida por el docente, nota 5)

> 16 preguntas. Grilla: 16→10, 15→9, 14→8, 13→8, 12→7, 11→6, 10→6, 9→6, 8→5, 7→4, 6→3, 5→2, 4→2, ≤3→1. "No se aplican fracciones de puntaje a la pregunta parcialmente contestada. Para aprobar se requiere 6."

- **P1)** ¿Qué tipo y dimensión es un circuito combinacional que permite encauzar la información de una única línea de entrada en una de 1000 líneas posibles de salida? (r. alumno: demultiplexor 1×1000). → #LogicaDigital **[RECICLADO]**
- **P2)** V o F, justificando: con n=8 bits en complemento a 1, el −0 y el +0 tienen la misma representación (R: falso, `00000000` y `11111111`; el que puso verdadero tuvo mal). → #ComplementoA2
- **P3)** Primer valor en el que una variable tipo Word entera signada (C2) arroja overflow por el lado negativo: a) `−2¹⁶+1`, b) `−2¹⁵+1`, c) `−2¹⁶`, d) `−2¹⁵`, e) ninguna (r. alumno: e, porque `−2¹⁵` es representable; al que marcó d se la corrigieron mal). → #ComplementoA2 #TiposDeDato
- **P4)** En una comparación de A y B enteras sin signo los flags indican `Z=0 V=1 S=1 C=0`: a) qué operación aritmética realiza la ALU; b) cómo es A respecto de B, justificar (r. alumno: a) resta). → #SumaFlags **[RECICLADO]**
- **P5)** ¿Qué función cumple el módulo PIC o APIC? (r. alumno: gestionar las interrupciones del sistema). → #Interrupciones
- **P6)** `MOV AX,[3000]` con `AX=0110 BX=3000 CX=00AA IP=0500 SP=FF00 CS=C050 DS=D200 SS=A000`: dirección segmentada y física donde se encuentra el operando (r. alumno: `D200:3000`, `D5000`). → #DirFisicaModoReal **[RECICLADO]**
- **P7)** Una interrupción NMI, ¿consulta el IF? Justifique (r. alumno: no, es no enmascarable). → #Interrupciones **[RECICLADO]**
- **P8)** Si `CL = AF`, al ejecutarse `SAR CL,1` ¿cómo queda CL? (r. alumno: `D7`). → #Rotaciones **[RECICLADO]**
- **P9)** Si una dirección segmentada tiene un campo desplazamiento de 64 bits, ¿a cuántos bytes en el segmento podría direccionar? (r. alumno: `2⁶⁴`; "16 MB" corregido mal). → #Segmentacion #DimMemoria
- **P10)** Para los flip-flop JK indique cuáles son verdaderas, justificando: a) la salida sigue al valor de J; b) pueden sincronizarse por reloj; c) permiten en sus entradas la condición inválida del RS; d) son equivalentes a los flip-flop T sin excepción; e) ninguna (marcar b y d: corregido mal; otro alumno puso b y c). → #LogicaDigital
- **P11)** Una dirección de memoria es `0x3FC0`; si se le resta un offset de `1101011₂`, ¿cuál es la nueva dirección en hexadecimal? (r. alumno: `3F55`). → #Conversiones
- **P12)** Un multiplexor de 16 entradas: cuántas entradas de selección necesita y cuántas salidas posee (r. alumno: 4 y 1). → #LogicaDigital
- **P13)** Qué mecanismo optimiza o reduce la sobrecarga de la paginación: a) TLB, b) aumentar el tamaño de página, c) desactivar la memoria virtual, d) usar solo segmentación, e) ninguna (r. alumno: a). → #Paginacion **[RECICLADO]**
- **P14)** Caché de correspondencia directa con la vía dividida en 8 líneas de 8 bytes y memoria principal de 16 KB: formato (campos y bits por campo) de la dirección (r. alumno: etiqueta 8 / índice 3 / offset 3). → #Cache **[RECICLADO]**
- **P15)** Para el ejercicio anterior, capacidad de la memoria caché. ¿Es igual a la capacidad de una vía? Justifique (r. alumno: 64 bytes). → #Cache
- **P16)** En paginación, para qué sirve el directorio de páginas: a) almacenar datos de usuario, b) contener referencias a tablas de páginas, c) gestionar la memoria caché, d) traducir direcciones IP, e) ninguna (r. alumno: b). → #Paginacion **[RECICLADO]**

## 2025-12-02  ·  `2025-12-02_Final.png` + `2025-12-02_Final-parte2.jpg` (memoria, dos relatos)

- **P1)** Un dato hexadecimal (`aabbccdd`) a pasar a little endian. → #Endian
- **P2)** Nombrar 2 compuertas según si sus salidas son iguales o distintas ≈; el otro relato: nombre de la compuerta que permite verificar que 2 entradas son iguales (XNOR). → #LogicaDigital
- **P3)** ¿Cuál es el principio para que la caché tenga una alta probabilidad de aciertos? → #Cache
- **P4)** ¿Qué método o mecanismo usarías para una memoria de correspondencia directa? → #Cache **[RECICLADO]**
- **P5)** ¿Qué tipo de interrupción es cuando no hay un segmento o una página? → #Excepciones **[RECICLADO]**
- **P6–P8)** Enunciado general: dirección de 24 bits, caché de 128 líneas de 32 palabras (bytes) cada una: a) capacidad de la memoria principal; b) capacidad de la caché; c) bits de la etiqueta. → #Cache #DimMemoria **[RECICLADO]**
- **P9)** Una instrucción assembler: decir qué modo de direccionamiento es. → #ModoDireccionamiento **[RECICLADO]**
- **P10)** Daban una definición y era "movimiento inmediato" ≈. → #ModoDireccionamiento **[RECICLADO]**
- **P12)** Sacar la dirección física del dato y de una instrucción. → #DirFisicaModoReal **[RECICLADO]**
- **P13)** Imagen virtual con un segmento de datos, uno de código y uno de pila (tamaños en bytes): ¿en cuántas páginas queda dividida? ("sacado de los ejercicios de los parciales de 2025"). → #Paginacion #Segmentacion **[RECICLADO]**
- **P14–P16)** Código assembler en modo protegido: valor binario del selector para ejecutar la instrucción; valor de TI y qué significa; dirección física de una instrucción en 32 bits. → #Segmentacion #ModosProcesador **[RECICLADO]**

## 2025-12-16  ·  `2025-12-16_Final.png` (memoria, 5 preguntas)

- **P1)** Un único display de 7 segmentos identifica el piso del ascensor: ¿qué código binario usaría para los bits de entrada de este tipo de circuito y cuántas funcionalidades y salidas tiene? → #LogicaDigital #Codigos
- **P2)** Una operación de coma fija con 8 bits dio `00h` y `V=1`: ¿cuál era el valor pretendido y qué modificación de datos válida debe hacer el programador para que sea exitosa? → #SumaFlags #ComplementoA2 **[RECICLADO]**
- **P3)** Imagen virtual de un programa de 201 MB de código, 256 MB de datos y 100 B reservados para la pila: ¿en cuántas páginas de 4 MB se puede dividir? → #Paginacion #Segmentacion **[RECICLADO]**
- **P4)** Si se debe demultiplexar un bus de 4 bits para almacenar en 8 posibles registros, ¿cuántas salidas de datos y de selección se requieren en cada demux? → #LogicaDigital **[RECICLADO]**
- **P5)** Contador sincrónico con 3 biestables T que cuenta eventos de clock de un reloj de 2 GHz: ¿cuántos nanosegundos tarda en llegar a 0 si se carga `110` (binario)? → #LogicaDigital #Reloj **[RECICLADO]**

## 2026-02-24  ·  sin archivo (texto de un chat, pegado por el usuario el 2026-12-10) (memoria)

- **P1)** Suma con primer operando hexadecimal `FF` y resultado decimal `−129` con overflow; en formato signado, obtener el 2do operando en hexadecimal. → #SumaFlags #ComplementoA2
- **P2)** Caché directa (1 vía), dirección `FF00`, 16 líneas × 16 bytes: tamaño de la etiqueta. → #Cache **[RECICLADO]**
- **P3)** Tiempo de acceso si no está en caché y va a RAM, con ns (ej.: 4 ns a caché, 200 ns a memoria). → #Cache **[RECICLADO]**
- **P4)** Explicar cada parte de: `Dirección = Reg Base + Registro Índice × Factor Escala`. → #ModoDireccionamiento
- **P5)** Si con lo anterior se direcciona a 20 elementos, de cuánto sería el factor escala. → #ModoDireccionamiento
- **P6)** Formato más adecuado para representar números entre `2^(−100) < N < 1`. → #IEEE754 #TiposDeDato
- **P7)** Pasaje de complemento restringido a condicional ≈. → #ComplementoA2
- **P8)** 0 decimal a punto flotante de precisión simple. → #IEEE754 **[RECICLADO]**
- **P9)** Justificar el pasaje directo entre base 3 y base 9; dar un ejemplo numérico. → #Conversiones **[RECICLADO]**
- **P10)** Pasar 10, 100 y 1000 de binario a octal, hexadecimal y base 5. → #Conversiones
- **P11)** Memoria de `256 × 256` con celdas de 32 bits: cuántos frames para que entre completa en una RAM de páginas de 4 kb. → #Paginacion #DimMemoria **[RECICLADO]**
- **P12)** Qué circuito combinacional equivale a un supermercado con una sola caja que atiende 3 colas (prioridad por discapacidad, prioridad por tarjeta y el resto). → #LogicaDigital
- **P13)** Valor de AH si la instrucción es `CMP AH,01` y las banderas son S, V = 0 y Z = 1. → #Assembler #SumaFlags **[RECICLADO]**
- **P14)** Escribir un salto condicional luego de la instrucción anterior que se cumpla si dio 0. → #SaltosIP #Assembler
- **P15)** Comando assembler para llamar a la interrupción número `21₁₆`. → #Interrupciones #Assembler

## sin-fecha  ·  `sin-fecha_Final.jpg` + `sin-fecha_Final-resuelto.jpg`  ·  ⚠ formato A/B (como dic-2024 y los de 2019); el bloque del segmento de 4096 bytes con base `32 42 70 00` circula como final de 2019

> Las respuestas en rojo del resuelto están tipeadas: son la resolución de la cátedra (R).

- **A1)** Estructura de datos que se usa para resguardar el contenido de los registros de CPU (R: pila o stack). → #Pila
- **A2)** Nombre genérico de la técnica para actualizar la memoria principal desde caché, y denominación particular cuando se escribe en MP al mismo tiempo que en caché (R: política de escritura; write through o escritura inmediata). → #Cache **[RECICLADO]**
- **A3)** Finalidad de los registros de segmento en modo real y en modo protegido (R: en modo real contienen la "base" de la dirección segmentada; en modo protegido, el selector). → #Segmentacion #ModosProcesador #Registros **[RECICLADO]**
- **A4)** Registro que actúa como "contador de programa" o "puntero de instrucción" y de cuántos bits puede constar (R: IP de 16 bits, EIP de 32). → #Registros
- **A5)** ¿Dónde se encuentra el operando con direccionamiento inmediato? (R: en la misma instrucción). → #ModoDireccionamiento **[RECICLADO]**
- **A6)** Qué es el buffer de traducción anticipada y qué información guarda (R: memoria de reducida capacidad que guarda dirección lineal y física de las últimas 32 páginas accedidas). → #Paginacion **[RECICLADO]**
- **A7)** ¿En qué unidad se mide el ciclo completo de una instrucción? (R: en ciclos de reloj). → #Reloj #UC
- **A8)** Señal de respuesta de la CPU a la solicitud de atención de un dispositivo externo y módulo que gestiona esas señales (R: INTA; el APIC). → #Interrupciones **[RECICLADO]**
- **A9)** Parámetro que indica la cantidad de bits transmitidos por unidad de tiempo por un bus y sus unidades (R: velocidad de transferencia; Megabit/s o Gigabit/s). → #ES
- **B1) (3 puntos)** Una CPU genera una dirección de 34 bits: a) tamaño potencial de la memoria principal (R: 16 Giga); b) bits significativos para direccionar una DRAM de 8 Gigabytes (R: 33); c) si los 8 Giga están en cuatro placas de 8 chips, cómo es la matriz `m×8` de cada chip y su capacidad (R: `256M×8`, 256 MB). → #DimMemoria **[RECICLADO]**
- **B2) (4 puntos)** Proceso en un sistema con memoria virtual puramente segmentada, primer segmento de código de 4096 bytes: a) campo P cuando se ejecuta la tercera instrucción (R: 1); b) qué valor del selector permite acceder al segmento (R: el índice de tabla; TI, bit 2, en 0 ≈ indicando la tabla de descriptores); c) bit G (R: 0, el tamaño se expresa en bytes); d) base `32 42 70 00`: dirección física del último byte (R: `32 42 7F FF`). → #Segmentacion **[RECICLADO]**
- **B3) (1 punto)** `AB55:0103 MOV AX,[AAAA]`: si la instrucción siguiente está en la dirección física `AB656`, tamaño de la instrucción y bytes del código de operación (R: 3 bytes; 1 de código de operación). → #CodigoMaquina #DirFisicaModoReal **[RECICLADO]**

## sin-fecha-2  ·  `sin-fecha-2_Final.jpg` + `sin-fecha-2_Final-resuelto.jpg`  ·  ⚠ mismo formato A/B y mismo bloque de segmento de 4096 bytes que `sin-fecha`

> Respuestas en rojo tipeadas: resolución de la cátedra (R).

- **A1)** ¿Desde qué lugar se extraen los valores que permiten restaurar los registros de CPU para una tarea entrante? (R: estructura de datos pila). → #Pila
- **A2)** Nombre dos registros de CPU que se usen en el campo desplazamiento de una dirección virtual (R: EIP, ESP). → #Registros **[RECICLADO]**
- **A3)** Finalidad de los registros SI y DI en modo real (R: direccionamiento indexado). → #Registros #ModoDireccionamiento
- **A4)** Cómo se denominan los registros que se pueden usar como registros "base" (R: registros de segmento). → #Registros #Segmentacion
- **A5)** A qué hace referencia el modo directo por registro o de registro (R: el operando se aloja en un registro de CPU). → #ModoDireccionamiento **[RECICLADO]**
- **A6)** Si el campo EDATA de una instrucción es de 32 bits y aloja un dato (modo inmediato), valor máximo entero en hexadecimal o potencias de 2 (R: `2^N − 1`). → #ModoDireccionamiento #Conversiones
- **A7)** ¿Qué es un hercio o Hz? (R: medida de frecuencia, ciclos por segundo). → #Reloj
- **A8)** Señal que indica la solicitud de atención de un dispositivo externo (R: INTR). → #Interrupciones **[RECICLADO]**
- **A9)** ¿Cómo clasificaría una interrupción producida por una división por cero? (R: excepción). → #Excepciones **[RECICLADO]**
- **B1) (2 puntos)** La dirección física de la última posición de una memoria es `FF FF FF FF`: a) valor de m si es direccionable al octeto (`m × 8`) (R: 4G posiciones); b) rango de direcciones (R: `[0, 2³²−1]`). → #DimMemoria **[RECICLADO]**
- **B2) (3 puntos)** `3BB0:0103 MOV AX,[35B0]` en modo real: a) con `DS=AB55`, dirección física del operando (R: `AEB00`); b) con `SS=3700` y `SP=FFFE`, dirección segmentada del byte vacío de la pila luego de un PUSH (R: `3700:FFFC`); c) si la instrucción siguiente está en la física `3BC07`, tamaño de la instrucción y bytes del código de operación (R: 4 bytes; 2 de código de operación y 2 de referencia al dato `35B0`). → #DirFisicaModoReal #Pila #CodigoMaquina **[RECICLADO]**
- **B3) (3 puntos)** Memoria virtual puramente segmentada, primer segmento de código de 4096 bytes: a) valor del campo límite del descriptor (R: `01000₁₆`); b) bit P al ejecutar la tercera instrucción (R: 1); c) base `00 00 10 00`: dirección física del último byte (R: `00001FFF`). → #Segmentacion **[RECICLADO]**

## sin-fecha-3  ·  sin archivo (captura de un chat, pegada por el usuario el 2026-12-10) (memoria)  ·  ⚠ según el usuario es un final reciente

- **P1)** Un contador regresivo debe ser 0 luego de contar 3554 eventos de clock: ¿de cuánto es su módulo? → #LogicaDigital
- **P2)** Completar: paralelismo redundante / paralelismo vectorial. → #Paralelismo
- **P3)** Nombre del error de dato fuera de rango en `2^1234` y `2^−1234`. → #IEEE754 **[RECICLADO]**
- **P4)** Modo real, `DS=2000H`; el código nativo de la instrucción es `A400002` ≈ y el COP es de 8 bits: ¿cuál es la dirección física? → #DirFisicaModoReal #CodigoMaquina **[RECICLADO]**
- **P5)** Modo protegido, selector `0013H`: índice de la GDT, bit TI (local o global) y RPL (nivel). → #Segmentacion **[RECICLADO]**
- **P6)** a) Rango del exponente de la característica en doble precisión; b) `8000–7FFF` en hexa con formato de número signado ≈. → #IEEE754 #ComplementoA2 **[RECICLADO]**
- **P7)** Matriz de memoria `G × 32 bits`: capacidad en bits y bytes, tamaño del MAR y del MDR y cantidad de líneas. → #DimMemoria **[RECICLADO]**
- **P8)** [no la anotó].
- **P9)** Paginación, dirección lineal `00401005H`: índice de tabla de directorio de páginas, de tabla de páginas y desplazamiento. ¿Qué indica el bit P=0? → #Paginacion **[RECICLADO]**
- **P10)** Qué significan los vectores de interrupción 0, 2 y 14 (y algo más). → #Interrupciones #Excepciones **[RECICLADO]**
- **P11–P12)** Fórmulas de la caché ≈ (según quien lo rindió, "12 y 13 eran fórmulas de la caché"). → #Cache
- **P13)** Tiempo de ciclo de reloj correspondiente a 0,5 GHz; cuánto tarda en reiniciarse el registro luego de la primera instrucción ≈. → #Reloj **[RECICLADO]**
- **P14)** Representar `−32768` decimal en el menor formato posible de coma fija; nombre del tipo de dato según Intel. → #ComplementoA2 #TiposDeDato
- **P15)** `INT #` alojado en `3245:0020` y ocupa 2 bytes: valor de CS e IP luego de la ejecución de IRET. → #Interrupciones #SaltosIP **[RECICLADO]**
- **P16)** ¿Cuál es la técnica que hace que se ejecuten todas las instrucciones aun cuando dependen del valor del predicado? → #Pipeline #Paralelismo

---

## Índice inverso: tema → fechas

> 24 finales, 318 ítems. "Ítems" cuenta cada pregunta que lleva el tag (una pregunta puede llevar varios).

| Tag | Ítems | Finales (de 24) | Fechas |
|---|---|---|---|
| `#Segmentacion` | 31 | 17 | 2022-05, 2022-09, 2023-03-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-21, 2024-07-16, 2024-07-23, 2024-07-30, 2024-12-10, 2025-02-18, 2025-07-29, 2025-12-02, 2025-12-16, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#Paginacion` | 31 | 20 | 2021-12-09, 2022-05, 2022-09, 2023-03-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-21, 2024-02-27, 2024-07-16, 2024-07-30, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-18, 2025-07-29, 2025-12-02, 2025-12-16, 2026-02-24, sin-fecha, sin-fecha-3 |
| `#Assembler` | 29 | 15 | 2021-12-09, 2022-05, 2023-03-07, 2023-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-21, 2024-02-27, 2024-07-16, 2024-07-23, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-11, 2026-02-24 |
| `#DimMemoria` | 29 | 19 | 2022-05, 2022-09, 2023-03-07, 2023-07, 2023-12 (1er llamado), 2024-07-16, 2024-07-23, 2024-07-30, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-11, 2025-02-18, 2025-07-29, 2025-12-02, 2026-02-24, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#Cache` | 29 | 17 | 2022-05, 2022-09, 2023-03-07, 2023-12 (1er llamado), 2024-02-21, 2024-02-27, 2024-07-16, 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-11, 2025-02-18, 2025-07-29, 2025-12-02, 2026-02-24, sin-fecha, sin-fecha-3 |
| `#Interrupciones` | 27 | 17 | 2021-12-09, 2022-09, 2023-07, 2023-12 (1er llamado), 2023-12-19, 2024-07-16, 2024-07-23, 2024-07-30, 2024-12-10, 2025-02-10, 2025-02-11, 2025-02-18, 2025-07-29, 2026-02-24, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#ComplementoA2` | 26 | 17 | 2021-12-09, 2022-05, 2022-09, 2023-03-07, 2023-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-27, 2024-07-23, 2024-07-30, 2024-12-03, 2024-12-10, 2025-02-10, 2025-07-29, 2025-12-16, 2026-02-24, sin-fecha-3 |
| `#SumaFlags` | 22 | 15 | 2022-05, 2022-09, 2023-03-07, 2023-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-27, 2024-07-16, 2024-07-23, 2024-07-30, 2024-12-10, 2025-02-10, 2025-07-29, 2025-12-16, 2026-02-24 |
| `#IEEE754` | 22 | 17 | 2021-12-09, 2022-09, 2023-03-07, 2023-07, 2023-12 (1er llamado), 2023-12-19, 2024-02-21, 2024-02-27, 2024-07-16, 2024-07-23, 2024-07-30, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-18, 2026-02-24, sin-fecha-3 |
| `#Registros` | 18 | 12 | 2021-12-09, 2022-05, 2023-12 (1er llamado), 2023-12-19, 2024-07-30, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-11, 2025-02-18, sin-fecha, sin-fecha-2 |
| `#LogicaDigital` | 16 | 12 | 2022-09, 2023-12 (1er llamado), 2023-12-19, 2024-02-27, 2024-12-03, 2024-12-10, 2025-02-18, 2025-07-29, 2025-12-02, 2025-12-16, 2026-02-24, sin-fecha-3 |
| `#ModoDireccionamiento` | 15 | 11 | 2022-09, 2023-03-07, 2023-12 (1er llamado), 2024-07-23, 2024-07-30, 2024-12-10, 2025-02-11, 2025-12-02, 2026-02-24, sin-fecha, sin-fecha-2 |
| `#Conversiones` | 14 | 8 | 2022-05, 2023-12 (1er llamado), 2023-12-19, 2024-12-03, 2025-02-11, 2025-07-29, 2026-02-24, sin-fecha-2 |
| `#Excepciones` | 14 | 12 | 2021-12-09, 2022-05, 2023-03-07, 2023-12-19, 2024-07-23, 2024-07-30, 2024-12-10, 2025-02-10, 2025-02-11, 2025-12-02, sin-fecha-2, sin-fecha-3 |
| `#CodigoMaquina` | 13 | 8 | 2021-12-09, 2023-03-07, 2024-12-03, 2024-12-10, 2025-02-11, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#Rotaciones` | 12 | 10 | 2021-12-09, 2022-05, 2023-07, 2023-12-19, 2024-07-23, 2024-12-03, 2024-12-10, 2025-02-10, 2025-02-11, 2025-07-29 |
| `#SaltosIP` | 12 | 10 | 2021-12-09, 2022-05, 2023-07, 2023-12-19, 2024-02-21, 2024-07-23, 2024-12-10, 2025-02-10, 2026-02-24, sin-fecha-3 |
| `#DirFisicaModoReal` | 12 | 11 | 2022-09, 2023-03-07, 2023-07, 2024-02-21, 2024-07-30, 2024-12-03, 2025-07-29, 2025-12-02, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#Pila` | 11 | 9 | 2021-12-09, 2022-09, 2023-03-07, 2023-12 (1er llamado), 2024-12-03, 2024-12-10, 2025-02-10, sin-fecha, sin-fecha-2 |
| `#Endian` | 10 | 8 | 2021-12-09, 2023-03-07, 2023-07, 2024-12-03, 2024-12-10, 2025-02-11, 2025-02-18, 2025-12-02 |
| `#TiposDeDato` | 9 | 9 | 2022-05, 2023-07, 2024-02-27, 2024-12-03, 2025-02-10, 2025-02-11, 2025-07-29, 2026-02-24, sin-fecha-3 |
| `#Reloj` | 8 | 8 | 2021-12-09, 2023-12-19, 2024-02-27, 2024-07-23, 2025-12-16, sin-fecha, sin-fecha-2, sin-fecha-3 |
| `#ModosProcesador` | 8 | 8 | 2021-12-09, 2022-09, 2023-12-19, 2024-02-21, 2024-07-30, 2025-02-18, 2025-12-02, sin-fecha |
| `#Codigos` | 5 | 5 | 2021-12-09, 2023-07, 2024-02-27, 2025-02-11, 2025-12-16 |
| `#Pipeline` | 4 | 4 | 2022-05, 2022-09, 2024-07-30, sin-fecha-3 |
| `#Paralelismo` | 3 | 2 | 2022-05, sin-fecha-3 |
| `#ES` | 3 | 3 | 2021-12-09, 2024-12-10, sin-fecha |
| `#UC` | 2 | 2 | 2021-12-09, sin-fecha |
| `#Unidades` | 1 | 1 | 2023-07 |

## Problemas reciclados

Lo que se repite se vuelve a tomar. Familias con el mismo enunciado (cambian los números):

- **Segmento de código de 4096 bytes, segmentación pura** (bit P en la 3ra instrucción, bit G, campo límite, selector/TI, dirección del último byte con la base dada): sin-fecha (base `32 42 70 00`), sin-fecha-2 (base `00 00 10 00`), 2025-02-18. → #Segmentacion
- **Dirección virtual segmentada `selector:desplazamiento`** → a qué tabla (GDT/LDT por el bit TI), índice, RPL y dirección lineal = base + desplazamiento: 2023-03-07, 2024-07-23 (`8C66:0000AA44`, base `80004000`), 2024-07-30 (`8C62:0000CAB5`, base `40004000`), 2025-12-02, sin-fecha-3 (selector `0013H`). → #Segmentacion
- **Dirección lineal `A1289CFE` en paginación de 2 niveles** (tablas, descriptor, parte que coincide con la física): 2023-03-07, 2024-07-30; variantes: 2024-02-27, sin-fecha-3 (`00401005H`), 2021-12-09. → #Paginacion
- **Lineal = física, V o F / "¿cómo está gestionada la memoria?"**: 2022-09, 2023-03-07, 2023-12 (1er), 2024-07-30. → #Segmentacion #Paginacion
- **Frames = memoria / tamaño de página**: 2022-09 (8G / 4K), 2024-12-03 (256K marcos × 4K), 2024-12-10 (1 GB / 4 KB), 2025-02-10 (8 GB / 4 KB), 2026-02-24. → #Paginacion
- **Imagen virtual con segmentos de código, datos y pila: ¿cuántas páginas?**: 2025-02-18, 2025-12-02, 2025-12-16. → #Paginacion
- **Caché de correspondencia directa: bits de etiqueta / línea / byte**: 2022-05, 2022-09, 2024-02-21, 2025-02-18, 2025-07-29, 2025-12-02, 2026-02-24. → #Cache
- **Caché dibujada: dirección física del dato resaltado**: 2024-07-30, 2025-02-10, 2025-02-11. → #Cache
- **"Política de sustitución en correspondencia directa"** (no hay) y sinónimo "asociativa de una vía": 2023-03-07, 2024-02-27, 2024-07-23, 2025-02-10, 2025-12-02. → #Cache
- **Política de escritura / escritura inmediata**: 2024-02-21, 2025-02-11, sin-fecha. → #Cache
- **Tiempo de acceso con % de aciertos**: 2023-12 (1er), 2026-02-24. → #Cache
- **Rango de direcciones en hexa y capacidad de una memoria `m × n`**: 2022-05, 2022-09, 2023-07, 2023-12 (1er), 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-11, sin-fecha-2, sin-fecha-3. → #DimMemoria
- **Cantidad de pastillas / chips**: 2024-07-23, 2025-02-10, sin-fecha. → #DimMemoria
- **ROR una vez y ROL dos veces** (`57h`, `2B`, `AB`): 2022-05, 2024-07-23, 2025-02-10; **`SAR`** (`CL=AF`, `DL`): 2024-12-03, 2024-12-10, 2025-07-29; ROR/ROL/RCR sueltos: 2023-07, 2023-12-19. → #Rotaciones
- **Traza `MOV / INC / DEC / JZ / JMP / ADD`** (valor final de AX y BX): 2021-12-09, 2024-07-23. → #Assembler
- **`CMP AH,n` con ciertos flags → valor de AH**: 2023-07, 2024-02-27, 2026-02-24. → #Assembler #SumaFlags
- **Suma de signados con flags dados → ¿qué signos tenían los operandos?**: 2024-07-23, 2025-02-10; **resta/comparación de no signados → ¿A > B?**: 2024-07-30, 2025-07-29; **resultado `00h` con V=1**: 2024-02-27, 2025-12-16. → #SumaFlags
- **`MOV AX,[dir]` con los registros dados → dirección segmentada y física del operando**: 2022-09, 2024-07-30, 2024-12-03, 2025-07-29, sin-fecha-2. → #DirFisicaModoReal
- **Tamaño de la instrucción a partir de la dirección de la siguiente**: sin-fecha, sin-fecha-2, 2024-12-03. → #CodigoMaquina
- **IP después de un salto no tomado / de `INT n` + IRET**: 2023-07 (×2), 2024-12-10, sin-fecha-3. → #SaltosIP #Interrupciones
- **Registro contador (CX/ECX) y registros de la pila (SS, SP, BP)**: 2022-05, 2023-12-19, 2025-02-10, 2024-12-03, sin-fecha-2. → #Registros #Pila
- **Modo de direccionamiento de una instrucción dada / definición de inmediato o de registro**: 2023-03-07, 2023-12 (1er), 2024-07-23, 2024-07-30, 2025-12-02, sin-fecha, sin-fecha-2. → #ModoDireccionamiento
- **Bandera que habilita interrupciones (IF) / "¿qué bandera habilita las internas?" (ninguna) / NMI no consulta IF**: 2024-07-23, 2024-07-30, 2025-02-10, 2025-02-18, 2025-07-29. → #Interrupciones
- **Cantidad de interrupciones (256)**: 2022-09, 2023-12 (1er). **Rutina de atención de interrupción**: 2024-07-23, 2025-02-10. **INTR / INTA / APIC**: 2025-02-10, 2025-07-29, sin-fecha, sin-fecha-2. → #Interrupciones
- **Excepción que se detecta y se corrige (falta) / vector 14 / excepciones de memoria virtual**: 2022-05 (×2), 2023-03-07 (×2), 2023-12-19, 2024-07-30, 2025-12-02, sin-fecha-3. → #Excepciones
- **IEEE 754: rangos de overflow/underflow y campos de simple/doble**: 2023-12 (1er), 2023-12-19, 2024-07-23, 2024-07-30, 2024-12-03, 2025-02-10, sin-fecha-3; **cero / infinito**: 2021-12-09, 2024-02-27, 2026-02-24. → #IEEE754
- **Período de reloj a partir de los GHz y ciclo de máquina de 8 ciclos**: 2021-12-09 (21 GHz), 2023-12-19, 2024-02-27, 2024-07-23 (4 GHz), 2025-12-16, sin-fecha-3 (0,5 GHz). → #Reloj
- **Demultiplexor "una entrada a 2ⁿ salidas"**: 2024-12-10, 2025-07-29, 2025-12-16; multiplexor: 2024-02-27, 2025-07-29. → #LogicaDigital
- **Tamaño máximo del segmento en modo real (64 KB)**: 2022-09, 2023-12-19. → #ModosProcesador
- **Registros de segmento / FS y GS en modo protegido**: 2023-12 (1er), 2024-07-30, sin-fecha. → #Registros #Segmentacion
- **Codificación para un sistema mundial (Unicode / UTF-8)**: 2023-07, 2024-02-27. → #Codigos
- **Cambio de base entre potencias (base 25 → 5, base 3 → 9)**: 2024-12-03, 2026-02-24. → #Conversiones

## Equivalencias

- `2024-12-03_Final.jpg` (foto) y `2024-12-03_Final.png` (relato de memoria) son el mismo final: se indexó la foto; el relato solo aporta las respuestas del alumno.
- `sin-fecha` y `sin-fecha-2` comparten formato y el bloque del segmento de 4096 bytes, pero son temas distintos (cambian las bases y la parte A): se practican los dos.

## Notas de formato del examen (para `/estrategia` y `/simulacro`)

- **2021:** virtual, 20 preguntas de opción múltiple en 40 minutos.
- **2022 a 2025:** escrito presencial, una hoja, **16 preguntas cortas** de 1 punto (a veces una vale 2). Se aprueba con **10 de 16** en 2022 y con **9 de 16** desde marzo de 2023 (grillas de 2023-03-07, 2024-07-30, 2024-12-03 y 2025-07-29: 9→6, 8→5). No hay puntaje parcial por pregunta.
- **Variante con apartados (sin-fecha, sin-fecha-2, 2022-05, 2024-12-10):** A "responder de manera concisa" (8–9 preguntas) y B "resolver" (bloques de 1 a 4 puntos); hay que aprobar cada apartado (mínimo 5 puntos en cada uno) y sumar 10 de 17.

## Parciales de 2026 (no son finales: no cuentan en las frecuencias)

> Segundo parcial y su recuperatorio de la comisión K1001, cursada 2026, conseguidos el 2026-12-18 por un grupo de la materia (fotos no versionadas: una tiene la letra de un alumno). Mismo formato que el final: 16 preguntas cortas, se aprueba con 9. Un alumno que rindió en diciembre de 2026 contó que en el final "tomaron casi todo del segundo parcial: caché, assembler, PUSHA/POPF, direccionamiento". Sirven como predictor del final del 2026-12-22 y como práctica; están resueltos en la guía `07`.

### 2026-11-26 · Segundo parcial K1001 (hoja en blanco)

- **P1)** ¿Qué tamaño en bits tienen los registros de segmento en modo real y qué tamaño en modo protegido? → #Registros #ModosProcesador
- **P2)** ¿Se atiende una interrupción no enmascarable (NMI) si el flag IF es cero? Justifique → #Interrupciones
- **P3)** ¿Qué operación realiza la instrucción `PUSH` y cuándo actualiza el SP, antes o después del PUSH? → #Pila
- **P4)** ¿Dónde está ubicada la MMU y qué unidades la componen? → #Segmentacion #Paginacion
- **P5)** Si el código de una aplicación ocupa 26000 bytes, sus datos 10000 bytes y la pila 2400 bytes y se gestiona la memoria en forma paginada con páginas de 4 KB, ¿cuántas páginas utiliza de memoria? → #Paginacion
- **P6)** Si la CPU pide un dato de una página que no se encuentra en memoria, ¿qué tipo de interrupción se produce? → #Excepciones #Paginacion
- **P7)** ¿Un hilo/thread puede pertenecer a varios procesos? Justifique → #Paralelismo
- **P8)** Se accede a una instrucción a través de la dirección virtual segmentada `0056:0000DFBA`. Indique a qué tabla de descriptores se accede y cuál es el índice → #Segmentacion
- **P9)** ¿Qué problema presenta la topología de conexión del tipo bus con respecto a la de punto a punto? → #ES
- **P10)** Para solucionar los problemas de saltos en la técnica de pipeline se usa predicción. ¿Qué diferencia hay entre predicción estática y predicción dinámica? → #Pipeline
- **P11–P13)** Estado inicial `AX=FFFF BX=00F0 CX=000A DX=0000 BP=0000 SI=0000 DI=0000 DS=1000 ES=0900 SP=FFFE CS=0500 SS=0700 IP=0100`; código `0500:0100 MOV AX,0004` / `0500:0102 MOV BX,0002` / `0500:0104 ADD AX,BX` / `0500:0106 SHR AX,2`. P11) dirección física de la 1ra instrucción; P12) modo de direccionamiento de la tercera instrucción; P13) ¿qué valor queda en AX y en BX? → #DirFisicaModoReal #ModoDireccionamiento #Assembler #Rotaciones
- **P14)** ¿Para qué se utiliza el bit G de los atributos de un descriptor de segmento? → #Segmentacion
- **P15)** Se tiene un sistema de memoria caché de correspondencia directa de 1 MB, una memoria principal de 8 GB y el bloque es de 32 bytes. Indique cuántos bits identifican la etiqueta y cuántos bits tiene la dirección física → #Cache #DimMemoria
- **P16)** ¿Qué función cumple la DMA? → #ES

Grilla: 16→10, 15→9, 14–13→8, 12→7, 11–10–9→6, 8→5, 7–6→4, 5–4→3, 3–2→2, 1→1.

### 2026-12-01 · Recuperatorio del segundo parcial K1001 (foto de una hoja corregida, nota 6)

- **P1)** Clasificación de las arquitecturas de computadoras según la taxonomía de Flynn (alumno: en blanco, mal) → #Paralelismo
- **P2)** Si se tiene un bus de direcciones de 36 bits, ¿cuál es el tamaño máximo de memoria física que se puede direccionar? (r. alumno, bien: `2³⁶` posiciones) → #DimMemoria
- **P3)** Indique en hexadecimal la dirección inicial y final de la memoria del punto anterior (r. alumno, bien: `000000000h` a `FFFFFFFFFh`) → #DimMemoria
- **P4)** Mencione los 3 componentes de un sistema de memoria caché (r. alumno, **mal**: "etiqueta / línea / palabra") → #Cache
- **P5)** Mencione un protocolo de coherencia de caché cuando trabajamos con más de un núcleo (r. alumno, bien: MESI) → #Cache #Paralelismo
- **P6)** ¿Cómo se denomina el módulo que recibe los IRQ de los dispositivos de entrada y decide cuál enviarle al procesador para pedir la interrupción? (r. alumno, bien: el PIC) → #Interrupciones
- **P7)** Si el procesador acepta el pedido de interrupción del punto anterior, ¿por dónde le llega la identificación del tipo de interrupción? (r. alumno, **mal**: "de la tabla de vectores de interrupción") → #Interrupciones
- **P8)** ¿Cuál es el modo de direccionamiento de la instrucción `MOV CX,0005`? (r. alumno, bien: inmediato) → #ModoDireccionamiento
- **P9)** ¿Qué característica presentan los procesadores llamados superescalares? (r. alumno, **mal**, 0: "su ejecución es dinámica y el procesador decide qué instrucciones pasan; su hardware es más complejo") → #Paralelismo #Pipeline
- **P10)** Se accede a una instrucción cuya dirección física es `A002E7C0`. Si la dirección segmentada virtual es `A003:0001D6B0`, indicar el valor del campo base del descriptor de segmento, sabiendo que trabaja en modo segmentado puro (r. alumno, bien: `A0011110h`) → #Segmentacion
- **P11)** Para el ejercicio anterior, indicar en qué tabla se encuentra el descriptor de segmento y su justificación (r. alumno, bien: TI = 0, GDT) → #Segmentacion
- **P12)** Para el ejercicio 10, si ahora se activa la unidad de paginación con páginas de 4 KB y la página está presente en memoria, ¿cuál será la dirección física si el campo base del descriptor de la tabla de páginas es igual a `C800F`? (alumno: en blanco, mal) → #Paginacion
- **P13)** Se dispone de una memoria principal de 8 GB direccionada al byte. Si la memoria caché tiene 1 K líneas, que contiene bloques de 64 bytes y está organizada como correspondencia directa, indique el nombre de los campos y la cantidad de bits de los campos en los que dividimos la dirección física (r. alumno, bien: etiqueta / línea / palabra, 17 / 10 / 6) → #Cache
- **P14)** Para el ejercicio anterior, indique la capacidad de la memoria caché (r. alumno, bien: 64 KB) → #Cache
- **P15)** `CS=B500 DS=A000 SS=073F IP=0200 SP=FA00 AX=000A BX=BCDE`; la siguiente instrucción a ejecutar es `ADD [BX],AX`. Indicar la dirección física a partir de donde se guarda el dato y cuántos bytes ocupa (r. alumno, **mal** ≈: `C0CDEh`, 2 bytes) → #DirFisicaModoReal
- **P16)** En modo real, ¿cómo se activa la unidad de paginación? Justifique (r. alumno, bien: no se puede en modo real; el bit PE activa el modo protegido y PG la paginación, en CR0) → #ModosProcesador #Paginacion

---

## Fuera de dataset

- Ninguno. Los 32 archivos recibidos el 2026-12-10 son finales de ADC o resoluciones de esos finales.
- **No versionados** (quedan solo en el disco, ver `.gitignore` de esta carpeta): `2022-05_Final.jpg`, `2022-05_Final-resuelto.jpg` y `2025-07-29_Final-resolucion-2.png`, porque muestran el nombre manuscrito de quien rindió y el repo es público.

---

*Generado el 2026-12-10 desde 32 archivos (fotos, capturas y un PDF) más dos finales en texto y una captura de chat pegados por el usuario. Los finales marcados (memoria) son reconstrucciones de alumnos: sirven para frecuencias y familias de ejercicios, no como enunciado literal.*
