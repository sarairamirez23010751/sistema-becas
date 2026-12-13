"""Genera los diagramas del proyecto como SVG (sin dependencias externas).
Uso: python3 docs/fuente/diagramas.py  -> docs/diagramas/*.svg
"""
from pathlib import Path
from html import escape

SALIDA = Path(__file__).resolve().parent.parent / "diagramas"
SALIDA.mkdir(exist_ok=True)
FUENTE = "Segoe UI, Noto Sans, Arial, sans-serif"
VERDE, VERDE_O, VERDE_C, NARANJA, GRIS, TEXTO = "#1b5e52", "#134239", "#e3f0ec", "#c25e12", "#8f9b97", "#1d2826"


class Lienzo:
    def __init__(self, ancho, alto):
        self.w, self.h, self.e = ancho, alto, []

    def rect(self, x, y, w, h, relleno="#fff", borde=VERDE, r=8, grosor=1.5, guion=None):
        g = f' stroke-dasharray="{guion}"' if guion else ""
        self.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{relleno}" stroke="{borde}" stroke-width="{grosor}"{g}/>')

    def texto(self, x, y, t, tam=13, color=TEXTO, peso="normal", ancla="middle", italica=False):
        st = ' font-style="italic"' if italica else ""
        self.e.append(f'<text x="{x}" y="{y}" font-family="{FUENTE}" font-size="{tam}" fill="{color}" font-weight="{peso}" text-anchor="{ancla}"{st}>{escape(t)}</text>')

    def linea(self, x1, y1, x2, y2, color=TEXTO, grosor=1.4, guion=None, flecha=True):
        g = f' stroke-dasharray="{guion}"' if guion else ""
        m = ' marker-end="url(#flecha)"' if flecha else ""
        self.e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{grosor}"{g}{m}/>')

    def ruta(self, d, color=TEXTO, grosor=1.4, guion=None, flecha=True):
        g = f' stroke-dasharray="{guion}"' if guion else ""
        m = ' marker-end="url(#flecha)"' if flecha else ""
        self.e.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{grosor}"{g}{m}/>')

    def etiqueta(self, x, y, t, tam=11.5, color=TEXTO):
        an = len(t) * tam * 0.56 + 10
        self.e.append(f'<rect x="{x - an / 2}" y="{y - tam}" width="{an}" height="{tam + 6}" rx="3" fill="#fff" opacity="0.92"/>')
        self.texto(x, y, t, tam, color)

    def guardar(self, nombre):
        defs = ('<defs><marker id="flecha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{TEXTO}"/></marker></defs>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
               f'<rect width="100%" height="100%" fill="#fff"/>{defs}{"".join(self.e)}</svg>')
        (SALIDA / f"{nombre}.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- Diagrama entidad-relación
def er():
    tablas = {
        "usuarios": (40, 40, [("PK", "id_usuario", "BIGINT"), ("", "nombre", "VARCHAR(120)"), ("UQ", "correo", "VARCHAR(150)"),
                              ("", "contrasena", "VARCHAR(100)"), ("CK", "rol", "VARCHAR(20)"), ("", "activo", "BOOLEAN"),
                              ("", "acepto_privacidad", "BOOLEAN"), ("", "fecha_aceptacion_privacidad", "TIMESTAMP"), ("", "fecha_registro", "TIMESTAMP")]),
        "estudiantes": (40, 380, [("PK", "id_estudiante", "BIGINT"), ("FK,UQ", "id_usuario", "BIGINT"), ("UQ,CK", "numero_control", "VARCHAR(8)"),
                                  ("", "carrera", "VARCHAR(100)"), ("CK", "semestre", "INTEGER"), ("CK", "promedio", "NUMERIC(5,2)"), ("", "telefono", "VARCHAR(15)")]),
        "solicitudes": (430, 300, [("PK", "id_solicitud", "BIGINT"), ("FK", "id_estudiante", "BIGINT"), ("FK", "id_convocatoria", "BIGINT"),
                                   ("CK", "motivo", "TEXT"), ("CK", "ingreso_familiar_mensual", "NUMERIC(10,2)"), ("CK", "dependientes", "INTEGER"),
                                   ("CK", "estado", "VARCHAR(20)"), ("", "observaciones", "VARCHAR(500)"), ("", "fecha_solicitud", "TIMESTAMP"), ("", "fecha_resolucion", "TIMESTAMP")]),
        "convocatorias": (820, 40, [("PK", "id_convocatoria", "BIGINT"), ("", "titulo", "VARCHAR(150)"), ("", "descripcion", "TEXT"),
                                    ("CK", "tipo_apoyo", "VARCHAR(20)"), ("", "fecha_inicio", "DATE"), ("CK", "fecha_fin", "DATE"), ("CK", "cupo", "INTEGER"),
                                    ("CK", "promedio_minimo", "NUMERIC(5,2)"), ("CK", "estado", "VARCHAR(20)"), ("", "fecha_creacion", "TIMESTAMP")]),
        "beneficiarios": (820, 470, [("PK", "id_beneficiario", "BIGINT"), ("FK,UQ", "id_solicitud", "BIGINT"), ("", "fecha_alta", "DATE"),
                                     ("CK", "fecha_fin_vigencia", "DATE"), ("CK", "estado", "VARCHAR(20)"), ("", "motivo_baja", "VARCHAR(300)")]),
        "mensajes_contacto": (430, 40, [("PK", "id_mensaje", "BIGINT"), ("", "nombre", "VARCHAR(120)"), ("", "correo", "VARCHAR(150)"),
                                        ("CK", "tipo", "VARCHAR(20)"), ("", "asunto", "VARCHAR(150)"), ("", "mensaje", "TEXT"),
                                        ("", "atendido", "BOOLEAN"), ("", "fecha_envio", "TIMESTAMP")]),
    }
    c = Lienzo(1180, 760)
    W, FILA, CAB = 330, 21, 30
    caja = {}
    for nombre, (x, y, cols) in tablas.items():
        h = CAB + FILA * len(cols) + 8
        caja[nombre] = (x, y, W, h)
        c.rect(x, y, W, h, "#fff", VERDE, 6, 1.6)
        c.e.append(f'<path d="M{x},{y + 6} a6,6 0 0 1 6,-6 h{W - 12} a6,6 0 0 1 6,6 v{CAB - 6} h-{W} z" fill="{VERDE}"/>')
        c.texto(x + W / 2, y + 20, nombre, 14, "#fff", "bold")
        for i, (marca, col, tipo) in enumerate(cols):
            yy = y + CAB + 16 + i * FILA
            if marca:
                color = NARANJA if "PK" in marca else (VERDE if "FK" in marca else "#5b6b67")
                c.texto(x + 10, yy, marca, 10, color, "bold", "start")
            c.texto(x + 62, yy, col, 12.5, TEXTO, "bold" if "PK" in marca else "normal", "start")
            c.texto(x + W - 10, yy, tipo, 11.5, "#4f5d5a", ancla="end")

    def rel(a, ya, b, yb, card_a, card_b, txt, lado_a="der", lado_b="izq"):
        xa = caja[a][0] + (caja[a][2] if lado_a == "der" else 0) if lado_a in ("der", "izq") else caja[a][0] + caja[a][2] / 2
        xb = caja[b][0] + (caja[b][2] if lado_b == "der" else 0) if lado_b in ("der", "izq") else caja[b][0] + caja[b][2] / 2
        c.ruta(f"M{xa},{ya} C{(xa + xb) / 2},{ya} {(xa + xb) / 2},{yb} {xb},{yb}", VERDE_O, 1.6, flecha=False)
        da = 14 if lado_a == "der" else -14
        db = -14 if lado_b == "izq" else 14
        c.texto(xa + da, ya - 6, card_a, 13, NARANJA, "bold")
        c.texto(xb + db, yb - 6, card_b, 13, NARANJA, "bold")
        c.etiqueta((xa + xb) / 2, (ya + yb) / 2 + 4, txt, 11)

    # usuarios 1 — 0..1 estudiantes (vertical)
    ux, uy, uw, uh = caja["usuarios"]
    ex, ey, ew, eh = caja["estudiantes"]
    c.linea(ux + 120, uy + uh, ex + 120, ey, VERDE_O, 1.6, flecha=False)
    c.texto(ux + 135, uy + uh + 16, "1", 13, NARANJA, "bold")
    c.texto(ex + 145, ey - 6, "0..1", 13, NARANJA, "bold")
    c.etiqueta(ux + 120, (uy + uh + ey) / 2 + 4, "tiene perfil", 11)
    rel("estudiantes", caja["estudiantes"][1] + 82, "solicitudes", caja["solicitudes"][1] + 82, "1", "N", "envía")
    rel("convocatorias", caja["convocatorias"][1] + 130, "solicitudes", caja["solicitudes"][1] + 103, "1", "N", "recibe", "izq", "der")
    sx, sy, sw, sh = caja["solicitudes"]
    bx, by, bw, bh = caja["beneficiarios"]
    c.ruta(f"M{sx + sw},{sy + 172} C{sx + sw + 40},{sy + 172} {bx - 40},{by + 62} {bx},{by + 62}", VERDE_O, 1.6, flecha=False)
    c.texto(sx + sw + 12, sy + 166, "1", 13, NARANJA, "bold")
    c.texto(bx - 18, by + 56, "0..1", 13, NARANJA, "bold")
    c.etiqueta((sx + sw + bx) / 2, (sy + 172 + by + 62) / 2 + 4, "genera", 11)
    c.texto(40, 735, "PK = llave primaria · FK = llave foránea · UQ = único · CK = restricción CHECK.  Un beneficiario se genera al aprobar una solicitud. mensajes_contacto no tiene relaciones (formulario público).", 12, "#4f5d5a", ancla="start")
    c.guardar("er")


# ---------------------------------------------------------------- Diagramas de secuencia
def secuencia(nombre, participantes, mensajes, ancho=1100, titulo=None):
    n = len(participantes)
    margen = 90
    paso = (ancho - 2 * margen) / (n - 1)
    xs = {p: margen + i * paso for i, p in enumerate(participantes)}
    alto = 110 + len(mensajes) * 46 + 40
    c = Lienzo(ancho, alto)
    y0 = 20
    for p, x in xs.items():
        c.rect(x - 78, y0, 156, 44, VERDE_C, VERDE, 6)
        lineas = p.split("\n")
        for i, l in enumerate(lineas):
            c.texto(x, y0 + 20 + i * 15 - (len(lineas) - 1) * 6, l, 12.5, VERDE_O, "bold")
        c.linea(x, y0 + 44, x, alto - 20, GRIS, 1.2, "5,4", False)
    y = y0 + 44 + 34
    for m in mensajes:
        if m[0] == "nota":
            _, desde, hasta, t = m
            xa, xb = sorted([xs[desde], xs[hasta]])
            c.rect(xa - 60, y - 16, xb - xa + 120, 26, "#fff3d6", "#b58a2a", 4, 1)
            c.texto((xa + xb) / 2, y + 2, t, 11.5, "#5c4300", italica=True)
            y += 40
            continue
        desde, hasta, t, *op = m
        retorno = "ret" in op
        xa, xb = xs[desde], xs[hasta]
        if desde == hasta:
            c.ruta(f"M{xa},{y} h50 v20 h-48", TEXTO, 1.3)
            c.texto(xa + 58, y + 14, t, 11.5, TEXTO, ancla="start")
            y += 46
            continue
        c.linea(xa, y, xb - (6 if xb > xa else -6), y, TEXTO, 1.3, "6,4" if retorno else None)
        c.etiqueta((xa + xb) / 2, y - 6, t, 11.5, "#4f5d5a" if retorno else TEXTO)
        y += 46
    if titulo:
        pass
    c.guardar(nombre)


def secuencias():
    P = ["Usuario", "Frontend React\n(Login.jsx)", "Spring Boot\nAuthController", "AuthService +\nTokenService", "PostgreSQL"]
    secuencia("secuencia-login", P, [
        ("Usuario", "Frontend React\n(Login.jsx)", "Escribe correo y contraseña, clic en «Entrar»"),
        ("Frontend React\n(Login.jsx)", "Frontend React\n(Login.jsx)", "Valida formato (correo válido, contraseña no vacía)"),
        ("Frontend React\n(Login.jsx)", "Spring Boot\nAuthController", "POST /api/auth/login {correo, contrasena}"),
        ("Spring Boot\nAuthController", "Spring Boot\nAuthController", "@Valid LoginDTO (si falla → 400 con campos)"),
        ("Spring Boot\nAuthController", "AuthService +\nTokenService", "login(dto)"),
        ("AuthService +\nTokenService", "PostgreSQL", "SELECT * FROM usuarios WHERE lower(correo)=?"),
        ("PostgreSQL", "AuthService +\nTokenService", "usuario (hash BCrypt, rol, activo)", "ret"),
        ("AuthService +\nTokenService", "AuthService +\nTokenService", "BCrypt.matches(); si no coincide → 401"),
        ("AuthService +\nTokenService", "AuthService +\nTokenService", "Genera JWT HS256 (sub=id, roles, exp=8 h)"),
        ("AuthService +\nTokenService", "Spring Boot\nAuthController", "LoginRespuestaDTO", "ret"),
        ("Spring Boot\nAuthController", "Frontend React\n(Login.jsx)", "200 {token, expiraEnSegundos, usuario}", "ret"),
        ("Frontend React\n(Login.jsx)", "Frontend React\n(Login.jsx)", "Guarda la sesión (sessionStorage)"),
        ("Frontend React\n(Login.jsx)", "Usuario", "Redirige a /app (menú según el rol)", "ret"),
    ])
    P = ["Estudiante", "Frontend React\n(Convocatorias.jsx)", "Spring Boot\nSolicitudController", "SolicitudService", "PostgreSQL"]
    secuencia("secuencia-solicitud", P, [
        ("Estudiante", "Frontend React\n(Convocatorias.jsx)", "Clic en «Solicitar beca», llena motivo, ingreso y dependientes"),
        ("Frontend React\n(Convocatorias.jsx)", "Frontend React\n(Convocatorias.jsx)", "Valida (motivo ≥ 20 caracteres, ingreso ≥ 0)"),
        ("Frontend React\n(Convocatorias.jsx)", "Spring Boot\nSolicitudController", "POST /api/solicitudes + Authorization: Bearer JWT"),
        ("Spring Boot\nSolicitudController", "Spring Boot\nSolicitudController", "Spring Security: token válido y rol ESTUDIANTE"),
        ("Spring Boot\nSolicitudController", "SolicitudService", "crear(idUsuario, SolicitudDTO)"),
        ("SolicitudService", "PostgreSQL", "Busca estudiante (JOIN usuarios) y convocatoria"),
        ("PostgreSQL", "SolicitudService", "estudiante, convocatoria", "ret"),
        ("nota", "SolicitudService", "SolicitudService", "RN-01..04: abierta y en fecha · promedio ≥ mínimo · sin solicitud previa (si no → 409)"),
        ("SolicitudService", "PostgreSQL", "INSERT INTO solicitudes (estado = 'PENDIENTE')"),
        ("PostgreSQL", "SolicitudService", "id_solicitud", "ret"),
        ("SolicitudService", "Spring Boot\nSolicitudController", "SolicitudRespuestaDTO", "ret"),
        ("Spring Boot\nSolicitudController", "Frontend React\n(Convocatorias.jsx)", "201 Created {idSolicitud, estado: PENDIENTE}", "ret"),
        ("Frontend React\n(Convocatorias.jsx)", "Estudiante", "Mensaje «Tu solicitud se envió» y botón deshabilitado", "ret"),
    ])
    P = ["Administrador", "Frontend React\n(Solicitudes.jsx)", "Spring Boot\nSolicitudController", "SolicitudService", "PostgreSQL"]
    secuencia("secuencia-aprobar", P, [
        ("Administrador", "Frontend React\n(Solicitudes.jsx)", "Abre «Revisar» y pulsa «Aprobar»"),
        ("Frontend React\n(Solicitudes.jsx)", "Spring Boot\nSolicitudController", "PUT /api/solicitudes/{id}/aprobar {observaciones}"),
        ("Spring Boot\nSolicitudController", "Spring Boot\nSolicitudController", "Spring Security: rol ADMIN (si no → 403)"),
        ("Spring Boot\nSolicitudController", "SolicitudService", "aprobar(id, dto)  @Transactional"),
        ("SolicitudService", "PostgreSQL", "SELECT solicitud con JOIN (estudiante, usuario, convocatoria)"),
        ("SolicitudService", "PostgreSQL", "SELECT … FROM convocatorias WHERE id=? FOR UPDATE (bloqueo)"),
        ("SolicitudService", "PostgreSQL", "COUNT beneficiarios ACTIVO de la convocatoria"),
        ("nota", "SolicitudService", "PostgreSQL", "RN-05/06: pendiente y con cupo libre (si no → 409 «ya no tiene cupo»)"),
        ("SolicitudService", "PostgreSQL", "UPDATE solicitudes SET estado='APROBADA'"),
        ("SolicitudService", "PostgreSQL", "INSERT INTO beneficiarios (vigencia = hoy + 6 meses)"),
        ("PostgreSQL", "SolicitudService", "COMMIT (se libera el bloqueo)", "ret"),
        ("Spring Boot\nSolicitudController", "Frontend React\n(Solicitudes.jsx)", "200 {estado: APROBADA}", "ret"),
        ("Frontend React\n(Solicitudes.jsx)", "Administrador", "Mensaje de éxito y la lista se recarga", "ret"),
    ])


# ---------------------------------------------------------------- Navegación
def navegacion():
    c = Lienzo(1180, 640)

    def nodo(x, y, t, sub="", relleno="#fff", borde=VERDE, w=170):
        c.rect(x, y, w, 52 if sub else 40, relleno, borde, 8, 1.6)
        c.texto(x + w / 2, y + 24 if sub else y + 25, t, 13, VERDE_O, "bold")
        if sub:
            c.texto(x + w / 2, y + 42, sub, 10.5, "#4f5d5a")
        return (x, y, w, 52 if sub else 40)

    c.rect(20, 20, 1140, 110, "#f7f8f6", GRIS, 10, 1, "6,4")
    c.texto(40, 42, "Páginas públicas (sin sesión)", 13, "#4f5d5a", "bold", "start")
    login = nodo(60, 60, "Iniciar sesión", "/login")
    reg = nodo(330, 60, "Registro", "/registro")
    priv = nodo(600, 60, "Aviso de privacidad", "/privacidad")
    cont = nodo(870, 60, "Contacto / ARCO", "/contacto")
    c.linea(230, 80, 326, 80, VERDE_O)
    c.linea(326, 92, 234, 92, VERDE_O)
    c.etiqueta(280, 76, "«Regístrate»", 10.5)
    c.linea(500, 86, 596, 86, VERDE_O)
    c.etiqueta(548, 82, "enlace", 10.5)

    c.rect(20, 165, 555, 455, "#f2f8f6", VERDE, 10, 1.2, "6,4")
    c.texto(40, 188, "Administrador (rol ADMIN) — /app", 13, VERDE_O, "bold", "start")
    c.rect(605, 165, 555, 455, "#fdf5ec", NARANJA, 10, 1.2, "6,4")
    c.texto(625, 188, "Estudiante (rol ESTUDIANTE) — /app", 13, "#8a3f08", "bold", "start")

    ai = nodo(200, 205, "Inicio (indicadores)", "/app", VERDE_C)
    adm = [("Estudiantes", "editar"), ("Convocatorias", "crear · editar · eliminar"), ("Solicitudes", "revisar · aprobar · rechazar"),
           ("Beneficiarios", "dar de baja"), ("Usuarios", "crear · editar · eliminar"), ("Mensajes", "marcar atendido")]
    for i, (t, s) in enumerate(adm):
        x = 45 + (i % 3) * 180
        y = 320 + (i // 3) * 110
        nodo(x, y, t, s, w=165)
        c.linea(285, 257, x + 82, y - 2, VERDE_O, 1.1)
    nodo(200, 555, "Mi perfil · Cerrar sesión", "menú lateral", w=180)

    ei = nodo(900, 205, "Inicio (mi estado)", "/app", "#fdebd9", NARANJA)
    est = [("Convocatorias", "ver abiertas · solicitar"), ("Mis solicitudes", "ver estado · cancelar"), ("Mi perfil", "rectificar datos")]
    for i, (t, s) in enumerate(est):
        x = 630 + i * 180
        nodo(x, 330, t, s, "#fff", NARANJA, w=165)
        c.linea(985, 257, x + 82, 328, "#8a3f08", 1.1)
    nodo(790, 450, "Modal «Solicitar beca»", "formulario", "#fff", NARANJA, w=180)
    c.linea(712, 382, 830, 448, "#8a3f08", 1.1)
    nodo(790, 555, "Cerrar sesión → /login", "", "#fff", NARANJA, w=180)

    c.ruta("M145,112 C145,150 270,160 285,203", VERDE_O, 1.5)
    c.etiqueta(165, 158, "login ADMIN", 10.5)
    c.ruta("M145,112 C200,140 900,130 985,203", "#8a3f08", 1.5)
    c.etiqueta(520, 136, "login ESTUDIANTE", 10.5)
    c.ruta("M415,112 C450,165 900,160 975,203", "#8a3f08", 1.2, "5,4")
    c.etiqueta(700, 162, "registro exitoso", 10.5)
    c.texto(590, 632, "Si un estudiante escribe una ruta de administrador (/app/usuarios), RutaProtegida lo regresa a /app; el backend responde 403.", 11.5, "#4f5d5a")
    c.guardar("navegacion")


# ---------------------------------------------------------------- Arquitecturas
def arq_local():
    c = Lienzo(1180, 560)
    c.rect(20, 20, 1140, 520, "#f7f8f6", GRIS, 12, 1.2, "7,5")
    c.texto(40, 46, "Equipo local «centaura» (Linux, Docker Engine + Docker Compose) — red interna de Docker: sistema-becas_default", 13, "#4f5d5a", "bold", "start")

    def comp(x, y, w, h, t, sub, relleno, borde):
        c.rect(x, y, w, h, relleno, borde, 10, 1.8)
        c.texto(x + w / 2, y + 28, t, 15, TEXTO, "bold")
        for i, s in enumerate(sub):
            c.texto(x + w / 2, y + 50 + i * 17, s, 11.5, "#4f5d5a")

    comp(50, 215, 170, 110, "Cliente", ["Navegador / k6 / curl", "localhost"], "#fff", GRIS)
    comp(300, 190, 230, 160, "Nginx", ["contenedor becas-nginx", "nginx:stable-alpine", "Frontend React (estático)", "upstream round robin", "puerto 80"], VERDE_C, VERDE)
    comp(640, 90, 240, 140, "Spring Boot — backend-1", ["contenedor becas-backend-1", "Java 21 · Tomcat :8080", "1 CPU · 768 MB", "(host :8081 para pruebas)"], "#fff", VERDE)
    comp(640, 320, 240, 140, "Spring Boot — backend-2", ["contenedor becas-backend-2", "Java 21 · Tomcat :8080", "1 CPU · 768 MB", "(host :8082 para pruebas)"], "#fff", VERDE)
    comp(960, 197, 175, 146, "PostgreSQL 17", ["contenedor becas-postgres", "BD sistema_becas", "puerto 5432", "volumen datos_postgres", "(host :5433 para pgAdmin)"], "#fdebd9", NARANJA)
    c.linea(220, 270, 296, 270, TEXTO, 1.8)
    c.etiqueta(258, 262, "HTTP :80", 11)
    c.linea(530, 245, 636, 170, TEXTO, 1.8)
    c.etiqueta(575, 196, "HTTP :8080 /api", 11)
    c.linea(530, 295, 636, 385, TEXTO, 1.8)
    c.etiqueta(575, 352, "HTTP :8080 /api", 11)
    c.linea(880, 165, 956, 240, TEXTO, 1.8)
    c.etiqueta(918, 190, "JDBC :5432", 11)
    c.linea(880, 385, 956, 300, TEXTO, 1.8)
    c.etiqueta(918, 358, "JDBC :5432", 11)
    c.texto(590, 500, "Ambas instancias comparten la misma base de datos y no guardan sesión (JWT): cualquiera puede atender cualquier solicitud.", 12, TEXTO)
    c.texto(590, 520, "Nginx agrega X-Upstream y el backend X-Instancia en cada respuesta para identificar la instancia que respondió.", 12, TEXTO)
    c.guardar("arquitectura-local")


def arq_nube():
    c = Lienzo(1180, 560)

    def zona(x, y, w, h, t, color):
        c.rect(x, y, w, h, "#fafbfa", color, 12, 1.2, "7,5")
        c.texto(x + 16, y + 24, t, 12.5, color, "bold", "start")

    def comp(x, y, w, h, t, sub, relleno, borde):
        c.rect(x, y, w, h, relleno, borde, 10, 1.8)
        c.texto(x + w / 2, y + 28, t, 15, TEXTO, "bold")
        for i, s in enumerate(sub):
            c.texto(x + w / 2, y + 50 + i * 17, s, 11.5, "#4f5d5a")

    comp(30, 210, 170, 120, "Usuario", ["Navegador web", "(estudiante o", "administrador)"], "#fff", GRIS)
    zona(250, 60, 260, 420, "Vercel (CDN global)", VERDE)
    comp(275, 190, 210, 160, "Frontend React", ["Vite build (estático)", "HTML/CSS/JS", "VITE_API_URL =", "URL del backend", "HTTPS :443"], VERDE_C, VERDE)
    zona(560, 60, 280, 420, "Render (Web Service, Docker)", VERDE)
    comp(585, 190, 230, 160, "Spring Boot (1 instancia)", ["imagen del Dockerfile", "Java 21 · Tomcat :$PORT", "variables de entorno:", "DB_URL, JWT_SECRETO,", "CORS_ORIGENES …"], "#fff", VERDE)
    zona(890, 60, 270, 420, "Neon (PostgreSQL serverless)", NARANJA)
    comp(915, 190, 220, 160, "PostgreSQL 18", ["BD neondb (rama production)", "puerto 5432", "SSL obligatorio", "(sslmode=require)", "esquema vía Flyway"], "#fdebd9", NARANJA)
    c.linea(200, 255, 271, 255, TEXTO, 1.8)
    c.etiqueta(236, 247, "HTTPS 443", 11)
    c.texto(236, 280, "descarga", 10.5, "#4f5d5a")
    c.texto(236, 294, "la app", 10.5, "#4f5d5a")
    c.ruta("M200,300 C330,420 520,420 581,320", TEXTO, 1.8)
    c.etiqueta(390, 405, "HTTPS 443 · fetch /api/… + JWT (CORS)", 11)
    c.linea(815, 270, 911, 270, TEXTO, 1.8)
    c.etiqueta(863, 262, "JDBC + TLS :5432", 11)
    c.texto(590, 520, "El navegador descarga la app desde Vercel y llama directo a la API en Render; solo el backend se conecta a la base de datos (credenciales en variables de entorno).", 12, TEXTO)
    c.guardar("arquitectura-nube")


if __name__ == "__main__":
    er()
    secuencias()
    navegacion()
    arq_local()
    arq_nube()
    print("Diagramas generados en", SALIDA)
