# Sistema de estudio universitario

Este repo es el **sistema de estudio multi-materia** de Lucho. Nació para Análisis
Matemático II (AM2) y está generalizado para cualquier materia de la facultad. El
objetivo siempre es el mismo: **preparar y aprobar parciales y finales** con el menor
desperdicio de tiempo posible.

## La metodología (el porqué de todo)

El sistema tiene 3 capas, en este orden:

1. **Ingesta** — convertir el material crudo (videos de YouTube, PDFs de cátedra,
   libros, fotos de apuntes) en **apuntes Markdown normalizados**: teoría visible,
   ejercicios resueltos en bloques `<details>` desplegables, todo en LaTeX, con
   índice navegable (timestamps para videos, páginas para documentos).
2. **Dataset de exámenes** — los exámenes reales (PDFs/fotos, muchas veces sin capa
   de texto) se transcriben UNA vez a un `INDICE.md` curado con tags por tema.
   Después todo análisis se hace grepeando el índice, **nunca re-leyendo las
   imágenes**.
3. **Estrategia** — cruzar la frecuencia histórica de temas (capa 2) contra la
   cobertura de los apuntes (capa 1) para decidir **qué dominar, qué leer por
   arriba y qué saltear**, armar el plan de días, el banco de problemas tipo y el
   checklist teórico. De acá salen también los simulacros, las flashcards y el plan
   recalculable.

**Regla de oro:** la estrategia se construye con evidencia (frecuencias reales de
los exámenes), no con intuición. Y los apuntes se construyen SOLO con lo que dice la
fuente (transcripción/PDF), sin inventar contenido.

Además de las 3 capas por materia, hay una capa transversal de **carrera**
(`carrera/` + `tools/planificador/`): proyecta hacia adelante qué finales rendir
y cuándo, la cursada futura cuatrimestre a cuatrimestre y la fecha estimada de
graduación. Las capas 1-3 resuelven CÓMO preparar un examen; la capa carrera
decide QUÉ examen conviene preparar y CUÁNDO. Ver `carrera/CARRERA.md`.

## Estructura de directorios

```
CLAUDE.md                  ← este archivo
README.md                  ← walkthrough para el usuario (humanos)
tools/                     ← scripts Python compartidos (ver "Herramientas")
plantillas/                ← plantillas para materias/evaluaciones nuevas
venv/                      ← entorno Python (usar venv/bin/python)
carrera/                   ← capa de carrera: proyección de finales y cursada
  CARRERA.md               ← esquema de datos + reglas del planificador. LEERLO PRIMERO.
  datos/                   ← inputs editables: estado, correlativas, calendario,
  │                          objetivos, config, plan-manual (pins del tablero)
  plan-carrera.md          ← plan generado (regenerable con /carrera)
  exports/                 ← regenerables: tablero.html (editor arrastrable) +
                             plan-carrera.{json,html,ics}
materias/
  <slug-materia>/          ← p. ej. analisis-matematico-2/
    MATERIA.md             ← config de la materia: evaluaciones, fechas, estructura
    │                        del examen, fuentes, leyenda de tags. LEERLO PRIMERO.
    fuentes/               ← material crudo: PDFs de cátedra, libros, fotos
    <slug-evaluacion>/     ← p. ej. segundo-parcial/, final/
      apuntes/
        md/                ← apuntes fuente (NN-slug.md) — la verdad canónica
        html/              ← export con KaTeX (regenerable)
        pdf/               ← export para iPad/compartir (regenerable)
        transcripts/       ← JSON de transcripciones cacheadas
      examenes/            ← exámenes reales (AAAA-MM-DD_Parcial.pdf|png|jpg)
        INDICE.md          ← transcripción curada + tags (capa 2)
      simulacros/          ← exámenes simulados generados
      repaso/              ← material de repaso final: flashcards.md (+ .tsv), machete.md
      exports/             ← renders regenerables (html/pdf) de los docs de la evaluación
      estrategia.md        ← análisis frecuencias + brechas + banco + checklist
      que-saltear.md       ← poda sección por sección de cada apunte
      plan.md              ← plan de días recalculable
      registro.md          ← registro de práctica y errores
```

## Skills disponibles

