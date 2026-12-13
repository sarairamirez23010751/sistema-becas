"""Entregables 7 a 10 y 12 (los que dependen de ejecuciones reales)."""
import json
from datos import *
from plantilla import documento, tabla, figura, e, RAIZ
from resultados import serie, barras, ms, NOMBRE_EP, COLOR_EP


def matriz():
    c = f"""
<h2>Propósito y forma de lectura</h2>
<p>La matriz relaciona cada requerimiento funcional del documento de requisitos del producto con su implementación en las tres capas (componente React, endpoint de Spring Boot y tabla de PostgreSQL) y con la prueba que demuestra que funciona. La misma información está en el archivo <code>10_Matriz_de_trazabilidad.xlsx</code>, que incluye además las hojas de pendientes, reglas de negocio y requerimientos no funcionales.</p>
<p><strong>Pruebas:</strong> P-01 a P-27 son las pruebas funcionales automatizadas de <code>pruebas/prueba-funcional-api.sh</code> (salida en <code>evidencias/pruebas-funcionales.txt</code>); «captura N» se refiere a <code>evidencias/capturas/</code>; las pruebas de carga están en el entregable 7.</p>

<h2>Matriz de trazabilidad</h2>
{tabla(["ID", "Requerimiento / funcionalidad", "Componente React", "Endpoint Spring Boot", "Tabla", "Prueba realizada", "Resultado"],
       [(f"<strong>{r[0]}</strong>", f"<strong>{r[1]}</strong><br><span class='chico'>{r[2]}</span>", f"<code>{e(r[4])}</code>", f"<code>{e(r[5])}</code>", f"<code>{e(r[6])}</code>", r[7], f"✔ {r[8]}") for r in RF],
       ["6%", "25%", "13%", "18%", "12%", "18%", "8%"])}

<h2>Cobertura</h2>
{tabla(["Indicador", "Valor"], [
    ("Requerimientos funcionales definidos", str(len(RF))),
    ("Implementados", str(len(RF))),
    ("Con prueba automatizada (P-xx)", str(sum(1 for r in RF if "P-" in r[7]))),
    ("Verificados solo con captura o prueba manual", str(sum(1 for r in RF if "P-" not in r[7]))),
    ("Resultado de las pruebas funcionales", "27 de 27 correctas"),
    ("Requerimientos pendientes identificados", str(len(PENDIENTES))),
], ["70%", "30%"])}

<h2>Requerimientos pendientes</h2>
<p>Estos requerimientos se identificaron pero <strong>no están implementados</strong> en la versión entregada; su impacto técnico se describe en el entregable 6.</p>
{tabla(["ID", "Requerimiento", "Prioridad", "Situación"], [(f"<strong>{a}</strong>", b, f'<span class="etq {p.lower()}">{p}</span>', s) for a, b, p, s in PENDIENTES], ["8%", "32%", "10%", "50%"])}

<h2>Trazabilidad de reglas de negocio</h2>
{tabla(["Regla", "Dónde se aplica", "Prueba"], [
    ("RN-01", "SolicitudService.crear · Convocatoria.aceptaSolicitudes()", "P-13"),
    ("RN-02", "SolicitudService.crear", "Prueba manual (estudiante con promedio menor al mínimo)"),
    ("RN-03", "SolicitudService.crear + UNIQUE uq_solicitudes_estudiante_convocatoria", "P-12"),
    ("RN-05", "SolicitudService.exigirPendiente", "P-16"),
    ("RN-06", "SolicitudService.aprobar + ConvocatoriaRepository.bloquearPorId (FOR UPDATE)", "Revisión de código; prueba manual con cupo lleno"),
    ("RN-07", "SolicitudService.aprobar (beneficiario con vigencia de 6 meses)", "P-15, P-17"),
    ("RN-08", "SolicitudService.rechazar", "P-14"),
    ("RN-10", "ConvocatoriaService.eliminar + FK ON DELETE RESTRICT", "P-23"),
    ("RN-12", "UsuarioService (guardar, actualizar, eliminar)", "Prueba manual"),
    ("RN-13", "RegistroEstudianteDTO (@AssertTrue aceptaPrivacidad)", "P-07"),
    ("RN-16", "UNIQUE correo / numero_control + CHECK ^[0-9]{{8}}$", "P-07, P-09"),
], ["10%", "62%", "28%"])}
"""
    return documento("Matriz de trazabilidad", 10, c, horizontal=True)



def _url(u, texto_pendiente="<em>pendiente: se agrega al terminar el despliegue</em>"):
    return f"<code>{e(u)}</code>" if u else texto_pendiente


def _evid(ruta, pie, ancho="100%"):
    """Inserta una evidencia si el archivo existe; si no, deja la nota de pendiente (no se inventan evidencias)."""
    if (RAIZ / ruta).exists():
        return figura(ruta, pie, ancho)
    return f'<div class="nota"><strong>Evidencia pendiente:</strong> {pie} (<code>{e(ruta)}</code>).</div>'


