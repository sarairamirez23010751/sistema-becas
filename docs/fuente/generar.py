"""Genera el HTML de cada entregable en docs/fuente/html/. Después: node a_pdf.mjs
Uso: python3 docs/fuente/generar.py [numeros...]
"""
import sys
from pathlib import Path
import doc_producto_tecnicos_flujo as d1
import doc_diseno_datos_ambitos as d2

SALIDA = Path(__file__).resolve().parent / "html"
SALIDA.mkdir(exist_ok=True)

DOCS = {
    1: ("01_Requisitos_del_producto", d1.requisitos_producto),
    2: ("02_Requisitos_tecnicos", d1.requisitos_tecnicos),
    3: ("03_Flujo_de_aplicacion", d1.flujo_aplicacion),
    4: ("04_Informe_de_diseno", d2.informe_diseno),
    5: ("05_Esquema_de_fondo_modelo_de_datos", d2.esquema_fondo),
    6: ("06_Analisis_seis_ambitos_y_evolucion", d2.ambitos),
}
try:
    import doc_pruebas as d3
    DOCS.update(d3.DOCS)
except ImportError:
    pass

if __name__ == "__main__":
    pedidos = [int(x) for x in sys.argv[1:]] or sorted(DOCS)
    for n in pedidos:
        nombre, fn = DOCS[n]
        (SALIDA / f"{nombre}.html").write_text(fn(), encoding="utf-8")
        print("HTML:", nombre)
