"""Entregables 4 (informe de diseño), 5 (esquema de fondo) y 6 (seis ámbitos y evolución)."""
import re
from datos import *
from plantilla import documento, tabla, figura, e, RAIZ


# ---------------------------------------------------------------- contraste WCAG
def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def informe_diseno():
    colores = [
        ("Primario", "#1b5e52", "#ffffff", "Botones principales, encabezados de tabla, enlaces, foco de campos."),
        ("Primario oscuro", "#134239", "#ffffff", "Menú lateral, títulos de sección."),
        ("Primario claro", "#e3f0ec", "#134239", "Fondos de encabezados de tabla y elementos seleccionados."),
        ("Acento", "#c25e12", "#ffffff", "Uso no textual: borde de la tarjeta destacada del beneficio y detalles del logotipo (WCAG pide 3:1 para elementos gráficos)."),
        ("Fondo", "#f5f6f3", "#1d2826", "Fondo general de la aplicación."),
        ("Texto", "#1d2826", "#ffffff", "Texto principal (sobre blanco)."),
        ("Texto suave", "#4f5d5a", "#ffffff", "Subtítulos, ayudas, etiquetas secundarias (sobre blanco)."),
        ("Éxito", "#2e6b34", "#ffffff", "Botón «Aprobar», alertas e insignias de éxito."),
        ("Peligro", "#a8261d", "#ffffff", "Botones de eliminar/rechazar, errores de validación."),
        ("Aviso", "#7a5200", "#fff3d6", "Insignia «Pendiente» (texto sobre fondo amarillo claro)."),
        ("Información", "#1f4f86", "#e5eef9", "Insignia «Estudiante», alertas informativas."),
    ]
    filas = []
    for n, c1, c2, uso in colores:
        r = contraste(c1, c2)
        muestra = f'<span style="display:inline-block;width:48pt;height:16pt;background:{c1};border:1px solid #ccc;border-radius:3pt;vertical-align:middle"></span>'
        prueba = f'<span style="background:{c2 if c1 not in ("#e3f0ec","#f5f6f3") else c1};color:{c1 if c1 not in ("#e3f0ec","#f5f6f3") else c2};padding:1pt 5pt;border-radius:3pt;border:1px solid #ddd">Texto</span>'
        minimo = 3.0 if n == "Acento" else 4.5
        filas.append((muestra, f"<strong>{n}</strong><br><code>{c1}</code>", uso, f"{prueba} {r:.1f}:1 {'✔ AA' if r >= minimo else '✘'}" + (" (gráfico, mín. 3:1)" if minimo == 3.0 else "")))
    tam = [("Título de página (h1)", "1.75rem · 28 px", "700", "Encabezado de cada pantalla"), ("Título de sección (h2)", "1.25rem · 20 px", "700", "Tarjetas, modales"),
           ("Indicador numérico", "2.25rem · 36 px", "700", "Valores del panel de inicio"), ("Texto base", "1rem · 16 px", "400", "Párrafos, campos, botones"),
           ("Texto de tabla y ayudas", "0.875rem · 14 px", "400/600", "Celdas, etiquetas de campo, ayudas"), ("Notas e insignias", "0.8125rem · 13 px", "600", "Insignias de estado, pie de página")]
    iconos = [("Home", "Inicio"), ("GraduationCap", "Estudiantes"), ("Megaphone", "Convocatorias"), ("FileText", "Solicitudes"), ("Award", "Beneficiarios / beneficio vigente"),
              ("Users", "Usuarios, cupo"), ("Mail", "Mensajes"), ("UserCircle", "Mi perfil"), ("LogOut / LogIn", "Cerrar / iniciar sesión"), ("Plus", "Crear"),
              ("Pencil", "Editar"), ("Trash2", "Eliminar"), ("Check / X", "Aprobar / rechazar, cerrar modal"), ("Send", "Enviar solicitud o mensaje"),
              ("Eye", "Revisar"), ("UserMinus", "Dar de baja"), ("Search", "Buscar"), ("AlertCircle / CheckCircle2 / Info", "Alertas de error, éxito e información"),
              ("CalendarDays", "Periodo de la convocatoria"), ("Loader2", "Cargando"), ("Menu", "Abrir menú en celular")]
    cap = "evidencias/capturas/"
    c = f"""
<h2>Principios de diseño</h2>
<ul>
<li><strong>Claridad institucional:</strong> paleta sobria en verde azulado (confianza y salud) con un acento naranja que evoca el alimento.</li>
<li><strong>Una acción principal por pantalla:</strong> el botón primario es el único con relleno de color; las acciones secundarias son contorneadas y las destructivas, rojas y con confirmación.</li>
<li><strong>Estado siempre visible:</strong> cada solicitud, convocatoria o beneficiario lleva una insignia con texto (nunca solo color).</li>
<li><strong>Accesible y adaptable desde el inicio:</strong> pensado para teclado, lector de pantalla y celular.</li>
</ul>
<p>Todo el diseño se define con variables CSS en <code>frontend/src/styles.css</code>, sin bibliotecas de componentes.</p>

<h2>Paleta de colores</h2>
<p>La última columna muestra la razón de contraste calculada con la fórmula de WCAG 2.1 para la combinación real de texto y fondo; el mínimo AA para texto normal es 4.5:1.</p>
{tabla(["Muestra", "Color", "Uso", "Contraste"], filas, ["14%", "18%", "45%", "23%"])}

<h2>Tipografías</h2>
<p>Se usa la <strong>pila de fuentes del sistema</strong>: <code>'Segoe UI', system-ui, -apple-system, Roboto, 'Noto Sans', 'Helvetica Neue', Arial, sans-serif</code>. Cada sistema operativo muestra su fuente nativa (Segoe UI en Windows, San Francisco en macOS/iOS, Roboto en Android, Noto Sans en Linux): no se descarga ninguna fuente, la página carga más rápido y el texto se ve familiar para cada usuario. Pesos: 400 (texto), 500 (datos), 600 (etiquetas, botones) y 700 (títulos). Interlineado 1.5.</p>

<h2>Tamaños de texto</h2>
{tabla(["Elemento", "Tamaño", "Peso", "Uso"], tam, ["30%", "22%", "12%", "36%"])}
<p>Los tamaños usan <code>rem</code>, así que respetan el tamaño de letra que el usuario configure en su navegador. En celular (menos de 640 px) el h1 baja a 24 px.</p>

<h2>Diseño de botones y formularios</h2>
<h3>Botones</h3>
{tabla(["Variante", "Aspecto", "Uso"], [
    ("Primario", "Fondo #1b5e52, texto blanco, peso 600; al pasar el cursor, #134239", "Entrar, Crear cuenta, Guardar, Solicitar beca, Nueva convocatoria"),
    ("Secundario", "Fondo blanco, borde y texto primario", "Editar, Revisar, Ver convocatorias, Cancelar en modales"),
    ("Éxito / Peligro", "Fondo #2e6b34 / #a8261d, texto blanco", "Aprobar / Rechazar, Eliminar, Confirmar baja"),
    ("Peligro en texto", "Sin fondo, texto rojo", "Eliminar convocatoria, Cancelar solicitud"),
    ("Ícono", "40 × 40 px, con aria-label", "Editar, eliminar y dar de baja en tablas; cerrar modal"),
], ["18%", "42%", "40%"])}
<p>Todos los botones miden al menos 44 px de alto (área táctil recomendada), muestran un anillo de foco naranja (<code>#f2a65a</code>) al navegar con teclado y se deshabilitan mientras se envía la petición («Guardando…»).</p>
<h3>Formularios</h3>
<ul>
<li>Etiqueta visible arriba de cada campo, ligada con <code>for/id</code>; asterisco rojo en los obligatorios.</li>
<li>Texto de ayuda debajo (por ejemplo, reglas de la contraseña) ligado con <code>aria-describedby</code>.</li>
<li>Al fallar la validación: borde rojo, fondo rosado, mensaje con ⚠ debajo del campo, <code>aria-invalid="true"</code> y una alerta general «Revisa los campos marcados» que se anuncia al lector de pantalla.</li>
<li>Los errores que devuelve el backend por campo se muestran en el mismo lugar que los del frontend.</li>
<li>Campos agrupados con <code>fieldset/legend</code> (Datos de acceso, Datos escolares) y en dos columnas que se apilan en celular.</li>
</ul>
<div class="dos-col">{figura(cap + "02-login-validacion.png", "Figura 1. Validación del inicio de sesión.")}{figura(cap + "18-admin-nueva-convocatoria-validacion.png", "Figura 2. Validación en un formulario modal.")}</div>

<h2>Tablas, tarjetas y componentes</h2>
{tabla(["Componente", "Descripción"], [
    ("Tabla", "Encabezado verde claro, filas con separador, hover gris; <code>caption</code> oculto para lectores de pantalla y <code>scope=\"col\"</code>. En celular cada fila se convierte en tarjeta con el nombre de la columna a la izquierda."),
    ("Tarjeta", "Fondo blanco, borde gris, esquinas de 10 px y sombra ligera. Variante destacada (borde naranja) para el beneficio vigente."),
    ("Indicador", "Tarjeta con borde superior verde, ícono, número grande y texto; es un enlace a su sección."),
    ("Insignia", "Píldora con texto y color por estado: Pendiente (amarillo), Aprobada/Activo/Abierta (verde), Rechazada/Baja (rojo), Cancelada/Cerrada (gris)."),
    ("Alerta", "Banda con borde izquierdo de color e ícono; <code>role=\"alert\"</code> para errores y <code>role=\"status\"</code> para éxito/información."),
    ("Modal", "Elemento nativo <code>&lt;dialog&gt;</code>: atrapa el foco, se cierra con Esc o con el botón ×, fondo oscurecido."),
    ("Barra de progreso", "Ocupación del cupo con <code>role=\"progressbar\"</code> y valores ARIA."),
    ("Estado vacío / cargando", "Mensaje con ícono cuando no hay registros; texto «Cargando…» con ícono giratorio."),
], ["20%", "80%"])}

<h2>Iconografía</h2>
<p>Se usa <strong>Lucide</strong> (<code>lucide-react</code>): íconos de trazo de 2 px, consistentes y en SVG (se ven nítidos a cualquier tamaño). Los íconos acompañan al texto y llevan <code>aria-hidden="true"</code>; cuando un botón solo tiene ícono, el texto va en <code>aria-label</code>.</p>
{tabla(["Ícono (Lucide)", "Significado"], iconos, ["35%", "65%"])}

<h2>Diseño adaptable</h2>
{tabla(["Ancho de pantalla", "Comportamiento"], [
    ("≥ 900 px (escritorio)", "Menú lateral fijo de 240 px a la izquierda; contenido hasta 1200 px; tarjetas en rejilla automática (mínimo 320 px por columna)."),
    ("640–899 px (tableta)", "El menú lateral se oculta y se abre como panel con el botón de menú; se oculta el nombre del usuario en la barra."),
    ("< 640 px (celular)", "Una columna; las tablas se transforman en tarjetas apiladas; formularios de dos columnas pasan a una; márgenes reducidos."),
], ["25%", "75%"])}
<div class="dos-col">{figura(cap + "31-movil-solicitudes.png", "Figura 3. Solicitudes en celular (390 px): la tabla se muestra como tarjetas.", "70%")}{figura(cap + "32-movil-menu.png", "Figura 4. Menú lateral desplegado en celular.", "70%")}</div>

<h2>Capturas de pantalla de la aplicación</h2>
{figura(cap + "01-login.png", "Figura 5. Inicio de sesión.")}
{figura(cap + "04-registro-validacion.png", "Figura 6. Registro de estudiante con validaciones.", "80%")}
{figura(cap + "10-admin-inicio.png", "Figura 7. Inicio del administrador: indicadores y ocupación del cupo.")}
{figura(cap + "12-admin-convocatorias.png", "Figura 8. Convocatorias (administrador).")}
{figura(cap + "13-admin-solicitudes.png", "Figura 9. Solicitudes pendientes con filtros.")}
{figura(cap + "14-admin-revisar-solicitud.png", "Figura 10. Modal de revisión de una solicitud.")}
{figura(cap + "15-admin-beneficiarios.png", "Figura 11. Padrón de beneficiarios.")}
{figura(cap + "16-admin-usuarios.png", "Figura 12. Administración de usuarios.")}
{figura(cap + "21-estudiante-convocatorias.png", "Figura 13. Convocatorias vistas por un estudiante.")}
{figura(cap + "22-estudiante-solicitar.png", "Figura 14. Formulario de solicitud de beca.")}
{figura(cap + "23-estudiante-mis-solicitudes.png", "Figura 15. Mis solicitudes (estudiante).")}
{figura(cap + "05-aviso-privacidad.png", "Figura 16. Aviso de privacidad.", "75%")}
{figura(cap + "06-contacto.png", "Figura 17. Contacto y derechos ARCO.")}
"""
    return documento("Informe de diseño", 4, c)