def arquitectura():
    c = f"""
<h2>Propósito</h2>
<p>Este documento presenta las dos arquitecturas del {PROYECTO}: la <strong>experimental local</strong>, usada para las pruebas de rendimiento y de balanceo de carga (entregables 7 y 8), y la <strong>de producción</strong>, desplegada en servicios de nube. Los diagramas representan la arquitectura que realmente se implementó: los nombres de los contenedores, imágenes, puertos y variables coinciden con <code>docker-compose.yml</code>, <code>infra/nginx/nginx.conf</code>, <code>render.yaml</code> y <code>frontend/vercel.json</code> del repositorio.</p>

<h2>Diagrama 1. Arquitectura experimental local</h2>
{figura("docs/diagramas/arquitectura-local.svg", "Diagrama 1. Cliente → Nginx → Spring Boot (instancias 1 y 2) → PostgreSQL, con Docker Compose en el equipo local.", sin_borde=True)}
<h3>Componentes</h3>
{tabla(["Componente", "Plataforma / imagen", "Puertos", "Función"], [
    ("<strong>Cliente</strong>", "Navegador, curl o Grafana k6 (imagen <code>grafana/k6</code>)", "—", "Envía las solicitudes HTTP."),
    ("<strong>Nginx</strong> (<code>becas-nginx</code>)", "<code>nginx:stable-alpine</code> con el frontend compilado", "80 (host) → 80", "Sirve el frontend React y reparte <code>/api/</code> entre las dos instancias con round robin; si una falla, reintenta con la otra."),
    ("<strong>Spring Boot 1</strong> (<code>becas-backend-1</code>)", "<code>eclipse-temurin:21-jre</code> (Dockerfile multietapa)", "8080 interno · 8081 en el host", "API REST; límite de 1 CPU y 768 MB."),
    ("<strong>Spring Boot 2</strong> (<code>becas-backend-2</code>)", "La misma imagen que la instancia 1", "8080 interno · 8082 en el host", "Segunda instancia, idéntica; responde con <code>X-Instancia: backend-2</code>."),
    ("<strong>PostgreSQL 17</strong> (<code>becas-postgres</code>)", "<code>postgres:17-alpine</code> con volumen <code>datos_postgres</code>", "5432 interno · 5433 en el host", "Base de datos única y compartida (<code>sistema_becas</code>)."),
], ["22%", "28%", "18%", "32%"])}
<h3>Comunicación y protocolos</h3>
<ul>
<li><strong>Cliente → Nginx:</strong> HTTP en el puerto 80. Las rutas <code>/</code> se responden con los archivos del frontend; las rutas <code>/api/…</code> se reenvían al grupo <code>upstream api_becas</code>.</li>
<li><strong>Nginx → Spring Boot:</strong> HTTP/1.1 con conexiones persistentes (<code>keepalive 32</code>) al puerto 8080 de cada contenedor, por la red interna de Docker <code>sistema-becas_default</code> (los contenedores se encuentran por nombre: <code>backend1</code>, <code>backend2</code>).</li>
<li><strong>Spring Boot → PostgreSQL:</strong> JDBC al puerto 5432 del contenedor <code>postgres</code>, con un grupo de conexiones HikariCP por instancia.</li>
<li><strong>Ubicación de la base de datos:</strong> contenedor local; los datos viven en el volumen de Docker <code>datos_postgres</code>, así que sobreviven a reinicios de los contenedores.</li>
<li>Las instancias no guardan sesión (autenticación con JWT), por eso cualquiera de las dos puede atender cualquier solicitud.</li>
</ul>
<h3>Evidencia de funcionamiento</h3>
{_evid("evidencias/nginx/capturas/00-contenedores.png", "Contenedores en ejecución (docker compose ps)")}
{_evid("evidencias/nginx/capturas/04-encabezados.png", "Nginx sirve el frontend en http://localhost y reparte /api entre las dos instancias (encabezados X-Instancia y X-Upstream)")}
<p class="chico">La distribución de solicitudes, la caída controlada de una instancia y la comparación de rendimiento están en el entregable 8.</p>

<h2 class="salto">Diagrama 2. Arquitectura de producción</h2>
{figura("docs/diagramas/arquitectura-nube.svg", "Diagrama 2. Frontend en Vercel, una instancia de Spring Boot en Render y PostgreSQL en Neon.", sin_borde=True)}
<h3>Componentes</h3>
{tabla(["Componente", "Servicio de nube", "Protocolo y puerto", "Configuración"], [
    ("<strong>Frontend React</strong>", "Vercel (sitio estático en CDN)", "HTTPS 443", f"Compilado con Vite; <code>VITE_API_URL</code> apunta al backend; <code>vercel.json</code> redirige las rutas a <code>index.html</code>. URL: {_url(URL_FRONTEND)}"),
    ("<strong>Backend Spring Boot</strong> (1 instancia)", "Render, Web Service con Docker", "HTTPS 443 (Render reenvía a <code>$PORT</code>)", f"Se construye con <code>backend/Dockerfile</code> según <code>render.yaml</code>. Variables: <code>DB_URL</code>, <code>DB_USUARIO</code>, <code>DB_CONTRASENA</code>, <code>JWT_SECRETO</code>, <code>CORS_ORIGENES</code>, <code>ADMIN_CORREO</code>, <code>ADMIN_CONTRASENA</code>. URL: {_url(URL_BACKEND)}"),
    ("<strong>PostgreSQL</strong>", "Neon (PostgreSQL administrado)", "TCP 5432 con TLS (<code>sslmode=require</code>)", f"PostgreSQL 18.7, base <code>neondb</code> (rama <code>production</code>); Flyway creó las 6 tablas en el primer arranque del backend. Región: {e(REGION_NEON) if REGION_NEON else '<em>pendiente</em>'}"),
], ["20%", "20%", "20%", "40%"])}
<h3>Comunicación entre componentes</h3>
<ol>
<li>El navegador descarga la aplicación (HTML, CSS y JavaScript) desde Vercel por HTTPS.</li>
<li>La aplicación llama directamente a la API en Render por HTTPS (<code>fetch</code> a <code>/api/…</code>), con el token JWT en el encabezado <code>Authorization</code>. El backend solo acepta el origen del frontend (CORS, variable <code>CORS_ORIGENES</code>).</li>
<li>Solo el backend se conecta a la base de datos en Neon, por JDBC cifrado con TLS. Las credenciales están en las variables de entorno de Render, no en el código.</li>
</ol>
<h3>Seguridad y variables de entorno</h3>
<ul>
<li>Ninguna contraseña, token o cadena de conexión está en el repositorio: <code>.env</code> está en <code>.gitignore</code> y en la nube los valores se capturan en el panel de cada servicio (<code>sync: false</code> en <code>render.yaml</code>).</li>
<li>Todo el tráfico público va por HTTPS (certificados administrados por Vercel y Render); la conexión a Neon exige SSL.</li>
<li>Para la revisión se cargan datos de demostración (cuentas con dominio <code>@becas.demo</code>); en un uso real se desactivan con <code>DATOS_DEMO=false</code>.</li>
</ul>
<h3>Diferencias entre las dos arquitecturas</h3>
{tabla(["Aspecto", "Local (experimental)", "Producción (nube)"], [
    ("Frontend", "Servido por Nginx en el puerto 80", "Vercel (CDN, HTTPS)"),
    ("Backend", "Dos instancias detrás de Nginx", "Una instancia en Render"),
    ("Balanceo", "Nginx, round robin con conmutación por error", "No se usa (una instancia); Render pone su propio proxy HTTPS delante"),
    ("Base de datos", "Contenedor PostgreSQL 17 con volumen local", "Neon, PostgreSQL 18 administrado, con TLS"),
    ("Protocolo", "HTTP (red local)", "HTTPS"),
    ("Propósito", "Pruebas de rendimiento y balanceo", "Uso real y demostración"),
], ["20%", "40%", "40%"])}
<h3>Evidencia del despliegue</h3>
{_evid("evidencias/nube/01-vercel-frontend.png", "Frontend publicado en Vercel")}
{_evid("evidencias/nube/02-render-backend.png", "Servicio del backend en línea en Render")}
{_evid("evidencias/nube/03-neon-tablas.png", "Tablas creadas por Flyway en Neon; la tabla beneficiarios ya tiene los registros que creó el backend desde Render")}
<p class="chico">Las ligas y el resto de las evidencias del despliegue están en el entregable 12.</p>
"""
    return documento("Diagramas de arquitectura local y en la nube", 9, c)