| Skill | Qué hace |
|---|---|
| `/nueva-materia` | Scaffolding de una materia nueva (carpetas + MATERIA.md desde plantilla). |
| `/apunte` | Video de YouTube → apunte md (+html/pdf). |
| `/apuntes-batch` | Muchos videos → un apunte por video, un subagente por video. |
| `/apunte-doc` | PDF / diapositivas / capítulo de libro / fotos → apunte md. |
| `/guia` | Guía "desde cero" de un tema: explicación paso a paso + ítems reales de parcial, desde las fuentes que la materia declara en la tabla "Fuentes del aula por tema" de `MATERIA.md`. |
| `/indexar-examenes` | Exámenes nuevos (PDF/foto) → entradas en `examenes/INDICE.md` con tags. |
| `/estrategia` | Genera/actualiza `estrategia.md` (frecuencias, brechas, banco, checklist). |
| `/que-saltear` | Genera/actualiza `que-saltear.md` (poda 🗑️/📖/✅ por apunte). |
| `/plan` | Recalcula `plan.md` según días restantes, avance y registro de errores. |
| `/simulacro` | Genera un examen simulado nuevo respetando estructura y frecuencias. |
| `/flashcards` | Genera `repaso/flashcards.md` + `flashcards-anki.tsv` desde el checklist teórico. |
| `/machete` | Genera/itera `repaso/machete.md` (recetas por ejercicio, tablas modelo, frases a escribir) + `exports/machete.html`; `--pdf` solo a pedido. |
| `/registrar` | Anota una sesión de práctica/errores en `registro.md` y actualiza su tablero. |
| `/carrera` | Planificador de carrera: finales por mesa, prioridades, cursada futura, graduación, objetivos, promociones e intentos. Regenera `carrera/plan-carrera.md` + exports (incluido el tablero arrastrable). |

**Flujo típico de una evaluación nueva:** `/apuntes-batch` (o `/apunte-doc`) →
`/indexar-examenes` → `/guia` por tema (si se estudia desde cero) → `/estrategia` → `/que-saltear` → `/plan` → estudiar +
`/registrar` → `/flashcards` para la teoría → `/machete` + `/simulacro` en los últimos
días → `/plan` de nuevo cuando cambia el panorama.

**Flujo de carrera:** editar `carrera/datos/` cuando cambia algo (aprobaste o
desaprobaste un final, arrancó un cuatrimestre, apareció una fecha) → `/carrera`
para regenerar el plan → para decidir a mano qué rendir/cursar y cuándo, abrir
`carrera/exports/tablero.html` (arrastrable), exportar `plan-manual.json` a
`carrera/datos/` y volver a correr `/carrera` (el motor respeta lo fijado) →
para cada final del horizonte, bajar al circuito por materia (`/estrategia` →
`/plan` en `materias/<slug>/`).

## Resolución de contexto (materia/evaluación)

Todas las skills aceptan la ruta `materias/<materia>/<evaluacion>` explícita, pero si
el usuario no la da:

1. Materia: la única con `estado: cursando` en su `MATERIA.md`. Si hay varias, preguntar.
2. Evaluación: la próxima por fecha (según la tabla de evaluaciones de `MATERIA.md`).
3. Ante ambigüedad real, preguntar. Nunca adivinar en silencio.

## Convenciones (obligatorias)

- **Idioma:** todo en español rioplatense (voseo), igual que el material existente.
- **Apuntes:** archivo `NN-slug.md` (NN = orden cronológico de la clase). Encabezado
  exacto: `# {título}` + `> Fuente: {url|archivo}` + `---`. Teoría en secciones `##`
  visibles; CADA ejercicio en `<details>` con su resolución en otro `<details>`
  anidado; pasos como `**Paso N:**`; fórmulas en bloque `$$…$$` en líneas propias,
  SIN sangría, con línea en blanco antes y después (si se indentan no renderizan);
  dentro de `<summary>` los enlaces van en HTML (`<a href>`), nunca Markdown.
- **No inventar:** los apuntes salen ÚNICAMENTE de la fuente. Timestamps solo de los
  marcadores reales `[mm:ss|Ns]`. Lo confuso se marca `[poco claro en la
  transcripción]`; lo que quedó en el pizarrón, `[paso en el pizarrón, ver video]`.
- **Exámenes:** archivos `AAAA-MM-DD_Parcial.<ext>` (o `sin-fecha_...` si no se sabe).
  El `INDICE.md` es la única representación textual: cada problema es una línea
  `- **Pn)** enunciado → #Tag #Tag`, teóricos `**T1)/T2)**`, tags en `#CamelCase`
  según la leyenda de `MATERIA.md`. Mantiene índice inverso tema→fechas, problemas
  reciclados y equivalencias entre exámenes (mismo examen ≠ practicar dos veces).