# ---------------------------------------------------------------- Esquema de fondo
DESCRIPCIONES = {
    "usuarios": "Cuentas de acceso (administradores y estudiantes).",
    "estudiantes": "Perfil escolar de las cuentas con rol ESTUDIANTE.",
    "convocatorias": "Convocatorias de apoyo alimenticio.",
    "solicitudes": "Solicitudes que los estudiantes envían a una convocatoria.",
    "beneficiarios": "Apoyos asignados al aprobar una solicitud.",
    "mensajes_contacto": "Mensajes del formulario público (dudas, quejas, derechos ARCO).",
}


def _parsear_sql():
    sql = (RAIZ / "backend/src/main/resources/db/migration/V1__esquema_inicial.sql").read_text(encoding="utf-8")
    tablas = {}
    for m in re.finditer(r"CREATE TABLE (\w+) \((.*?)\n\);", sql, re.S):
        nombre, cuerpo = m.group(1), m.group(2)
        cols, restr = [], []
        for linea in cuerpo.split("\n"):
            l = linea.strip().rstrip(",")
            if not l or l.startswith("--"):
                continue
            comentario = ""
            if "--" in l:
                l, comentario = [x.strip() for x in l.split("--", 1)]
            if l.startswith("CONSTRAINT"):
                restr.append(l)
                continue
            if l.startswith("REFERENCES") or l.startswith("ON "):
                restr[-1] += " " + l
                continue
            partes = l.split(None, 1)
            col, resto = partes[0], partes[1]
            tipo = re.match(r"(BIGINT GENERATED ALWAYS AS IDENTITY|[A-Z]+(\(\d+(,\d+)?\))?)", resto).group(1)
            cols.append((col, tipo.replace(" GENERATED ALWAYS AS IDENTITY", ""), resto[len(tipo):].strip(), comentario))
        tablas[nombre] = (cols, restr)
    indices = re.findall(r"CREATE INDEX (\w+) ON (\w+) \((\w+)\);", sql)
    return sql, tablas, indices