def _pre(ruta, titulo, max_lineas=60):
    f = RAIZ / ruta
    if not f.exists():
        return f'<div class="nota"><strong>Evidencia pendiente:</strong> {titulo} (<code>{e(ruta)}</code>).</div>'
    lineas = f.read_text(encoding="utf-8", errors="replace").splitlines()[:max_lineas]
    return f'<p class="chico"><strong>{titulo}</strong> — archivo <code>{e(ruta)}</code></p><pre>{e(chr(10).join(lineas))}</pre>'



NIVELES = [1, 10, 20, 50]
EPS = ["convocatorias", "solicitudes", "login"]


def _tabla_k6(datos, con_cpu=True):
    filas = []
    for ep in EPS:
        for r in datos[ep]:
            if not r:
                continue
            cpu = f"{r['cpu1'][0]:.0f} % / {r['cpu1'][1]:.0f} %" if r["cpu1"][0] is not None else "—"
            fila = [f"<code>{NOMBRE_EP[ep].replace(' ', '<br>')}</code>" if r["vus"] == NIVELES[0] else "", str(r["vus"]), f"{r['total']:,}", f"{r['rps']:,.1f}",
                    ms(r["avg"]), ms(r["p95"]), ms(r["max"]), f"{r['err']:.2f} %"]
            if con_cpu:
                fila.append(cpu)
            filas.append(fila)
    enc = ["Endpoint", "Usuarios virtuales", "Solicitudes totales", "Solicitudes / s", "Tiempo promedio", "P95", "Máximo", "Errores"]
    anchos = ["21%", "8%", "10%", "10%", "10%", "10%", "10%", "8%"]
    if con_cpu:
        enc.append("CPU backend prom. / máx."); anchos.append("13%")
    return tabla(enc, filas, anchos, clase="compacta")