- **No re-leer exámenes:** para análisis usar SIEMPRE `INDICE.md` (grep). Las
  imágenes/PDFs de `examenes/` solo se leen con visión al indexarlos por primera vez.
- **Renders:** los `.md` son la verdad canónica. Todo html/pdf de los documentos de la
  evaluación (machete, flashcards…) va a `<eval>/exports/` (regenerable, no editar a
  mano); los apuntes usan sus subcarpetas `apuntes/html/` y `apuntes/pdf/`.
- **HTML por defecto, PDF solo a pedido:** todo documento de estudio se exporta a HTML
  (`md_to_html.py` sin `--pdf`) en la misma corrida que lo genera o lo retoca, y al usuario se
  le pasa el link al `.html` (su visor de `.md` no renderiza LaTeX). El PDF se genera
  únicamente cuando lo pide. El HTML sale siempre en **tema claro**.
- **Fechas:** siempre absolutas (AAAA-MM-DD). Los documentos generados llevan al pie
  la fecha de generación y sus fuentes.
- **Prioridades:** la escala compartida es 🔴 dominar / 🟠 alta / 🟡 media / ⚪ baja-
  descartable (estrategia) y 🗑️ saltear / 📖 por arriba / ✅ núcleo (poda).

## Herramientas técnicas (`tools/`)

- `dump_transcript.py <url>` — baja la transcripción de YouTube con marcadores
  `[mm:ss|Ns]` y devuelve JSON (`video_id`, `title`, `url`, `suggested_path`,
  `contents`). Correr con `venv/bin/python`.
- `md_to_html.py <ruta.md>` — export a HTML con KaTeX; `--pdf` genera PDF con Chrome
  headless (para iPad los `<details>` salen expandidos). `--out-dir` para elegir carpeta.
  `--solo-enunciados` quita todos los `<details>` y agrega el sufijo `-enunciados`
  (simulacro para rendir sin las correcciones a la vista).
  En el PDF (A4) las fórmulas, tablas y figuras que no entran en el ancho se achican solas
  (zoom medido con las fuentes de KaTeX ya cargadas), así que nunca salen cortadas.
- `md_to_reloj.py <machete-reloj.md> --out-dir <eval>/exports/reloj` — cada `## ` de un .md de texto
  plano pasa a ser un PNG del tamaño del Apple Watch (fondo negro, letra que se ajusta sola), para
  un álbum de Fotos sincronizado con el reloj. `--ancho/--alto` para otros modelos.
- `transcribe_local.py <video.mp4>` — transcribe un video/audio LOCAL (SharePoint, Zoom, mp4 descargado) con Whisper en la Mac (`mlx-whisper`, large-v3-turbo; ~30× tiempo real) y emite el mismo JSON que `dump_transcript.py`, con marcadores `[mm:ss|Ns]` sin links. `--out <ruta.json> --title … --prompt "vocabulario de la materia"`. Los mp4 no se versionan (`.gitignore`).
- `ajuste_mc.py <datos.csv>` — ajuste por mínimos cuadrados con desarrollo paso a paso
  (cambio de variables, tabla de sumatorias, sistema de ecuaciones normales, solución,
  función aproximante, residuos y error cuadrático) para recta, parábola, cúbica,
  exponencial, potencial, logarítmico, recíproco, hiperbólico y saturación. `--modelos`,
  `--x0` (valor a estimar), `--out-dir`. Genera `reporte.md` (LaTeX), `resultados.json` y
  gráficos PNG (matplotlib). Pensado para el TP de Análisis Numérico.
- `fetch_transcripts.py` — descarga masiva de transcripciones desde IP residencial
  cuando YouTube bloquea (editar su lista `REMAINING`).
- `extract_notes.py` — LEGACY: el pipeline original con Gemini. Ya no se usa (Claude
  genera los apuntes), pero conserva los prompts originales de referencia.
- `planificador/` — motor del plan de carrera (Python puro, sin dependencias):
  grafo de correlativas, plan de finales, scoring, proyección multi-año, objetivos,
  promociones/intentos, pins del tablero y salidas (tablero arrastrable + md/json/
  html/ics). CLI: `venv/bin/python -m tools.planificador.cli`.
  Tests: `venv/bin/python -m unittest discover -s tools/planificador/tests -t .`
  (fixtures congeladas en `tests/fixtures/`, no dependen de `carrera/datos/`).