def esquema_fondo():
    sql, tablas, indices = _parsear_sql()
    secciones = ""
    fks = []
    restricciones = []
    for nombre, (cols, restr) in tablas.items():
        claves = {}
        for r in restr:
            m = re.match(r"CONSTRAINT (\w+) (UNIQUE|FOREIGN KEY|CHECK) (.*)", r)
            cn, tipo, det = m.groups()
            restricciones.append((nombre, cn, tipo, det))
            if tipo == "UNIQUE":
                for cc in re.findall(r"\w+", det):
                    claves.setdefault(cc, []).append("UQ" if "," not in det else "UQ compuesta")
            if tipo == "FOREIGN KEY":
                fm = re.match(r"\((\w+)\)\s+REFERENCES (\w+) \((\w+)\)(?: ON DELETE (\w+))?", det)
                fks.append((cn, nombre, fm.group(1), f"{fm.group(2)}({fm.group(3)})", fm.group(4) or "NO ACTION"))
                claves.setdefault(fm.group(1), []).append("FK")
        filas = []
        for col, tipo, resto, com in cols:
            marcas = []
            if "PRIMARY KEY" in resto:
                marcas.append("PK")
                tipo += " IDENTITY"
            marcas += claves.get(col, [])
            nulo = "No" if ("NOT NULL" in resto or "PRIMARY KEY" in resto) else "Sí"
            defecto = re.search(r"DEFAULT (\S+(?: \S+)?)", resto)
            filas.append((f"<code>{col}</code>", f"<code>{tipo}</code>", nulo, defecto.group(1).replace(" PRIMARY", "") if defecto else "—", ", ".join(dict.fromkeys(marcas)) or "—", e(com)))
        secciones += f"<h3>{nombre}</h3><p>{DESCRIPCIONES[nombre]}</p>" + tabla(["Columna", "Tipo", "¿Nulo?", "Por defecto", "Clave", "Nota"], filas, ["26%", "25%", "8%", "17%", "12%", "12%"])

    rel = [
        ("usuarios → estudiantes", "1 : 0..1", "Una cuenta puede tener un perfil de estudiante (los administradores no tienen). UNIQUE en estudiantes.id_usuario."),
        ("estudiantes → solicitudes", "1 : N", "Un estudiante envía varias solicitudes (una por convocatoria)."),
        ("convocatorias → solicitudes", "1 : N", "Una convocatoria recibe muchas solicitudes."),
        ("estudiantes ↔ convocatorias", "N : M", "Relación muchos a muchos resuelta por la tabla solicitudes, con UNIQUE (id_estudiante, id_convocatoria)."),
        ("solicitudes → beneficiarios", "1 : 0..1", "Solo una solicitud aprobada genera un beneficiario. UNIQUE en beneficiarios.id_solicitud."),
        ("mensajes_contacto", "—", "Tabla independiente: el formulario es público y no requiere cuenta."),
    ]
    c = f"""
<h2>Descripción general</h2>
<p>La información se guarda en PostgreSQL con seis tablas: en producción, <strong>PostgreSQL 18 en Neon</strong> (base <code>neondb</code>); en el entorno local, <strong>PostgreSQL 17</strong> en Docker o pgAdmin (base <code>sistema_becas</code>). El esquema es idéntico en ambos. El esquema se crea con la migración de Flyway <code>backend/src/main/resources/db/migration/V1__esquema_inicial.sql</code> (anexo) y al arrancar Hibernate verifica que las entidades JPA coincidan con él (<code>spring.jpa.hibernate.ddl-auto=validate</code>). Las tablas de este documento se generaron leyendo ese mismo script, por lo que corresponden a la versión final.</p>
<p>Convenciones: nombres en minúsculas con guion bajo; llaves primarias <code>id_&lt;entidad&gt;</code> de tipo <code>BIGINT GENERATED ALWAYS AS IDENTITY</code>; los estados y tipos se guardan como texto (<code>VARCHAR</code>) limitado con <code>CHECK</code>, que en Java se mapean a <code>enum</code> con <code>@Enumerated(EnumType.STRING)</code>.</p>

<h2>Diagrama entidad-relación</h2>
{figura("docs/diagramas/er.svg", "Figura 1. Diagrama entidad-relación de sistema_becas.", sin_borde=True)}

<h2>Tablas, atributos y tipos de datos</h2>
{secciones}

<h2>Claves primarias y foráneas</h2>
{tabla(["Tabla", "Llave primaria"], [(f"<code>{t}</code>", f"<code>{cols[0][0]}</code>") for t, (cols, _) in tablas.items()], ["40%", "60%"])}
{tabla(["Restricción", "Tabla", "Columna", "Referencia", "Al borrar el padre"], [(f"<code>{a}</code>", f"<code>{b}</code>", f"<code>{c}</code>", f"<code>{d}</code>", x) for a, b, c, d, x in fks], ["30%", "15%", "17%", "22%", "16%"])}
<p><strong>Por qué esas acciones:</strong> borrar un usuario borra su perfil, sus solicitudes y sus beneficios (CASCADE), lo que permite atender una cancelación de datos; en cambio, una convocatoria con solicitudes no se puede borrar (RESTRICT), porque perdería el historial: se cierra.</p>

<h2>Relaciones y cardinalidades</h2>
{tabla(["Relación", "Cardinalidad", "Explicación"], rel, ["28%", "13%", "59%"])}

<h2>Restricciones de integridad</h2>
<p>Además de NOT NULL en los campos obligatorios, la base de datos aplica estas restricciones con nombre:</p>
{tabla(["Tabla", "Restricción", "Tipo", "Definición"], [(f"<code>{t}</code>", f"<code>{n}</code>", tp, f"<code>{e(d)}</code>") for t, n, tp, d in restricciones if tp != "FOREIGN KEY"], ["17%", "33%", "11%", "39%"])}
<p>Las validaciones se repiten en tres niveles: frontend (respuesta inmediata), DTO con Jakarta Validation (400 con el campo) y base de datos (última defensa; un conflicto se responde con 409).</p>

<h2>Índices</h2>
{tabla(["Índice", "Tabla", "Columna", "Motivo"], [(f"<code>{i}</code>", t, c, "Filtro por estado" if c == "estado" else "Búsqueda por llave foránea") for i, t, c in indices], ["35%", "20%", "20%", "25%"])}
<p>PostgreSQL crea además índices únicos automáticamente para cada llave primaria y cada restricción UNIQUE (correo, número de control, id_usuario de estudiantes, id_solicitud de beneficiarios y el par estudiante–convocatoria).</p>

<h2>Correspondencia con las entidades JPA</h2>
{tabla(["Tabla", "Entidad (paquete model)", "Relaciones JPA"], [
    ("usuarios", "Usuario", "—"), ("estudiantes", "Estudiante", "@OneToOne Usuario (LAZY)"),
    ("convocatorias", "Convocatoria", "—"), ("solicitudes", "Solicitud", "@ManyToOne Estudiante, @ManyToOne Convocatoria (LAZY)"),
    ("beneficiarios", "Beneficiario", "@OneToOne Solicitud (LAZY)"), ("mensajes_contacto", "MensajeContacto", "—"),
], ["25%", "30%", "45%"])}

<h2>Anexo: script DDL</h2>
<pre>{e(sql)}</pre>
"""
    return documento("Esquema de fondo (modelo de datos)", 5, c)