def rendimiento():
    P = serie("k6/practica-pausa1", EPS, NIVELES)
    M = serie("k6/carga-maxima", EPS, NIVELES)
    g = lambda d, k: {ep: [r[k] if r else None for r in d[ep]] for ep in EPS}
    sers = [(ep, NOMBRE_EP[ep], COLOR_EP[ep]) for ep in EPS]
    grupos = [f"{v} VU" for v in NIVELES]
    g1 = barras("k6-practica-p95", "P95 con pausa de 1 s (escenarios de la práctica)", "milisegundos", grupos, sers, g(P, "p95"), formato=lambda v: f"{v:,.0f}" if v >= 10 else f"{v:.1f}")
    g2 = barras("k6-maxima-rps", "Solicitudes por segundo sin pausa (carga máxima)", "solicitudes / s", grupos, sers, g(M, "rps"))
    g3 = barras("k6-maxima-avg", "Tiempo promedio sin pausa (carga máxima)", "milisegundos", grupos, sers, g(M, "avg"), formato=lambda v: f"{v:,.0f}" if v >= 10 else f"{v:.1f}")
    lg, cv, so = P["login"], M["convocatorias"], M["solicitudes"]
    ml = M["login"]
    c = f"""
<h2>Objetivo y entorno de prueba</h2>
<p>Evaluar el rendimiento de la API REST del {PROYECTO} (Spring Boot) ante distintos niveles de concurrencia, medir solicitudes atendidas, tiempo promedio, percentil 95 y porcentaje de errores, e identificar los cuellos de botella. Todas las pruebas se hicieron en local, contra <strong>una sola instancia</strong> del backend (<code>becas-backend-1</code>, puerto 8081), sin pasar por Nginx; la comparación con dos instancias está en el entregable 8.</p>
{tabla(["Elemento", "Detalle"], [
    ("Equipo", "Escritorio con Intel Core i5-13400F (10 núcleos, 16 hilos), 16 GB de RAM, Linux (CachyOS)"),
    ("Backend", "Spring Boot 4.2.0 sobre Java 21 en un contenedor Docker limitado a <strong>1 CPU y 768 MB</strong> (para que el límite sea el del backend y no el del equipo)"),
    ("Base de datos", "PostgreSQL 17 en contenedor, con 60 estudiantes, 4 convocatorias y 45 solicitudes de demostración"),
    ("Herramienta", "Grafana k6 v2.4.0, ejecutado con la imagen oficial <code>grafana/k6</code> de Docker (equivale a instalarlo con <code>winget install k6</code> en Windows o <code>brew install k6</code> en macOS; el script es el mismo)"),
    ("Script", "<code>k6/prueba-api.js</code>; los escenarios se corren con <code>k6/correr-escenarios.sh</code>, que además registra el uso de CPU con <code>docker stats</code> cada 2 s"),
    ("Escenarios", "1, 10, 20 y 50 usuarios virtuales (VU), 30 s cada uno, por separado y con 5 s de espera entre uno y otro"),
    ("Evidencias", "<code>evidencias/k6/</code>: salida de cada ejecución (.txt), resumen en JSON, reporte HTML de k6 y CSV de uso de CPU"),
], ["22%", "78%"])}

<h2>Endpoints seleccionados</h2>
{tabla(["Endpoint", "Complejidad", "Qué hace"], [
    ("<code>GET /api/convocatorias</code>", "Simple", "Lectura pública (sin token) de una tabla pequeña; respuesta de unos 1.3 KB."),
    ("<code>GET /api/solicitudes</code>", "Media", "Requiere token JWT de administrador (se valida la firma en cada solicitud) y consulta con JOIN de 4 tablas: solicitudes, estudiantes, usuarios y convocatorias; respuesta de unos 21 KB."),
    ("<code>POST /api/auth/login</code>", "Alta en CPU", "Busca al usuario, compara la contraseña con su hash <strong>BCrypt</strong> (costo 10, diseñado para ser lento a propósito) y firma un token JWT."),
], ["26%", "14%", "60%"])}

<h2>Solicitudes desde la terminal</h2>
<p>Antes de la carga se verificó cada endpoint con <code>curl</code> (en PowerShell el equivalente es <code>Invoke-WebRequest</code> o <code>curl.exe</code>). Así se comprueba que responden 200, cuánto tarda una solicitud aislada y que sin token la API responde 401. La contraseña y el token se ocultaron en la salida.</p>
{_evid("evidencias/k6/capturas/00-solicitudes-terminal.png", "Solicitudes a la API desde la terminal con curl")}

<h2>Prueba de k6</h2>
<p>Cada usuario virtual repite en ciclo la solicitud al endpoint elegido. Igual que en la práctica, entre una solicitud y la siguiente cada usuario espera 1 s (<code>sleep(1)</code>), lo que simula a una persona que usa el sistema. Para el endpoint de solicitudes, el token del administrador se obtiene una sola vez en <code>setup()</code>; por eso el total de solicitudes incluye una solicitud de login adicional.</p>
<pre>{e(open(RAIZ / "k6/prueba-api.js", encoding="utf-8").read().split("export function setup")[0].split("// Cuenta qué")[0].strip())}
…
export default function (datos) {{
  r = http.get(`${{BASE}}/api/convocatorias`)          // o /api/solicitudes con el token, o el POST de login
  check(r, {{ 'estado 200': (res) =&gt; res.status === 200 }})
  if (PAUSA &gt; 0) sleep(PAUSA)
}}</pre>
<p class="chico">Ejecución: <code>k6 run -e ENDPOINT=solicitudes -e VUS=50 -e DURACION=30s k6/prueba-api.js</code></p>

<h2>Resultados con los escenarios de la práctica (pausa de 1 s)</h2>
{_tabla_k6(P)}
{figura(g1, "Percentil 95 por escenario. El login sale de la escala de los otros dos endpoints.", sin_borde=True)}
{_evid("evidencias/k6/capturas/k6-login-50vu.png", "Salida de k6: login con 50 usuarios virtuales")}
{_evid("evidencias/k6/capturas/k6-solicitudes-50vu.png", "Salida de k6: solicitudes con 50 usuarios virtuales")}

<h3>Análisis</h3>
<ul>
<li><strong>Convocatorias y solicitudes</strong> se comportan casi igual con 1 que con 50 usuarios: unas 50 solicitudes por segundo con 50 VU, promedio de {ms(P['convocatorias'][3]['avg'])} y {ms(P['solicitudes'][3]['avg'])}, P95 por debajo de {ms(max(P['convocatorias'][3]['p95'], P['solicitudes'][3]['p95']) + 1)} y 0 % de errores. El backend usó como máximo {P['solicitudes'][3]['cpu1'][1]:.0f} % de su CPU: con esta carga está lejos de su límite.</li>
<li>El escenario de <strong>1 usuario</strong> tiene un máximo de {ms(P['convocatorias'][0]['max'])} y un promedio más alto que con 10 usuarios. Se debe al <em>calentamiento</em> de la JVM: las primeras solicitudes se ejecutan antes de que el compilador JIT optimice el código y de que el grupo de conexiones esté listo.</li>
<li><strong>El login es el punto débil.</strong> Con 1 usuario tarda {ms(lg[0]['avg'])} por solicitud (el costo de BCrypt). Con 20 usuarios el CPU del backend ya está al {lg[2]['cpu1'][1]:.0f} %, y con 50 usuarios el promedio sube a {ms(lg[3]['avg'])} (P95 de {ms(lg[3]['p95'])}). El sistema atendió {lg[3]['total']} solicitudes, menos que con 20 usuarios ({lg[2]['total']}), porque cada usuario pasó más tiempo esperando la respuesta que en la pausa.</li>
<li>En ningún escenario hubo errores: con más carga la API se vuelve más lenta, pero no falla.</li>
</ul>

<h2>Prueba complementaria: carga máxima (sin pausa)</h2>
<p>Para encontrar el límite real de una instancia se repitieron los cuatro escenarios <strong>sin pausa</strong>: cada usuario manda una solicitud en cuanto recibe la respuesta anterior (<code>PAUSA=0</code>).</p>
{_tabla_k6(M)}
<div class="dos-col">{figura(g2, "Rendimiento máximo de una instancia.", sin_borde=True)}{figura(g3, "Tiempo promedio bajo carga máxima.", sin_borde=True)}</div>
<h3>Análisis</h3>
<ul>
<li>Una sola instancia con 1 CPU atiende hasta <strong>{max(r['rps'] for r in cv):,.0f} solicitudes/s</strong> de convocatorias, <strong>{max(r['rps'] for r in so):,.0f}/s</strong> de solicitudes y solo <strong>{max(r['rps'] for r in ml):,.0f}/s</strong> de login.</li>
<li>Desde 10 usuarios el CPU del backend está al 100 %: <strong>pasar de 10 a 50 usuarios ya no aumenta las solicitudes por segundo</strong>, solo el tiempo de espera. El promedio de convocatorias sube de {ms(cv[1]['avg'])} a {ms(cv[3]['avg'])} y el del login de {ms(ml[1]['avg'])} a {ms(ml[3]['avg'])}. Es la ley de Little: con el servidor saturado, el tiempo de respuesta crece en proporción al número de usuarios que esperan.</li>
<li>El login se queda en unas 17 solicitudes/s con cualquier número de usuarios. Cada verificación BCrypt cuesta unos {ms(ml[0]['avg'])} de CPU, y 1 000 ms ÷ {ml[0]['avg']:.0f} ms ≈ {1000 / ml[0]['avg']:.0f} por segundo para 1 núcleo.</li>
<li>Bajo carga máxima, el P95 de convocatorias y solicitudes se acerca a 80–95 ms aunque la mediana se queda en pocos milisegundos. Lo más probable es que se deba al límite de 1 CPU del contenedor: cuando agota su cuota de CPU en un periodo de 100 ms, Linux lo pausa hasta el siguiente periodo, y las solicitudes que llegan en ese momento esperan.</li>
<li>PostgreSQL llegó a {max(r['cpupg'][1] for r in so):.0f} % de CPU con solicitudes (consulta con JOIN y 21 KB por respuesta), contra {max(r['cpupg'][1] for r in cv):.0f} % con convocatorias. La base de datos todavía tiene margen.</li>
<li><strong>0 % de errores en todos los escenarios</strong>, incluidos los de saturación.</li>
</ul>

<h2>Cuellos de botella identificados</h2>
{tabla(["#", "Cuello de botella", "Evidencia"], [
    ("1", "<strong>CPU del backend en el login</strong> (BCrypt)", f"17 solicitudes/s como máximo; 100 % de CPU desde 20 usuarios con pausa; promedio de {ms(lg[3]['avg'])} con 50 usuarios."),
    ("2", "<strong>Una sola instancia con 1 CPU</strong>", "Desde 10 usuarios sin pausa el CPU está al 100 % y las solicitudes por segundo no suben más: toda la carga extra se vuelve espera."),
    ("3", "<strong>Respuesta completa de <code>/api/solicitudes</code></strong>", f"21 KB por respuesta con solo 45 registros y 4 veces menos solicitudes/s que convocatorias; crecerá en proporción al número de solicitudes, porque no hay paginación."),
], ["5%", "35%", "60%"])}

<h2>Recomendaciones para mejorar el rendimiento</h2>
<ol>
<li><strong>Escalar horizontalmente el backend</strong> (dos o más instancias detrás de Nginx). Como la API no guarda sesión (JWT), cualquier instancia puede atender cualquier solicitud, y el trabajo de CPU, que es el cuello de botella, se reparte. Se implementó y midió en el entregable 8.</li>
<li><strong>Proteger y aligerar el login sin bajar la seguridad.</strong> Se conserva el costo de BCrypt, porque reducirlo facilitaría descifrar contraseñas robadas. A cambio: limitar los intentos por cuenta y por IP (requerimiento RP-02, que además frena ataques de fuerza bruta), aprovechar que el token dura 8 horas para no iniciar sesión en cada operación y, si hiciera falta, dar más CPU a la instancia.</li>
<li><strong>Paginar y cachear las consultas de lectura.</strong> Paginar <code>/api/solicitudes</code> (<code>?pagina=0&amp;tamano=20</code> con <code>Pageable</code> de Spring Data) para que el tamaño de la respuesta no crezca con la base. Cachear <code>/api/convocatorias</code>, que cambia muy poco, en memoria con Spring Cache o con encabezados HTTP <code>Cache-Control</code>/<code>ETag</code>. Ajustar el tamaño del grupo de conexiones (<code>DB_POOL</code>) según el número de instancias.</li>
</ol>
"""
    return documento("Reporte de rendimiento de la API REST", 7, c)


