"""Lee los resultados de k6 (JSON de --summary-export y CSV de docker stats) y dibuja gráficas SVG."""
import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
EVID = RAIZ / "evidencias"
DIAG = RAIZ / "docs" / "diagramas"

NOMBRE_EP = {
    "convocatorias": "GET /api/convocatorias",
    "solicitudes": "GET /api/solicitudes",
    "login": "POST /api/auth/login",
}
COLOR_EP = {"convocatorias": "#1b5e52", "solicitudes": "#c25e12", "login": "#3b6ea8"}


def _cpu(archivo, contenedor):
    """Promedio y máximo de CPU (%) de un contenedor durante el escenario (100 % = 1 núcleo)."""
    if not archivo.exists():
        return None, None
    vals = []
    with open(archivo, newline="") as f:
        for fila in csv.reader(f):
            if len(fila) >= 3 and fila[1] == contenedor:
                try:
                    vals.append(float(fila[2].rstrip("%")))
                except ValueError:
                    pass
    vals = [v for v in vals if v > 0.5] or vals  # quita muestras de antes de que empiece la carga
    if not vals:
        return None, None
    return sum(vals) / len(vals), max(vals)


def escenario(carpeta, ep, vus):
    base = EVID / carpeta / f"{ep}-{vus}vu"
    j = base.with_suffix(".json")
    if not j.exists():
        return None
    m = json.load(open(j))["metrics"]
    d = m["http_req_duration"]
    fallidas = m["http_req_failed"]
    total = m["http_reqs"]["count"]
    rec = base.parent / f"{base.name}-recursos.csv"
    cpu1 = _cpu(rec, "becas-backend-1")
    cpu2 = _cpu(rec, "becas-backend-2")
    cpupg = _cpu(rec, "becas-postgres")
    return {
        "ep": ep, "vus": vus, "total": total, "rps": m["http_reqs"]["rate"],
        "avg": d["avg"], "med": d["med"], "p90": d["p(90)"], "p95": d["p(95)"], "max": d["max"],
        "err": 100 * fallidas["passes"] / total if total else 0.0,  # en k6, «passes» de http_req_failed = solicitudes fallidas
        "checks_ok": m.get("checks", {}).get("passes", 0), "checks_mal": m.get("checks", {}).get("fails", 0),
        "b1": m.get("instancia_backend_1", {}).get("count", 0), "b2": m.get("instancia_backend_2", {}).get("count", 0),
        "cpu1": cpu1, "cpu2": cpu2, "cpupg": cpupg,
    }


def serie(carpeta, eps, niveles):
    return {ep: [escenario(carpeta, ep, v) for v in niveles] for ep in eps}


def ms(x):
    return f"{x:,.1f} ms" if x < 1000 else f"{x / 1000:,.2f} s"


# ----------------------------------------------------------------------------- gráficas SVG
def barras(nombre, titulo, eje_y, grupos, series, valores, formato=lambda v: f"{v:,.0f}", ancho=760, alto=300):
    """Barras agrupadas. grupos: etiquetas del eje X; series: [(clave, etiqueta, color)]; valores[clave] = [v por grupo]."""
    izq, der, arr, aba = 64, 16, 40, 52
    w, h = ancho - izq - der, alto - arr - aba
    vmax = max((v for s in valores.values() for v in s if v is not None), default=1) or 1
    # escala «bonita»
    paso = 10 ** len(str(int(vmax))) / 10
    for f in (1, 2, 2.5, 5, 10):
        if vmax / (paso * f) <= 5:
            paso *= f
            break
    tope = paso * (int(vmax / paso) + 1)
    y = lambda v: arr + h - h * v / tope
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" font-family="Noto Sans, Arial, sans-serif" font-size="12">',
           f'<rect width="{ancho}" height="{alto}" fill="#fff"/>',
           f'<text x="{izq}" y="20" font-size="14" font-weight="700" fill="#134239">{titulo}</text>']
    t = 0
    while t <= tope + 1e-9:
        out.append(f'<line x1="{izq}" x2="{izq + w}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="#e3e8e6"/>')
        out.append(f'<text x="{izq - 6}" y="{y(t) + 4:.1f}" text-anchor="end" fill="#4f5d5a">{formato(t)}</text>')
        t += paso
    out.append(f'<text transform="translate(14 {arr + h / 2}) rotate(-90)" text-anchor="middle" fill="#4f5d5a">{eje_y}</text>')
    gw = w / len(grupos)
    bw = min(34, gw * 0.75 / len(series))
    for gi, g in enumerate(grupos):
        cx = izq + gw * gi + gw / 2
        out.append(f'<text x="{cx:.1f}" y="{arr + h + 18}" text-anchor="middle" fill="#1d2826">{g}</text>')
        for si, (clave, _, color) in enumerate(series):
            v = valores[clave][gi]
            if v is None:
                continue
            x = cx - bw * len(series) / 2 + si * bw
            out.append(f'<rect x="{x + 1:.1f}" y="{y(v):.1f}" width="{bw - 2:.1f}" height="{arr + h - y(v):.1f}" fill="{color}" rx="2"/>')
            out.append(f'<text x="{x + bw / 2:.1f}" y="{y(v) - 4:.1f}" text-anchor="middle" font-size="10" fill="#1d2826">{formato(v)}</text>')
    out.append(f'<line x1="{izq}" x2="{izq + w}" y1="{arr + h}" y2="{arr + h}" stroke="#4f5d5a"/>')
    lx = izq
    for clave, etiqueta, color in series:
        out.append(f'<rect x="{lx}" y="{alto - 18}" width="12" height="12" fill="{color}" rx="2"/>')
        out.append(f'<text x="{lx + 17}" y="{alto - 8}" fill="#1d2826">{etiqueta}</text>')
        lx += 30 + 7.2 * len(etiqueta)
    out.append("</svg>")
    DIAG.mkdir(parents=True, exist_ok=True)
    (DIAG / f"{nombre}.svg").write_text("\n".join(out), encoding="utf-8")
    return f"docs/diagramas/{nombre}.svg"