# ---------------------------------------------------------------- Seis ámbitos

CHECKLIST = {
    1: [("Aviso de privacidad", "Cumple", "Página /privacidad enlazada en el pie de todas las pantallas (captura 05)."),
        ("Consentimiento informado", "Cumple", "Casilla obligatoria y no premarcada en el registro; se guarda acepto_privacidad y la fecha (P-07)."),
        ("Minimización de datos", "Cumple", "Solo datos necesarios para evaluar la beca; sin CURP, domicilio ni datos sensibles; teléfono opcional."),
        ("Derechos ARCO", "Parcial", "Rectificación en «Mi perfil»; acceso, cancelación y oposición por el formulario de contacto (tipo Derechos ARCO); sin autoservicio (RP-05)."),
        ("Eliminación de información", "Parcial", "El administrador puede eliminar una cuenta y se borran en cascada perfil, solicitudes y beneficios; falta borrado por el propio usuario y por vencimiento del plazo de conservación."),
        ("Protección de datos de menores", "No aplica / previsto", "Los usuarios son estudiantes de nivel superior (en general mayores de edad). Si hubiera menores, se pediría consentimiento del padre o tutor."),
        ("Transferencia a terceros", "Parcial", "No se comparten datos con fines comerciales; sí se alojan en proveedores de nube (Render, Neon, Vercel), declarado en el aviso; falta formalizarlo con el área jurídica.")],
    2: [("Términos y condiciones", "Pendiente", "No hay términos de uso publicados (se propone como mejora)."),
        ("Políticas de reembolso / cancelación", "No aplica", "El apoyo es gratuito: no hay cobros. La «cancelación» equivale a cancelar una solicitud pendiente, que sí existe (RF-11)."),
        ("Información del negocio", "Cumple", "Se identifica al responsable (Coordinación de Becas del ITO) en el aviso de privacidad y el pie de página."),
        ("Precios y cobros transparentes", "No aplica", "No hay pagos; los requisitos de cada convocatoria (cupo, promedio, periodo) son públicos."),
        ("Propiedad intelectual", "Cumple", "Código propio del proyecto; bibliotecas con licencias libres (MIT, ISC, Apache 2.0, PostgreSQL, BSD)."),
        ("Licencias de imágenes y contenido", "Cumple", "No se usan fotografías de internet; logotipo dibujado en SVG para el proyecto e íconos Lucide (licencia ISC).")],
    3: [("Protección de contraseñas", "Cumple", "Hash BCrypt con sal; reglas mínimas de contraseña; nunca se devuelven en la API (P-04)."),
        ("Control de acceso", "Cumple", "JWT y roles ADMIN/ESTUDIANTE en cada endpoint y en el frontend (P-03, P-06, P-24)."),
        ("Uso de HTTPS", "Cumple en producción", "Vercel y Render sirven por HTTPS; la base de Neon exige SSL. En local se usa HTTP."),
        ("Auditoría de SDK y bibliotecas", "Parcial", "Versiones fijas (package-lock.json, parent de Spring Boot); falta revisión periódica con npm audit y Dependabot."),
        ("Protección contra ataques", "Parcial", "Consultas parametrizadas con JPA (evita inyección SQL), validación de entradas, React escapa el HTML (XSS), CORS restringido (P-21); falta límite de intentos (RP-02)."),
        ("Copias de seguridad", "Parcial", "Neon conserva historial de la base para restaurar a un punto anterior (según su plan); no hay respaldo propio programado."),
        ("Gestión de incidentes", "Pendiente", "Hay registro de errores en los logs del servidor, pero no un procedimiento ni bitácora de auditoría (RP-03).")],
    4: [("Eliminar patrones oscuros", "Cumple", "Botones claros, confirmación antes de cancelar o eliminar, sin urgencias falsas."),
        ("No usar reseñas falsas", "No aplica", "No hay reseñas; los datos de demostración se identifican con el dominio @becas.demo."),
        ("No hacer afirmaciones sin respaldo", "Cumple", "La interfaz solo informa estados reales; los textos del aviso describen las medidas que de verdad existen."),
        ("Evitar cobros ocultos", "No aplica", "No hay cobros."),
        ("No usar casillas premarcadas", "Cumple", "La aceptación del aviso de privacidad empieza sin marcar."),
        ("No manipular decisiones del usuario", "Cumple", "La decisión de la beca la toma una persona y el rechazo exige explicar el motivo (RN-08).")],
    5: [("Texto alternativo", "Cumple", "Íconos decorativos con aria-hidden; botones de solo ícono con aria-label; logotipo con texto visible."),
        ("Contraste de colores", "Cumple", "Paleta verificada con la fórmula de WCAG (informe de diseño)."),
        ("Navegación con teclado", "Cumple", "Foco visible, enlace «Saltar al contenido», modales nativos con Esc."),
        ("Compatibilidad con lectores de pantalla", "Parcial", "Roles y atributos ARIA (alert, status, progressbar, aria-invalid); falta probar con NVDA."),
        ("Etiquetas accesibles en formularios", "Cumple", "Etiqueta visible ligada con for/id en todos los campos; fieldset/legend."),
        ("Mensajes de error comprensibles", "Cumple", "Mensaje en español junto a cada campo, también los que regresa el backend."),
        ("Diseño adaptable", "Cumple", "Desde 360 px; tablas convertidas en tarjetas en celular (capturas 30–32).")],
    6: [("Mecanismos de reclamación", "Cumple", "Formulario de contacto con tipo «Queja» (P-22)."),
        ("Cancelación de cuentas", "Parcial", "La hace el administrador a petición del usuario; falta en autoservicio (RP-05)."),
        ("Baja de suscripciones", "No aplica", "No se envían boletines ni correos masivos."),
        ("Modificación y eliminación de datos", "Parcial", "Modificación en «Mi perfil»; eliminación a petición."),
        ("Canales de contacto", "Cumple", "Formulario público y bandeja de mensajes para el administrador (RF-18, RF-19)."),
        ("Historial de modificaciones de políticas", "Parcial", "El aviso muestra su fecha de actualización; falta guardar qué versión aceptó cada usuario.")],
}
def ambitos():
    a = [
        ("Privacidad y protección de datos", "Sí, totalmente",
         "El sistema guarda datos personales (nombre, correo, teléfono, número de control) y socioeconómicos (ingreso familiar, dependientes, motivo). Una filtración expondría la situación económica de estudiantes en condición vulnerable. Al ser una institución pública, aplica la Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados.",
         ["Aviso de privacidad público (/privacidad) con responsable, datos, finalidades, medidas de seguridad, derechos ARCO y conservación (captura 05).",
          "Consentimiento explícito: casilla sin marcar por defecto, obligatoria; se guarda <code>acepto_privacidad</code> y la fecha (RF-20, prueba P-07).",
          "Minimización: no se piden CURP, domicilio ni datos sensibles; el teléfono es opcional.",
          "La API nunca devuelve la contraseña: los DTO de respuesta no la incluyen (prueba P-04).",
          "Acceso restringido: solo el administrador ve solicitudes y datos de todos; el estudiante solo los suyos (RN-15).",
          "Token en <code>sessionStorage</code>: se borra al cerrar la pestaña."],
         "Descarga de datos propios y eliminación de cuenta en autoservicio (RP-05); política de borrado automático al terminar el periodo de conservación."),
        ("Aspectos legales y comerciales", "Parcialmente",
         "No hay venta ni cobro, pero sí obligaciones legales: el aviso de privacidad, las licencias del software de terceros y los términos de los servicios de nube donde se alojan los datos.",
         ["Licencias compatibles con uso académico e institucional: React, Vite, React Router y Lucide (MIT/ISC), Spring Boot e Hibernate ORM 7 (Apache 2.0), PostgreSQL (PostgreSQL License), Nginx (BSD-2).",
          "Planes gratuitos de Vercel, Render y Neon: se documentan sus limitaciones (suspensión por inactividad) en los requisitos técnicos.",
          "Los criterios de la beca (cupo, promedio mínimo, periodo) se publican en cada convocatoria."],
         "Términos y condiciones de uso; revisar la región donde Neon guarda los datos y formalizar con el área jurídica del instituto la transferencia a proveedores extranjeros."),
        ("Seguridad y gestión de terceros", "Sí, totalmente",
         "La aplicación está publicada en internet y maneja cuentas con privilegios de administrador; además depende de bibliotecas (npm, Maven) y de tres proveedores de nube.",
         ["Contraseñas con BCrypt (sal y costo 10); reglas mínimas de contraseña.",
          "JWT firmado con HS256 y vigencia de 8 h; el secreto se carga desde una variable de entorno.",
          "Autorización por rol en cada endpoint (Spring Security) y en el frontend (RutaProtegida); pruebas P-03, P-06 y P-24.",
          "CORS restringido a los orígenes del frontend (P-20 permite el preflight de PUT; P-21 rechaza un origen desconocido con 403).",
          "Validación en tres niveles y mensajes de error sin detalles internos (sin trazas ni SQL).",
          "Ninguna credencial en el repositorio: <code>.env</code> en <code>.gitignore</code>, <code>.env.example</code> sin valores reales.",
          "HTTPS en producción (Vercel y Render) y conexión cifrada a la base (sslmode=require en Neon).",
          "Dependencias con versión fija (package-lock.json y parent de Spring Boot)."],
         "Límite de intentos de inicio de sesión (RP-02), bitácora de auditoría (RP-03), encabezados de seguridad (CSP, HSTS), revisión periódica con <code>npm audit</code> y alertas de Dependabot en GitHub."),
        ("Ética y transparencia digital", "Sí",
         "La aplicación interviene en una decisión que afecta la alimentación de estudiantes; debe ser justa, explicable y sin manipulación.",
         ["La decisión la toma una persona (administrador); el sistema no rechaza a nadie de forma automática salvo por reglas públicas (periodo, promedio mínimo).",
          "Al rechazar es obligatorio explicar el motivo, y el estudiante lo ve (RN-08).",
          "El estudiante ve en todo momento el estado de su solicitud.",
          "Sin patrones engañosos: casilla de privacidad no premarcada, confirmación clara antes de cancelar o eliminar.",
          "Los datos de demostración se distinguen con el dominio <code>@becas.demo</code>."],
         "Publicar los criterios de priorización (por ejemplo, ingreso por dependiente) y registrar quién resolvió cada solicitud (RP-03)."),
        ("Accesibilidad web", "Sí, totalmente",
         "Entre los estudiantes puede haber personas con discapacidad visual, motriz o cognitiva, o que usan solo el celular. Se toma como referencia WCAG 2.1 nivel AA.",
         ["Contraste AA verificado para la paleta (informe de diseño).",
          "Etiquetas visibles en todos los campos, errores ligados con <code>aria-describedby</code> y <code>aria-invalid</code>.",
          "Alertas con <code>role=\"alert\"</code>/<code>status</code> para lectores de pantalla.",
          "Navegación completa con teclado, foco visible, enlace «Saltar al contenido», modales nativos que atrapan el foco y se cierran con Esc.",
          "Botones de solo ícono con <code>aria-label</code>; íconos decorativos ocultos.",
          "Estados con texto además de color; áreas táctiles de 44 px; respeto a <code>prefers-reduced-motion</code>.",
          "Diseño adaptable desde 360 px; documento en <code>lang=\"es-MX\"</code>."],
         "Probar con un lector de pantalla real (NVDA) y con la auditoría de Lighthouse; ofrecer el aviso de privacidad en formato descargable."),
        ("Derechos y atención al usuario", "Sí",
         "El estudiante debe poder ejercer sus derechos ARCO, aclarar dudas y presentar quejas sobre la convocatoria o el trato recibido.",
         ["Formulario público de contacto con tipos Duda, Queja, Derechos ARCO y Otro; respuesta con plazo (RF-18, P-22).",
          "Bandeja de mensajes para el administrador, con control de atendidos (RF-19).",
          "Rectificación en autoservicio desde «Mi perfil» (RF-07).",
          "Cancelación de solicitudes pendientes por el propio estudiante (RF-11).",
          "Enlaces al aviso de privacidad y a contacto en el pie de todas las pantallas."],
         "Notificaciones por correo al cambiar el estado (RP-06) y seguimiento del mensaje con folio para el usuario."),
    ]
    sec = ""
    for i, (titulo, aplica, porque, medidas, falta) in enumerate(a, 1):
        sec += f"""<h3>{i}. {titulo}</h3>
<p><strong>¿Aplica?</strong> {aplica}. <strong>Por qué es importante:</strong> {porque}</p>
<p><strong>Puntos del ámbito (según el material del curso):</strong></p>
{tabla(["Punto", "Situación", "Cómo se atiende en el sistema"], [(f"<strong>{x}</strong>", y, z) for x, y, z in CHECKLIST[i]], ["27%", "15%", "58%"])}
<p><strong>Medidas implementadas:</strong></p><ul>{''.join(f'<li>{m}</li>' for m in medidas)}</ul>
<p><strong>Pendiente:</strong> {falta}</p>"""

    TIPO_REQ = {"RP-01": "Funcional", "RP-02": "No funcional (seguridad) + regla de negocio", "RP-03": "No funcional (seguridad) + restricción legal", "RP-04": "Funcional", "RP-05": "Funcional derivado de restricción legal (ARCO)", "RP-06": "Funcional", "RP-07": "No funcional (rendimiento)"}
    func = [
        ("RP-02", "Límite de intentos de inicio de sesión", "Alta", "Seguridad", "Mostrar «Demasiados intentos, espera N minutos» y deshabilitar el botón durante el bloqueo.",
         "Contador de intentos por correo e IP (Bucket4j o tabla); responder 429 Too Many Requests; registrar el bloqueo.", "Tabla <code>intentos_login</code> (correo, ip, fecha, exitoso) o caché compartida (Redis) si hay varias instancias."),
        ("RP-01", "Recuperación de contraseña", "Alta", "Seguridad / atención", "Pantallas «¿Olvidaste tu contraseña?» y «Nueva contraseña» con validación.",
         "Endpoints <code>POST /api/auth/recuperar</code> y <code>/restablecer</code>; token aleatorio de un solo uso con vigencia de 30 min; envío por SMTP.", "Tabla <code>tokens_recuperacion</code> (id_usuario FK, hash del token, expira, usado)."),
        ("RP-03", "Bitácora de auditoría", "Alta", "Seguridad / transparencia", "Pantalla «Bitácora» (ADMIN) con filtros por usuario, acción y fecha.",
         "Registrar en el servicio cada aprobación, rechazo, baja y cambio de usuario (AOP o llamadas explícitas); endpoint de consulta paginado.", "Tabla <code>auditoria</code> (id, id_usuario FK, accion, entidad, id_entidad, detalle JSONB, fecha); columna <code>resuelta_por</code> en solicitudes."),
        ("RP-05", "Descarga de datos y eliminación de cuenta (ARCO)", "Media", "Privacidad / derechos", "Botones «Descargar mis datos» y «Eliminar mi cuenta» en Mi perfil, con confirmación.",
         "<code>GET /api/auth/mis-datos</code> (JSON con usuario, perfil, solicitudes y beneficios) y <code>DELETE /api/auth/cuenta</code> con contraseña.", "Sin cambios de esquema (el borrado en cascada ya existe); opcional: tabla de solicitudes ARCO con folio y plazo."),
        ("RP-04", "Carga de comprobantes", "Media", "Transparencia / ética", "Campo para adjuntar PDF/imagen en la solicitud y vista previa para el administrador.",
         "Endpoint multipart con validación de tipo y tamaño (máx. 5 MB); almacenamiento en un servicio de objetos; URL firmada para descargar.", "Tabla <code>documentos</code> (id, id_solicitud FK, tipo, nombre, ruta, tamaño, fecha)."),
        ("RP-06", "Notificaciones por correo", "Media", "Atención al usuario", "Preferencia «Recibir avisos por correo» en Mi perfil.",
         "Envío asíncrono (@Async) al crear, aprobar o rechazar una solicitud.", "Columna <code>notificaciones</code> BOOLEAN en usuarios."),
        ("RP-07", "Paginación y búsqueda en el servidor", "Media", "Rendimiento / usabilidad", "Controles de página y búsqueda que llaman a la API.",
         "Parámetros <code>page</code>, <code>size</code> y <code>q</code> con <code>Pageable</code> de Spring Data.", "Índices sobre las columnas de búsqueda (por ejemplo, <code>lower(nombre)</code>)."),
    ]
    c = f"""
<h2>Propósito</h2>
<p>Este documento revisa el {PROYECTO} desde los seis ámbitos de desarrollo responsable vistos en el curso. Para cada uno indica si aplica, por qué es importante, qué medidas ya están implementadas (con su evidencia) y qué falta. Al final se proponen funcionalidades adicionales, se priorizan y se describe su impacto técnico.</p>

<h2>Resumen de aplicabilidad</h2>
{tabla(["Ámbito", "¿Aplica?", "Nivel de cumplimiento actual"], [
    ("1. Privacidad y protección de datos", "Sí, totalmente", "Alto: aviso, consentimiento, minimización, acceso por rol."),
    ("2. Aspectos legales y comerciales", "Parcialmente", "Medio: licencias y proveedores revisados; faltan términos de uso."),
    ("3. Seguridad y gestión de terceros", "Sí, totalmente", "Alto en lo básico; faltan límite de intentos y auditoría."),
    ("4. Ética y transparencia digital", "Sí", "Medio-alto: decisión humana y motivo de rechazo visible."),
    ("5. Accesibilidad web", "Sí, totalmente", "Alto: WCAG 2.1 AA en diseño; falta prueba con lector de pantalla."),
    ("6. Derechos y atención al usuario", "Sí", "Medio: contacto y rectificación; ARCO no automatizado."),
], ["38%", "17%", "45%"])}

<h2>Análisis por ámbito</h2>
{sec}

<h2>Evidencia de medidas fundamentales</h2>
{tabla(["Medida", "Evidencia"], [
    ("Contraseñas cifradas (BCrypt)", "<code>SecurityConfig.passwordEncoder()</code>; en pgAdmin la columna contrasena guarda hashes <code>$2a$10$…</code>."),
    ("Sin contraseñas en respuestas", "Prueba P-04: 61 usuarios devueltos y 0 apariciones del campo contrasena."),
    ("Control de acceso", "P-03 (401 sin token), P-06 (403 estudiante en /api/usuarios), P-24 (401 token falso); captura 25."),
    ("CORS restringido", "P-20 (preflight PUT desde localhost:5173 → 200) y P-21 (origen desconocido → 403)."),
    ("Validaciones y errores claros", "P-07 (8 campos con su mensaje), capturas 02, 04 y 18."),
    ("Consentimiento de privacidad", "Captura 04 (casilla obligatoria) y 05 (aviso); columnas acepto_privacidad y fecha_aceptacion_privacidad."),
    ("Accesibilidad", "Contrastes del informe de diseño; capturas en celular 30–32."),
    ("Canal de atención y ARCO", "P-22 y capturas 06 y 17."),
], ["32%", "68%"])}
<p class="chico">Las pruebas P-01 a P-27 corresponden a <code>pruebas/prueba-funcional-api.sh</code> y su salida en <code>evidencias/pruebas-funcionales.txt</code>; las capturas están en <code>evidencias/capturas/</code>.</p>

<h2>Funcionalidades adicionales y priorización</h2>
<p><strong>Criterio de prioridad:</strong> <span class="etq alta">Alta</span> = reduce un riesgo de seguridad o de datos personales o es necesaria para operar con usuarios reales; <span class="etq media">Media</span> = mejora derechos, transparencia o rendimiento, pero el sistema funciona sin ella; <span class="etq baja">Baja</span> = conveniencia.</p>
{tabla(["ID", "Funcionalidad", "Prioridad", "Ámbito", "Tipo de requerimiento"], [(f"<strong>{x[0]}</strong>", x[1], f'<span class="etq {x[2].lower()}">{x[2]}</span>', x[3], TIPO_REQ[x[0]]) for x in func], ["8%", "34%", "11%", "22%", "25%"])}
<p class="chico">Cada obligación de los ámbitos se convierte en un requerimiento: funcional (algo que el sistema hace), no funcional (una cualidad), regla de negocio o restricción legal.</p>

<h2>Impacto técnico en frontend, backend y base de datos</h2>
{tabla(["Funcionalidad", "Frontend (React)", "Backend (Spring Boot)", "Base de datos (PostgreSQL)"], [(f"<strong>{x[0]}</strong> {x[1]}", x[4], x[5], x[6]) for x in func], ["19%", "26%", "30%", "25%"])}
<p><strong>Orden de implementación propuesto:</strong> RP-02 → RP-01 → RP-03 (seguridad antes de abrir a usuarios reales), después RP-05 y RP-07, y al final RP-04 y RP-06, que requieren servicios externos (almacenamiento y correo).</p>
"""
    return documento("Análisis de los seis ámbitos y evolución de requerimientos", 6, c)