def _archivo(ruta, lenguaje=""):
    return f'<p class="chico"><strong>Archivo:</strong> <code>{e(ruta)}</code></p><pre>{e((RAIZ / ruta).read_text(encoding="utf-8").strip())}</pre>'


def balanceo():
    NV = [10, 20, 50]
    U = serie("nginx/comparacion-una", EPS, NV)
    D = serie("nginx/comparacion-dos", EPS, NV)
    sers = [("una", "1 instancia", "#9aa6a3"), ("dos", "2 instancias", "#1b5e52")]
    graf = {}
    for ep in EPS:
        graf[ep] = barras(f"nginx-rps-{ep}", f"{NOMBRE_EP[ep]}: solicitudes por segundo", "solicitudes / s", [f"{v} VU" for v in NV], sers,
                          {"una": [r["rps"] if r else None for r in U[ep]], "dos": [r["rps"] if r else None for r in D[ep]]}, ancho=520, alto=260)
    filas = []
    for ep in EPS:
        for u, d in zip(U[ep], D[ep]):
            if not (u and d):
                continue
            filas.append([f"<code>{NOMBRE_EP[ep].replace(' ', '<br>')}</code>" if u["vus"] == NV[0] else "", str(u["vus"]),
                          f"{u['rps']:,.1f}", f"{d['rps']:,.1f}", f"<strong>{d['rps'] / u['rps']:.2f}×</strong>",
                          ms(u["avg"]), ms(d["avg"]), ms(u["p95"]), ms(d["p95"]), f"{u['err']:.0f} % / {d['err']:.0f} %",
                          f"{d['b1']:,} / {d['b2']:,}"])
    tabla_comp = tabla(["Endpoint", "VU", "Sol./s (1 inst.)", "Sol./s (2 inst.)", "Mejora", "Prom. 1", "Prom. 2", "P95 1", "P95 2", "Errores 1 / 2", "Atendidas b-1 / b-2"],
                       filas, ["16%", "4%", "8%", "8%", "7%", "8%", "8%", "8%", "8%", "10%", "15%"], clase="compacta")
    lu, ld = U["login"][-1], D["login"][-1]
    cu, cd = U["convocatorias"][-1], D["convocatorias"][-1]
    su, sd = U["solicitudes"][-1], D["solicitudes"][-1]
    c = f"""
<h2>Objetivo y arquitectura</h2>
<p>Implementar balanceo de carga con Nginx para repartir las solicitudes HTTP entre <strong>dos instancias</strong> de la API Spring Boot del {PROYECTO}, que comparten una misma base de datos PostgreSQL, y comparar el comportamiento con una y con dos instancias. Toda la práctica se hizo en local con Docker Compose.</p>
<p><strong>Cliente → Nginx (:80) → Spring Boot instancia 1 y 2 (:8080) → PostgreSQL (:5432)</strong></p>
{figura("docs/diagramas/arquitectura-local.svg", "Arquitectura experimental local (detalle de componentes y puertos en el entregable 9).", sin_borde=True)}
<ul>
<li><strong>Escalamiento vertical</strong> es dar más recursos (CPU, RAM) a un mismo servidor; <strong>escalamiento horizontal</strong> es agregar más servidores iguales y repartir la carga entre ellos. Esta práctica aplica el horizontal.</li>
<li>Nginx funciona como <strong>proxy inverso</strong>: el cliente solo conoce <code>http://localhost</code>, y Nginx decide a qué instancia reenviar cada solicitud con el algoritmo <strong>round robin</strong> (por turnos).</li>
<li>Para que la comparación sea justa y repetible, cada instancia está limitada a <strong>1 CPU y 768 MB</strong>, como si fueran dos servidores pequeños.</li>
<li>Ambas instancias usan la misma base de datos y no guardan sesión: el usuario se identifica con un token JWT que cualquiera de las dos puede validar, porque comparten el secreto de firma.</li>
</ul>

<h2>Configuración</h2>
<h3>Nginx</h3>
{_archivo("infra/nginx/nginx.conf")}
<ul class="chico">
<li><code>upstream api_becas</code>: el grupo de servidores; sin otra indicación, Nginx usa round robin. <code>zone</code> comparte el turno y el estado entre los procesos de Nginx.</li>
<li><code>max_fails=1 fail_timeout=10s</code>: si una instancia falla una vez, se saca de la rotación durante 10 s; después Nginx la vuelve a probar.</li>
<li><code>proxy_next_upstream</code>: si la instancia elegida no responde, la misma solicitud se reintenta en la otra (el cliente no ve el error).</li>
<li><code>add_header X-Upstream</code> y el formato de registro <code>balanceo</code> identifican qué instancia atendió cada solicitud. El backend agrega además <code>X-Instancia</code> con el nombre de la instancia, que se lee de la variable de entorno <code>INSTANCIA</code>.</li>
</ul>
<p class="chico">Para la prueba con una sola instancia se usa <code>infra/nginx/nginx-una-instancia.conf</code>, igual pero sin <code>backend2</code> en el <code>upstream</code>; se elige con <code>NGINX_CONF=nginx-una-instancia.conf docker compose up -d nginx</code>.</p>
<h3>Docker Compose</h3>
{_archivo("docker-compose.yml")}
<p class="chico">Las contraseñas y el secreto del JWT se leen de un archivo <code>.env</code> que no se sube al repositorio (hay un <code>.env.example</code> sin valores reales).</p>

<h2>Dos instancias funcionando simultáneamente</h2>
{_evid("evidencias/nginx/capturas/00-contenedores.png", "docker compose ps: PostgreSQL, las dos instancias del backend (healthy) y Nginx")}

<h2>Distribución de solicitudes e identificación de la instancia</h2>
<p>Se enviaron 20 solicitudes seguidas a <code>http://localhost/api/salud</code> a través de Nginx. Cada respuesta indica qué instancia la atendió (<code>X-Instancia</code>) y a qué dirección la mandó Nginx (<code>X-Upstream</code>).</p>
{_evid("evidencias/nginx/capturas/01-distribucion.png", "Las solicitudes alternan entre backend-1 y backend-2 (round robin); el registro de Nginx confirma el upstream de cada una")}
<p>Durante las pruebas con k6 se contaron las respuestas de cada instancia con dos métricas personalizadas (<code>instancia_backend_1</code> e <code>instancia_backend_2</code>). La columna «Atendidas b-1 / b-2» de la tabla comparativa muestra que el reparto es prácticamente 50 % y 50 %.</p>

<h2>Prueba controlada al detener una instancia</h2>
<h3>Sin carga</h3>
{_evid("evidencias/nginx/capturas/02-detener-instancia.png", "Se detiene backend-2 con docker stop y se siguen enviando solicitudes; después se vuelve a encender")}
<ul>
<li><strong>Todas las solicitudes respondieron 200</strong>: la instancia 1 siguió atendiendo sola.</li>
<li>Cuando a Nginx le toca la instancia apagada, la conexión no se completa y espera el <code>proxy_connect_timeout</code> de 2 s. Después reintenta en backend-1 (en el campo <code>upstream</code> aparecen las dos direcciones) y saca a backend-2 de la rotación durante 10 s. Por eso una solicitud de cada ciclo de 10 s tarda unos 2 s.</li>
<li>Al volver a encender backend-2 y pasar los 10 s, Nginx lo reincorpora solo, sin reiniciar nada.</li>
</ul>
<h3>Con carga (k6, 20 usuarios)</h3>
{_evid("evidencias/nginx/capturas/03-caida-con-carga.png", "Prueba de k6 de 30 s con 20 usuarios; a los 10 s se detiene backend-2")}
<p>{_caida()}</p>

<h2 class="salto">Comparación del rendimiento: una contra dos instancias</h2>
<p>Se repitieron los escenarios de 10, 20 y 50 usuarios virtuales <strong>sin pausa</strong> (carga máxima), siempre a través de Nginx. Primero se corrieron con el <code>upstream</code> de una sola instancia y luego con las dos. Los endpoints son los mismos del entregable 7.</p>
{tabla_comp}
<div class="dos-col">{figura(graf["login"], "Login: la carga es de CPU (BCrypt) y se reparte entre las dos instancias.", sin_borde=True)}{figura(graf["solicitudes"], "Solicitudes (JOIN de 4 tablas).", sin_borde=True)}</div>
{figura(graf["convocatorias"], "Convocatorias (lectura simple).", ancho="62%", sin_borde=True)}

<h2>Análisis de resultados</h2>
<ul>
{_analisis_comp(U, D)}
</ul>

<h2>Escalabilidad y alta disponibilidad</h2>
<ul>
<li><strong>Escalabilidad:</strong> la capacidad de atender más usuarios aumentó agregando una instancia igual, sin cambiar el código. Esto es posible porque el backend <em>no guarda estado</em> (sesión con JWT, datos en PostgreSQL) y cualquier instancia puede atender a cualquier usuario. Para seguir creciendo bastaría agregar <code>backend3</code> al <code>upstream</code>.</li>
<li><strong>Alta disponibilidad:</strong> al detener una instancia el sistema siguió respondiendo, sin errores visibles para el usuario, gracias a <code>max_fails</code>, <code>fail_timeout</code> y <code>proxy_next_upstream</code>. Con una sola instancia, la misma caída habría dejado el sistema fuera de servicio.</li>
</ul>

<h2>Limitaciones</h2>
<ul>
<li><strong>Nginx y PostgreSQL siguen siendo puntos únicos de falla:</strong> si cae cualquiera de los dos, cae todo el sistema. En producción se usarían dos balanceadores (o uno administrado por la nube) y una base de datos con réplica.</li>
<li><strong>Todo corre en el mismo equipo:</strong> las dos instancias comparten el procesador físico, la memoria y el disco del anfitrión, y k6 también corre ahí. La mejora medida es la de pasar de 1 a 2 CPU asignados; con servidores separados podría ser distinta.</li>
<li><strong>La base de datos es compartida:</strong> con más instancias, la carga se traslada a PostgreSQL (más conexiones: 10 por instancia en el grupo HikariCP), que a la larga sería el siguiente cuello de botella.</li>
<li>Nginx de código abierto detecta una instancia caída solo cuando le manda tráfico (verificación pasiva). Por eso hay una solicitud lenta, de 2 s, cada vez que vuelve a probar la instancia apagada. Las verificaciones activas de salud requieren Nginx Plus u otra herramienta.</li>
<li>La arquitectura de producción en la nube usa <strong>una sola instancia</strong>, como pide el proyecto. Esta configuración de balanceo es experimental.</li>
</ul>
"""
    return documento("Reporte de balanceo de carga con Nginx", 8, c)