- **Verificar un HTML:** la vista previa de archivos locales no ejecuta KaTeX, así que el
  render se comprueba con Chrome headless (`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  --headless --dump-dom --virtual-time-budget=8000 file://…`) y contando en el DOM los
  `katex-error` (tiene que dar 0) y los `$` sueltos fuera de las fórmulas.
- **Rate-limit de YouTube:** bajar transcripciones de a una, con pausa. Si aparece
  `IpBlocked`/`RequestBlocked` en IP de nube, usar `fetch_transcripts.py` en la Mac.

## Material del aula virtual (MCP `utn`)

El aula de la facultad se lee con el MCP `utn`; no hace falta que el usuario baje nada a mano.

1. **Ver qué hay:** `aula_list_courses` → `aula_open` del curso (secciones, PDFs, links a
   grabaciones y a OneNote).
2. **Curar antes de bajar:** cada materia es distinta y no todos los PDF sirven. Proponer por
   tema qué se usa y qué se descarta, esperar el visto bueno del usuario y dejarlo escrito en
   la tabla **"Fuentes del aula por tema"** de `MATERIA.md`. Las skills leen esa tabla, nunca
   "todo el aula".
3. **Bajar** a `materias/<slug>/fuentes/clases/<tema>/`:
   - PDF del aula: `aula_download_file` (uno) o `aula_study_pack` (varios unidos; separar con
     pymupdf). `aula_read_file` para leer sin guardar.
   - Links públicos de Drive: `curl`.
   - Lo que pide sesión institucional (grabaciones en SharePoint/Stream, OneNote, Drive
     privado): desde el Chrome del usuario, con la cuenta del dominio de la facultad. Si la
     descarga está bloqueada, anotarlo en la tabla y cubrir el tema con el resto.
4. **Videos:** `tools/transcribe_local.py <video.mp4> --out <eval>/apuntes/transcripts/NN-….json`
   (los mp4 no se versionan). Del video sale sobre todo lo que el profesor **dice** (qué toma,
   cómo corrige, errores típicos); las cuentas salen de los PDF y OneNote.
5. **Generar:** `/guia` por tema (explicación + ítems reales de parcial) o `/apunte-doc` para un
   documento suelto.

Las herramientas del MCP que **escriben** en el aula (entregar tareas, postear en foros, enviar
mensajes) no se usan salvo pedido explícito del usuario.

## Reglas para Claude en este repo

1. Antes de trabajar sobre una materia, leer su `MATERIA.md` y, si existe, la
   `estrategia.md` de la evaluación activa.
2. No gastar contexto leyendo PDFs/JPGs de `examenes/` salvo indexación explícita.
3. Los archivos generados (estrategia, plan, simulacros…) se REGENERAN: no editar a
   mano salvo pedido puntual; regenerar con la skill correspondiente.
4. Ante un examen nuevo que el usuario traiga: primero `/indexar-examenes`, después
   regenerar estrategia/plan si cambia el patrón.
5. Commitear con mensajes en español describiendo el material agregado (ver "Git").

## Git: se trabaja directo sobre `main`

Regla acordada con Lucho el 2026-11-10, después de perder de vista el 2P de AG por
tenerlo en otra rama mientras se trabajaba en la de AN.

- **Todo va a `main`.** No crear una rama por materia, evaluación o TP: cada materia
  vive en su carpeta y no se pisan, así que las ramas solo agregan cambios de rama,
  trabajo "invisible" y commits duplicados. Si al arrancar la sesión el repo está en
  otra rama, avisar a Lucho antes de commitear ahí.
- **Mensaje con prefijo de materia y evaluación:** `AG 2P: …`, `AN TP mínimos
  cuadrados: …`, `AM2 final: …`, `Carrera: …`. Con eso el historial se filtra por
  materia (`git log --oneline -- materias/<slug>`), sin ramas.
- **Commitear solo los archivos de la tarea** (`git add materias/<slug>/…` o rutas
  puntuales, nunca `git add -A`/`git commit -a` a ciegas): puede haber otra sesión de
  Claude trabajando en otra materia sobre el mismo checkout, y sus cambios sin
  commitear no son tuyos.
- **Pushear al terminar** cada tarea (`git push origin main`): GitHub es el backup y
  así el repo está al día en cualquier compu.
- **Excepciones (rama + merge a `main` al terminar):** cambios en herramientas
  compartidas que pueden romper los exports o el plan de todas las materias
  (`tools/md_to_html.py`, `tools/planificador/`, `plantillas/`, skills de `.claude/`),
  o algo experimental que capaz se tira. Al terminar: mergear, pushear y borrar la rama.
