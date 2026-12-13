"""Plantilla HTML común de los documentos (se imprimen a PDF con Chromium)."""
import re
from html import escape
from pathlib import Path
from datos import AUTORA, CARRERA, SEMESTRE, INSTITUTO, FECHA, PROYECTO, NUM_CONTROL, MATERIA, DOCENTE, HORARIO

RAIZ = Path(__file__).resolve().parents[2]

CSS = """
@page { size: Letter; margin: 2.2cm 2cm 2.2cm 2cm; }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', 'Noto Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1d2826; margin: 0; }
h1 { font-size: 20pt; color: #134239; margin: 0 0 6pt; }
h2 { font-size: 14.5pt; color: #134239; border-bottom: 2px solid #1b5e52; padding-bottom: 3pt; margin: 20pt 0 8pt; break-after: avoid; }
h3 { font-size: 11.5pt; color: #1b5e52; margin: 14pt 0 5pt; break-after: avoid; }
p { margin: 0 0 7pt; text-align: justify; }
ul, ol { margin: 0 0 8pt; padding-left: 18pt; }
li { margin-bottom: 2pt; }
table { width: 100%; table-layout: fixed; border-collapse: collapse; margin: 4pt 0 10pt; font-size: 9pt; break-inside: auto; }
tr { break-inside: avoid; }
th { background: #1b5e52; color: #fff; text-align: left; padding: 4pt 6pt; font-weight: 600; }
td { border-bottom: 1px solid #d5dbd8; padding: 4pt 6pt; vertical-align: top; overflow-wrap: break-word; }
tbody tr:nth-child(even) td { background: #f5f8f7; }
code, .mono { font-family: 'DejaVu Sans Mono', Consolas, monospace; font-size: 8.6pt; }
pre { font-family: 'DejaVu Sans Mono', Consolas, monospace; font-size: 8pt; background: #f3f5f4; border: 1px solid #d5dbd8; border-left: 3px solid #1b5e52; padding: 7pt 9pt; white-space: pre-wrap; word-break: break-word; margin: 4pt 0 10pt; line-height: 1.35; }
figure { margin: 8pt 0 12pt; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; border: 1px solid #d5dbd8; border-radius: 4px; }
figure.sin-borde img { border: 0; }
figcaption { font-size: 8.8pt; color: #4f5d5a; margin-top: 4pt; font-style: italic; }
.portada { height: 8.5in; display: flex; flex-direction: column; justify-content: space-between; text-align: center; break-after: page; }
.portada .inst { font-size: 13pt; font-weight: 600; color: #134239; line-height: 1.4; }
.portada .titulo { font-size: 26pt; font-weight: 700; color: #1b5e52; margin: 0; }
.portada .doc { font-size: 16pt; color: #c25e12; font-weight: 600; margin-top: 8pt; }
.portada .datos { font-size: 11pt; line-height: 1.8; }
.portada .franja { height: 6px; background: linear-gradient(90deg, #1b5e52 0 70%, #f2a65a 70% 100%); border-radius: 3px; }
.indice { break-after: page; }
.indice ol { font-size: 11pt; line-height: 1.9; list-style: none; padding-left: 0; }
.nota { background: #fff3d6; border-left: 4px solid #b58a2a; padding: 7pt 10pt; margin: 6pt 0 10pt; font-size: 9.5pt; break-inside: avoid; }
.ok { background: #e4f1e5; border-left: 4px solid #2e6b34; padding: 7pt 10pt; margin: 6pt 0 10pt; font-size: 9.5pt; break-inside: avoid; }
.chico { font-size: 8.8pt; }
table.compacta { font-size: 7.8pt; } table.compacta th { padding: 3pt 3pt; font-size: 7.6pt; } table.compacta td { padding: 3pt 3pt; white-space: nowrap; } table.compacta td:first-child { white-space: normal; } table.compacta code { font-size: 7.4pt; }
.salto { break-before: page; }
.dos-col { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; }
.etq { display: inline-block; padding: 0 6pt; border-radius: 9pt; font-size: 8pt; font-weight: 600; }
.alta { background: #fbe6e4; color: #a8261d; } .media { background: #fff3d6; color: #7a5200; } .baja { background: #e5eef9; color: #1f4f86; }
"""


HORIZONTAL = "@page { size: Letter landscape; } .portada { height: 5.6in; }"


def portada(nombre_doc, numero):
    return f"""
<section class="portada">
  <div><div class="franja"></div><p class="inst" style="text-align:center;margin-top:18pt">TECNOLÓGICO NACIONAL DE MÉXICO<br>{INSTITUTO.upper()}</p></div>
  <div>
    <p class="titulo" style="text-align:center">{PROYECTO.upper()}</p>
    <p class="doc" style="text-align:center">Entregable {numero}. {escape(nombre_doc)}</p>
  </div>
  <div class="datos">
    <div><strong>Materia:</strong> {MATERIA} · <strong>Horario:</strong> {HORARIO}</div>
    <div><strong>Docente:</strong> {DOCENTE}</div>
    <div><strong>Presenta:</strong> {AUTORA} · <strong>No. de control:</strong> {NUM_CONTROL}</div>
    <div><strong>Carrera:</strong> {CARRERA} · <strong>Semestre:</strong> {SEMESTRE}</div>
    <div><strong>Tipo de proyecto:</strong> Individual</div>
    <div><strong>Fecha:</strong> {FECHA}</div>
  </div>
  <div class="franja"></div>
</section>"""


def indice(cuerpo):
    titulos = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', cuerpo)
    items = "".join(f"<li>{t}</li>" for _, t in titulos)
    return f'<section class="indice"><h1>Contenido</h1><ol>{items}</ol></section>'


def numerar(cuerpo):
    """Numera los h2 (1., 2., …) y les pone id."""
    n = 0

    def rep(m):
        nonlocal n
        n += 1
        return f'<h2 id="s{n}">{n}. {m.group(1)}</h2>'
    return re.sub(r"<h2>(.*?)</h2>", rep, cuerpo)


def documento(nombre_doc, numero, cuerpo, con_indice=True, horizontal=False):
    cuerpo = numerar(cuerpo)
    return f"""<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><title>{escape(nombre_doc)}</title>
<style>{CSS}{HORIZONTAL if horizontal else ""}</style></head><body>{portada(nombre_doc, numero)}{indice(cuerpo) if con_indice else ''}{cuerpo}</body></html>"""


def tabla(encabezados, filas, anchos=None, clase=""):
    col = "".join(f'<col style="width:{a}">' for a in anchos) if anchos else ""
    th = "".join(f"<th>{h}</th>" for h in encabezados)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<table class="{clase}"><colgroup>{col}</colgroup><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def figura(ruta_rel, pie, ancho="100%", sin_borde=False):
    src = (RAIZ / ruta_rel).as_uri()
    return f'<figure class="{"sin-borde" if sin_borde else ""}"><img src="{src}" style="width:{ancho}"><figcaption>{pie}</figcaption></figure>'


def e(t):
    return escape(t)
