#!/usr/bin/env python3
"""Machete para el reloj: cada sección `## ` de un .md pasa a ser una imagen PNG del
tamaño de la pantalla de un Apple Watch (fondo negro, letra grande), para ponerlas en
un álbum de Fotos sincronizado con el reloj.

Uso:
    venv/bin/python tools/md_to_reloj.py <machete-reloj.md> --out-dir <eval>/exports/reloj
    [--ancho 396 --alto 484]   # 45 mm; 41 mm: 352x430; Ultra: 410x502

El .md es texto plano (sin LaTeX): una línea por renglón, `código` y **negrita**.
Lo que está antes del primer `## ` se ignora. La letra se achica sola hasta que entra.
"""
import argparse
import html
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PLANTILLA = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#000;width:{w}px;height:{h}px;overflow:hidden}}
#c{{box-sizing:border-box;width:{w}px;padding:26px 24px 18px;color:#d6d6d6;
font-family:-apple-system,"SF Pro Text","Helvetica Neue",sans-serif;font-size:30px;line-height:1.22}}
h1{{font-size:.72em;margin:0 0 .45em;color:#6f9fd8;font-weight:600;text-align:center;
letter-spacing:.02em;text-transform:uppercase}}
p{{margin:0 0 .28em}}
code{{font-family:"SF Mono",Menlo,monospace;font-size:.92em;color:#e8c77a}}
b{{color:#fff}}
</style></head><body><div id="c"><h1>{titulo}</h1>{cuerpo}</div><script>
const c=document.getElementById('c');let s=30;
while(c.scrollHeight>{h}&&s>13){{s-=0.5;c.style.fontSize=s+'px';}}
</script></body></html>"""


def linea_html(txt: str) -> str:
    t = html.escape(txt, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    return f"<p>{t}</p>"


def slug(txt: str) -> str:
    t = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--ancho", type=int, default=396)
    ap.add_argument("--alto", type=int, default=484)
    a = ap.parse_args()

    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for viejo in out.glob("*.png"):
        viejo.unlink()

    pantallas, actual = [], None
    for ln in Path(a.md).read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            actual = (ln[3:].strip(), [])
            pantallas.append(actual)
        elif actual is not None and ln.strip():
            actual[1].append(ln.strip())

    with tempfile.TemporaryDirectory() as tmp:
        for i, (titulo, lineas) in enumerate(pantallas, 1):
            src = Path(tmp) / f"{i}.html"
            src.write_text(PLANTILLA.format(w=a.ancho, h=a.alto, titulo=html.escape(titulo),
                                            cuerpo="".join(map(linea_html, lineas))), encoding="utf-8")
            png = out / f"{i:02d}-{slug(titulo)}.png"
            subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=2", f"--window-size={a.ancho},{a.alto}",
                            "--virtual-time-budget=1500", f"--screenshot={png}", src.as_uri()],
                           check=True, capture_output=True)
            print("✓", png)
    print(f"{len(pantallas)} pantallas en {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