def _caida():
    f = RAIZ / "evidencias/nginx/03-caida-con-carga.json"
    if not f.exists():
        return "Resultado pendiente."
    m = json.load(open(f))["metrics"]
    tot = m["http_reqs"]["count"]; mal = m["http_req_failed"]["passes"]
    b1 = m.get("instancia_backend_1", {}).get("count", 0); b2 = m.get("instancia_backend_2", {}).get("count", 0)
    return (f"De <strong>{tot:,} solicitudes, {mal} fallaron ({100 * mal / tot:.2f} %)</strong>. backend-1 atendió {b1:,} y backend-2 {b2:,}: "
            f"backend-2 atendió solo durante los primeros 10 s, y desde que se apagó todo el tráfico pasó a backend-1. "
            f"El P95 fue de {ms(m['http_req_duration']['p(95)'])} y el máximo de {ms(m['http_req_duration']['max'])}: "
            "las pocas solicitudes que tocaron la instancia apagada esperaron el tiempo de conexión y se reintentaron en la otra.")


def _analisis_comp(U, D):
    out = []
    for ep in EPS:
        pares = [(u, d) for u, d in zip(U[ep], D[ep]) if u and d]
        if not pares:
            continue
        u, d = pares[-1]
        out.append(f"<li><strong>{NOMBRE_EP[ep]}</strong> con {u['vus']} usuarios: {u['rps']:,.0f} → {d['rps']:,.0f} solicitudes/s "
                   f"(<strong>{d['rps'] / u['rps']:.2f}×</strong>), promedio {ms(u['avg'])} → {ms(d['avg'])}, P95 {ms(u['p95'])} → {ms(d['p95'])}.</li>")
    from resultados import escenario
    lu, ld = U["login"][-1], D["login"][-1]
    su, sd = U["solicitudes"][-1], D["solicitudes"][-1]
    out.append(f"<li><strong>El login escala casi perfecto ({ld['rps'] / lu['rps']:.2f}×):</strong> su trabajo es solo CPU del backend (BCrypt) y no usa la base de datos ({max(r['cpupg'][1] for r in D['login']):.0f} % de CPU en PostgreSQL). Con dos instancias hay el doble de CPU para verificar contraseñas, y el promedio con 50 usuarios baja de {ms(lu['avg'])} a {ms(ld['avg'])}.</li>")
    out.append(f"<li><strong>Las consultas escalan menos ({sd['rps'] / su['rps']:.2f}× en solicitudes):</strong> las dos instancias siguen al 100 %, pero PostgreSQL pasa de {su['cpupg'][1]:.0f} % a {sd['cpupg'][1]:.0f} % de CPU, porque ahora recibe el doble de consultas. Además Nginx y k6 corren en el mismo equipo y también consumen CPU. El siguiente cuello de botella sería la base de datos.</li>")
    out.append("<li><strong>0 % de errores</strong> en todos los escenarios, con una y con dos instancias. El reparto de Nginx fue exacto: cada instancia atendió la mitad de las solicitudes (columna «Atendidas b-1 / b-2»).</li>")
    f1 = escenario("nginx/comparacion-dos/primera-ejecucion-jvm-fria", "convocatorias", 10)
    f2 = escenario("nginx/comparacion-dos/primera-ejecucion-jvm-fria", "solicitudes", 10)
    if f1 and f2:
        out.append(f"<li><strong>Observación (arranque en frío de la JVM):</strong> en la primera ejecución con dos instancias, los escenarios de 10 usuarios dieron solo {f1['rps']:,.0f} solicitudes/s en convocatorias y {f2['rps']:,.0f}/s en solicitudes, menos que con una instancia. backend-2 se había reiniciado minutos antes, en la prueba de caída, y estaba al {f1['cpu2'][1]:.0f} % de CPU mientras backend-1 estaba al {f1['cpu1'][1]:.0f} % atendiendo las mismas solicitudes: la JVM seguía compilando el código (JIT). Como el round robin reparte por igual, la instancia lenta frenó a todos los usuarios. Esos dos escenarios se repitieron con las instancias ya calientes; los resultados originales se conservan en <code>evidencias/nginx/comparacion-dos/primera-ejecucion-jvm-fria/</code>. <em>Lección:</em> después de arrancar una instancia conviene calentarla antes de mandarle carga completa, o usar un algoritmo como <code>least_conn</code>, que envía menos solicitudes a la instancia que va más lenta.</li>")
    return "\n".join(out)

