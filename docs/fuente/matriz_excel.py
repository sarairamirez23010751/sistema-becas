"""Genera docs/entregables/10_Matriz_de_trazabilidad.xlsx a partir de datos.py."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from datos import RF, PENDIENTES, RN, RNF, PROYECTO, AUTORA

SALIDA = Path(__file__).resolve().parents[1] / "entregables" / "10_Matriz_de_trazabilidad.xlsx"
VERDE = "1B5E52"
borde = Border(*(Side(style="thin", color="D5DBD8"),) * 4)


def hoja(ws, titulo, encabezados, filas, anchos, nombre_tabla):
    ws["A1"] = titulo
    ws["A1"].font = Font(bold=True, size=14, color=VERDE)
    ws["A2"] = f"{PROYECTO} · {AUTORA}"
    ws["A2"].font = Font(italic=True, color="4F5D5A")
    ws.append([])
    ws.append(encabezados)
    for f in filas:
        ws.append(list(f))
    fin = 4 + len(filas)
    for c, ancho in enumerate(anchos, 1):
        ws.column_dimensions[chr(64 + c)].width = ancho
    for fila in ws.iter_rows(min_row=4, max_row=fin):
        for celda in fila:
            celda.alignment = Alignment(wrap_text=True, vertical="top")
            celda.border = borde
    for celda in ws[4]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor=VERDE)
    t = Table(displayName=nombre_tabla, ref=f"A4:{chr(64 + len(encabezados))}{fin}")
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=True)
    ws.add_table(t)
    ws.freeze_panes = "B5"


wb = Workbook()
ws = wb.active
ws.title = "Matriz"
hoja(ws, "Matriz de trazabilidad de requerimientos",
     ["ID", "Requerimiento", "Descripción", "Funcionalidad implementada", "Componente React", "Endpoint Spring Boot", "Tabla PostgreSQL", "Prueba realizada", "Resultado obtenido"],
     [(r[0], r[1], r[2], "Sí", r[4], r[5], r[6], r[7], r[8]) for r in RF],
     [8, 24, 48, 12, 28, 40, 28, 46, 14], "Matriz")
ws2 = wb.create_sheet("Pendientes")
hoja(ws2, "Requerimientos pendientes (no implementados)", ["ID", "Requerimiento", "Prioridad", "Situación"], PENDIENTES, [8, 50, 12, 80], "Pendientes")
ws3 = wb.create_sheet("Reglas de negocio")
hoja(ws3, "Reglas de negocio", ["ID", "Regla"], RN, [8, 130], "Reglas")
ws4 = wb.create_sheet("No funcionales")
hoja(ws4, "Requerimientos no funcionales", ["ID", "Atributo", "Requerimiento"], RNF, [9, 18, 120], "NoFuncionales")
SALIDA.parent.mkdir(exist_ok=True)
wb.save(SALIDA)
print("Excel:", SALIDA.name)