def despliegue():
    pend = not (URL_FRONTEND and URL_BACKEND)
    aviso = ('<div class="nota"><strong>Estado:</strong> este documento se completa al terminar el despliegue. '
             'Los campos marcados como pendientes se llenan con las ligas reales y las capturas de <code>evidencias/nube/</code>.</div>') if pend else ""
    c = f"""
{aviso}
<h2>Enlaces del proyecto</h2>
{tabla(["Elemento", "Enlace", "Servicio"], [
    ("Aplicación (frontend React)", _url(URL_FRONTEND), "Vercel"),
    ("API REST (backend Spring Boot)", _url(URL_BACKEND), "Render"),
    ("Prueba rápida de la API", _url(URL_BACKEND and URL_BACKEND + "/api/salud"), "Render → responde estado y fecha"),
    ("Convocatorias (lectura pública)", _url(URL_BACKEND and URL_BACKEND + "/api/convocatorias"), "Render + Neon"),
    ("Repositorio Git", _url(URL_REPO), "GitHub"),
    ("Base de datos", "No tiene enlace público: solo el backend se conecta", "Neon"),
], ["30%", "45%", "25%"])}
<p class="chico">Las credenciales de acceso para la revisión se entregan en persona al docente; por indicación del proyecto no se incluyen contraseñas, tokens ni cadenas de conexión en ningún documento ni en el repositorio.</p>
<p class="chico"><strong>Nota sobre Render (plan gratuito):</strong> el servicio se suspende tras unos 15 minutos sin uso y la primera solicitud después de eso puede tardar alrededor de un minuto en responder. Antes de la demostración conviene abrir <code>/api/salud</code> para despertarlo.</p>

<h2>Evidencias del despliegue</h2>
<h3>1. Base de datos en Neon</h3>
{_evid("evidencias/nube/03-neon-tablas.png", "Neon: las 6 tablas creadas por Flyway más flyway_schema_history; la tabla beneficiarios muestra 16 registros escritos por el backend desplegado en Render")}
<h3>2. Backend en Render</h3>
{_evid("evidencias/nube/02-render-backend.png", "Servicio web en Render con estado «Live» (en línea)")}
{_evid("evidencias/nube/04-render-logs.png", "Registro del arranque en Render: conexión a Neon (PostgreSQL 18.7), Spring Boot iniciado en el puerto 10000, servicio en línea, administrador y datos de demostración creados")}
{_evid("evidencias/nube/05-render-variables.png", "Variables de entorno configuradas en Render (valores ocultos)")}
{_evid("evidencias/nube/06-api-salud.png", "Respuesta de /api/salud en la URL pública")}
<h3>3. Frontend en Vercel</h3>
{_evid("evidencias/nube/01-vercel-frontend.png", "Proyecto en Vercel: despliegue de producción en estado «Ready», con la vista previa de la pantalla de inicio de sesión")}
{_evid("evidencias/nube/07-app-login.png", "Panel del administrador en la aplicación publicada en Vercel: los indicadores se leen de Neon a través de la API en Render")}
<h3>4. Comunicación entre los componentes</h3>
{_evid("evidencias/nube/08a-app-revisar-solicitud.png", "El administrador revisa la solicitud #34 en la aplicación publicada")}
{_evid("evidencias/nube/08-app-operacion.png", "La solicitud #34 se aprueba y el estudiante pasa a ser beneficiario")}
{_evid("evidencias/nube/09-neon-consulta.png", "En el SQL Editor de Neon, la solicitud #34 aparece APROBADA con la hora exacta de la operación: frontend (Vercel) → backend (Render) → PostgreSQL (Neon)")}

<h2>Lista de verificación para la demostración</h2>
{tabla(["Punto de la demostración", "Cómo se muestra"], [
    ("1. Acceder a la aplicación en la nube", "Abrir la liga de Vercel e iniciar sesión."),
    ("2. Tres funcionalidades principales", "Administrador: crear convocatoria y aprobar o rechazar una solicitud. Estudiante: registrarse, enviar una solicitud y ver su estado."),
    ("3. Consulta o modificación en PostgreSQL", "Aprobar una solicitud crea el registro en <code>beneficiarios</code>; se consulta en el SQL Editor de Neon."),
    ("4. Arquitectura de producción", "Diagrama 2 del entregable 9."),
    ("5. Arquitectura experimental local", "Diagrama 1 del entregable 9 y <code>docker compose ps</code>."),
    ("6. Distribución con Nginx", "<code>pruebas/prueba-nginx.sh</code> o varias solicitudes a <code>http://localhost/api/salud</code>, que alternan entre backend-1 y backend-2."),
    ("7. Resultados de rendimiento", "Entregables 7 y 8."),
], ["38%", "62%"])}
"""
    return documento("Enlaces y evidencias del despliegue", 12, c, con_indice=False)


DOCS = {7: ("07_Reporte_de_rendimiento_API_REST", rendimiento), 8: ("08_Reporte_de_balanceo_de_carga_Nginx", balanceo), 9: ("09_Diagramas_de_arquitectura", arquitectura), 10: ("10_Matriz_de_trazabilidad", matriz),
        12: ("12_Enlaces_y_evidencias_del_despliegue", despliegue)}
