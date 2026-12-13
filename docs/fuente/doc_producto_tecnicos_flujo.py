"""Entregables 1 (requisitos del producto), 2 (requisitos técnicos) y 3 (flujo de aplicación)."""
from datos import *
from plantilla import documento, tabla, figura, e


def requisitos_producto():
    c = f"""
<h2>Introducción</h2>
<p>Este documento describe qué hace el <strong>{PROYECTO}</strong> y qué funcionalidades ofrece en su versión final. Sirve como referencia para el diseño, la implementación, las pruebas y la matriz de trazabilidad: cada requerimiento tiene un identificador (RF, RNF, RN) que se usa en los demás entregables.</p>
<p>El sistema apoya a la Coordinación de Becas del {INSTITUTO} en la administración de un programa de becas alimenticias (comedor, desayunos, despensas y vales de alimentos): publicar convocatorias, recibir y evaluar solicitudes y llevar el control de los beneficiarios.</p>

<h2>Objetivo del sistema</h2>
<p><strong>Objetivo general.</strong> Digitalizar el proceso de las becas alimenticias, desde la publicación de la convocatoria hasta la asignación y el seguimiento del apoyo, con la información almacenada de forma segura en PostgreSQL.</p>
<p><strong>Objetivos específicos.</strong></p>
<ul>
<li>Permitir que los estudiantes se registren, consulten convocatorias y envíen su solicitud sin trámites en papel.</li>
<li>Dar a la Coordinación de Becas una herramienta para revisar, aprobar o rechazar solicitudes respetando el cupo de cada convocatoria.</li>
<li>Mantener un padrón de beneficiarios con su vigencia y su historial de bajas.</li>
<li>Proteger los datos personales y socioeconómicos de los estudiantes (aviso de privacidad, contraseñas cifradas y acceso por rol).</li>
<li>Ofrecer un canal de atención para dudas, quejas y derechos ARCO.</li>
</ul>
<p><strong>Alcance.</strong> El sistema cubre el registro de estudiantes, la autenticación, las convocatorias, las solicitudes, los beneficiarios, los mensajes de contacto y un panel de indicadores. No incluye la entrega física del apoyo, pagos ni integración con el sistema escolar del instituto (los datos escolares los captura el propio estudiante).</p>

<h2>Tipos de usuarios</h2>
{tabla(["Tipo de usuario", "Descripción", "Qué puede hacer"], [(f"<strong>{a}</strong>", b, c) for a, b, c in TIPOS_USUARIO], ["22%", "28%", "50%"])}

<h2>Funcionalidades disponibles</h2>
{tabla(["Módulo", "Funcionalidades", "Usuarios"], [
    ("Acceso", "Registro de estudiante con aviso de privacidad, inicio y cierre de sesión, perfil.", "Todos"),
    ("Inicio (panel)", "Administrador: indicadores y ocupación del cupo por convocatoria. Estudiante: estado de su beneficio y solicitudes recientes.", "Todos"),
    ("Estudiantes", "Lista con búsqueda por nombre, número de control o carrera; edición de datos escolares.", "Administrador"),
    ("Convocatorias", "Crear, editar, cerrar y eliminar (si no tiene solicitudes). El estudiante ve las abiertas y solicita.", "Administrador, Estudiante"),
    ("Solicitudes", "Revisión con filtro por estado, aprobación (crea beneficiario) y rechazo con observaciones. El estudiante ve y cancela las suyas.", "Administrador, Estudiante"),
    ("Beneficiarios", "Padrón con vigencia; baja con motivo conservando el historial.", "Administrador"),
    ("Usuarios", "Alta de administradores, edición, activación/desactivación y eliminación de cuentas.", "Administrador"),
    ("Contacto y ARCO", "Formulario público de dudas, quejas y derechos ARCO; bandeja para marcarlos como atendidos.", "Todos / Administrador"),
], ["18%", "62%", "20%"])}

<h2>Requerimientos funcionales</h2>
{tabla(["ID", "Requerimiento", "Descripción", "Actor"], [(f"<strong>{r[0]}</strong>", r[1], r[2], r[3]) for r in RF], ["8%", "20%", "55%", "17%"])}

<h2>Reglas de negocio</h2>
<p>Las reglas se validan en el backend (servicios de Spring Boot) y, cuando es posible, también con restricciones en PostgreSQL, para que se cumplan aunque alguien llame a la API sin usar la interfaz.</p>
{tabla(["ID", "Regla"], [(f"<strong>{a}</strong>", b) for a, b in RN], ["9%", "91%"])}

<h2>Requerimientos no funcionales</h2>
{tabla(["ID", "Atributo", "Requerimiento"], [(f"<strong>{a}</strong>", b, c) for a, b, c in RNF], ["10%", "16%", "74%"])}

<h2>Requerimientos pendientes</h2>
<p>Requerimientos identificados durante el análisis de desarrollo responsable (entregable 6) que <strong>no forman parte de la versión actual</strong>:</p>
{tabla(["ID", "Requerimiento", "Prioridad", "Situación"], [(f"<strong>{a}</strong>", b, f'<span class="etq {p.lower()}">{p}</span>', s) for a, b, p, s in PENDIENTES], ["9%", "33%", "10%", "48%"])}

<h2>Glosario</h2>
{tabla(["Término", "Significado"], [
    ("Convocatoria", "Publicación de un apoyo alimenticio con periodo de registro, cupo y requisitos."),
    ("Solicitud", "Petición de un estudiante para recibir el apoyo de una convocatoria."),
    ("Beneficiario", "Estudiante cuya solicitud fue aprobada; tiene un apoyo vigente."),
    ("Cupo", "Número máximo de beneficiarios activos de una convocatoria."),
    ("Derechos ARCO", "Acceso, Rectificación, Cancelación y Oposición sobre los datos personales."),
    ("JWT", "JSON Web Token: credencial firmada que el frontend envía en cada petición."),
], ["22%", "78%"])}
"""
    return documento("Documento de requisitos del producto", 1, c)


def requisitos_tecnicos():
    c = f"""
<h2>Arquitectura general</h2>
<p>La aplicación sigue una arquitectura cliente-servidor de tres capas. El <strong>frontend</strong> (React) se ejecuta en el navegador y consume una <strong>API REST</strong> (Spring Boot), que aplica las reglas de negocio y guarda la información en <strong>PostgreSQL</strong>. La comunicación usa JSON sobre HTTP(S) y la autenticación es por token JWT, por lo que el backend no guarda sesiones y puede ejecutarse en varias instancias.</p>
{tabla(["Capa", "Responsabilidad", "Tecnología"], [
    ("Presentación", "Pantallas, formularios, validación inmediata, navegación por rol.", "React 19 + Vite 8"),
    ("Aplicación", "Endpoints REST, seguridad, validación (Bean Validation), reglas de negocio, transacciones.", "Java 21 + Spring Boot 4.2"),
    ("Persistencia", "Tablas, relaciones y restricciones de integridad; migraciones versionadas.", "PostgreSQL (17 en local, 18 en Neon) + Flyway"),
], ["18%", "55%", "27%"])}
<p>En el backend, cada módulo se organiza en paquetes por responsabilidad: <code>controller</code> (endpoints), <code>service</code> (reglas de negocio), <code>repository</code> (acceso a datos con Spring Data JPA), <code>model</code> (entidades JPA), <code>dto</code> (datos de entrada y salida), <code>config</code> (seguridad, CORS, datos iniciales) y <code>exception</code> (manejo centralizado de errores).</p>

<h2>Tecnologías del frontend</h2>
{tabla(["Tecnología", "Versión", "Uso"], [
    ("React", "19.3.1", "Biblioteca de interfaz basada en componentes."),
    ("Vite", "8.4.2", "Servidor de desarrollo y empaquetado para producción."),
    ("React Router DOM", "7.18.7", "Navegación entre pantallas (rutas públicas y protegidas)."),
    ("lucide-react", "1.91.0", "Íconos SVG accesibles."),
    ("Fetch API", "nativa", "Peticiones HTTP a la API (src/api.js)."),
    ("CSS propio", "—", "Sistema de diseño con variables CSS (src/styles.css), sin frameworks."),
    ("ESLint", "10.17.0", "Revisión estática del código (reglas de React Hooks)."),
], ["25%", "13%", "62%"])}

<h2>Tecnologías del backend</h2>
{tabla(["Tecnología", "Versión", "Uso"], [
    ("Java (Eclipse Temurin)", "21 LTS", "Lenguaje y máquina virtual."),
    ("Spring Boot", "4.2.0", "Configuración automática y servidor embebido."),
    ("Spring Web MVC", "7.1.0", "Controladores REST."),
    ("Apache Tomcat (embebido)", "11.0.27", "Servidor HTTP donde se ejecuta la API."),
    ("Spring Data JPA + Hibernate", "4.2.0 / 7.4.15", "Mapeo objeto-relacional y repositorios."),
    ("Spring Security", "7.2.0", "Autenticación, autorización por rol, CORS, BCrypt."),
    ("OAuth2 Resource Server + Nimbus JOSE", "10.9.1", "Emisión y validación de tokens JWT (HS256)."),
    ("Hibernate Validator (Jakarta Validation)", "9.1.6", "Validación de DTO con anotaciones (@NotBlank, @Email…)."),
    ("Flyway", "12.11.0", "Migraciones versionadas del esquema de base de datos."),
    ("Jackson", "3.1.8", "Conversión JSON."),
    ("Maven", "3.9", "Dependencias, compilación y empaquetado (.jar)."),
], ["35%", "17%", "48%"])}

<h2>Gestor de base de datos</h2>
<p><strong>PostgreSQL</strong> (controlador JDBC 42.7.14): versión 18 en Neon para producción (base <code>neondb</code>) y versión 17 en local (base <code>sistema_becas</code>); el sistema funciona igual con ambas. El esquema no lo genera Hibernate: lo crea Flyway con el script <code>V1__esquema_inicial.sql</code> y Hibernate solo lo valida al arrancar (<code>ddl-auto=validate</code>), lo que garantiza que el código y la base coincidan. Para administrarla se usa <strong>pgAdmin 4</strong>.</p>

<h2>Bibliotecas y dependencias principales</h2>
<h3>Backend (pom.xml)</h3>
<pre>spring-boot-starter-webmvc          spring-boot-starter-data-jpa
spring-boot-starter-validation      spring-boot-starter-security
spring-boot-starter-oauth2-resource-server
spring-boot-starter-flyway          flyway-database-postgresql
postgresql (runtime)                spring-boot-starter-test (pruebas)</pre>
<h3>Frontend (package.json)</h3>
<pre>dependencies:    react, react-dom, react-router-dom, lucide-react
devDependencies: vite, @vitejs/plugin-react, eslint, @eslint/js,
                 eslint-plugin-react-hooks, eslint-plugin-react-refresh, globals</pre>

<h2>Herramientas de desarrollo</h2>
{tabla(["Herramienta", "Uso"], [
    ("Visual Studio Code", "Edición del código del frontend y backend."),
    ("Git y GitHub", "Control de versiones y repositorio del proyecto."),
    ("Maven / npm", "Gestión de dependencias y ejecución del backend y frontend."),
    ("pgAdmin 4", "Conexión, consulta y administración de PostgreSQL."),
    ("Docker y Docker Compose", "Contenedores para PostgreSQL, dos instancias del backend y Nginx (práctica de balanceo)."),
    ("Nginx", "Servidor web del frontend y balanceador de carga local."),
    ("Grafana k6", "Pruebas de rendimiento de la API (1, 10, 20 y 50 usuarios virtuales)."),
    ("curl / PowerShell (Invoke-RestMethod)", "Solicitudes manuales a los endpoints desde la terminal."),
    ("Navegador (Chrome/Edge/Firefox) y DevTools", "Pruebas de la interfaz, red y diseño adaptable."),
], ["32%", "68%"])}

<h2>Servicios de alojamiento</h2>
{tabla(["Componente", "Producción (nube)", "Local"], [
    ("Frontend React", "Vercel (sitio estático en CDN, HTTPS automático)", "Vite (puerto 5173) o Nginx en Docker (puerto 80)"),
    ("Backend Spring Boot", "Render, Web Service con el Dockerfile del backend (una instancia)", "Maven (puerto 8080) o 2 contenedores (8081 y 8082)"),
    ("PostgreSQL", "Neon (PostgreSQL administrado, conexión con SSL)", "PostgreSQL local / contenedor postgres:17-alpine (puerto 5433)"),
], ["22%", "42%", "36%"])}
<div class="nota">Los tres servicios tienen plan gratuito. En el plan gratuito de Render el backend se suspende tras unos minutos sin uso y la primera petición después tarda en responder mientras arranca; conviene abrir la aplicación unos minutos antes de la demostración.</div>

<h2>Configuración necesaria para ejecutar el proyecto</h2>
<h3>Variables de entorno del backend</h3>
{tabla(["Variable", "Ejemplo / valor local", "Descripción"], [
    ("DB_URL", "jdbc:postgresql://localhost:5432/sistema_becas", "Cadena JDBC (en Neon se agrega ?sslmode=require)."),
    ("DB_USUARIO / DB_CONTRASENA", "becas / (secreto)", "Credenciales de PostgreSQL."),
    ("JWT_SECRETO", "(mínimo 32 caracteres)", "Clave para firmar los tokens. Generar con <code>openssl rand -base64 48</code>."),
    ("JWT_HORAS", "8", "Vigencia del token."),
    ("CORS_ORIGENES", "http://localhost:5173", "Orígenes del frontend permitidos, separados por coma."),
    ("ADMIN_CORREO / ADMIN_CONTRASENA", "admin@becas.local / (secreto)", "Administrador inicial (solo si no existe ninguno)."),
    ("DATOS_DEMO / DEMO_CONTRASENA", "true / (secreto)", "Carga 4 convocatorias, 60 estudiantes y 45 solicitudes de prueba."),
    ("INSTANCIA", "backend-1", "Nombre que aparece en el encabezado X-Instancia."),
    ("PORT", "8080", "Puerto HTTP (Render lo asigna)."),
], ["27%", "33%", "40%"])}
<h3>Variable del frontend</h3>
<p><code>VITE_API_URL</code>: URL del backend (local <code>http://localhost:8080</code>; detrás de Nginx se deja vacía; en producción, la URL pública de Render). Se fija al compilar.</p>
<h3>Ejecución local sin Docker (Windows, PowerShell)</h3>
<pre># 1. Base de datos: crear la base sistema_becas en pgAdmin 4
# 2. Backend
cd backend
$env:DB_URL="jdbc:postgresql://localhost:5432/sistema_becas"; $env:DB_USUARIO="postgres"; $env:DB_CONTRASENA="..."
$env:ADMIN_CORREO="admin@becas.local"; $env:ADMIN_CONTRASENA="..."; $env:DATOS_DEMO="true"; $env:DEMO_CONTRASENA="..."
mvn spring-boot:run                      # API en http://localhost:8080
# 3. Frontend (en otra terminal; si PowerShell bloquea npm.ps1, usar npm.cmd)
cd frontend
npm.cmd install
npm.cmd run dev                          # interfaz en http://localhost:5173</pre>
<h3>Ejecución con Docker Compose (arquitectura con Nginx)</h3>
<pre>cp .env.example .env      # cambiar contraseñas y secreto
docker compose up -d --build
# Aplicación: http://localhost   ·  backend-1: :8081  ·  backend-2: :8082  ·  PostgreSQL: :5433</pre>
<h3>Estructura del repositorio</h3>
<pre>SistemasBecas/
├── backend/                 Spring Boot (pom.xml, Dockerfile)
│   └── src/main/java/com/sistemabecas/backend/
│       ├── controller/  service/  repository/  model/  dto/  config/  exception/
│   └── src/main/resources/  application.properties, db/migration/V1__esquema_inicial.sql
├── frontend/                React + Vite (package.json, Dockerfile)
│   └── src/  api.js, App.jsx, components/, pages/, context/, styles.css
├── infra/nginx/             nginx.conf (2 instancias), nginx-una-instancia.conf
├── k6/                      prueba-api.js, correr-escenarios.sh
├── docker-compose.yml  ·  .env.example  ·  render.yaml
└── docs/                    entregables PDF, diagramas y fuentes</pre>

<h2>Endpoints de la API</h2>
{tabla(["Método", "Ruta", "Acceso", "Descripción", "Códigos"], [(f"<strong>{m}</strong>", f"<code>{e(r)}</code>", a, d, c) for m, r, a, d, c in ENDPOINTS], ["9%", "33%", "13%", "31%", "14%"])}
<p class="chico">Los errores siempre devuelven el mismo formato JSON: <code>{{fecha, estado, error, mensaje, ruta, campos}}</code>; <code>campos</code> detalla los errores de validación por campo. Nunca se devuelven trazas ni consultas SQL.</p>
"""
    return documento("Documento de requisitos técnicos", 2, c)


def flujo_aplicacion():
    pantallas = [
        ("Iniciar sesión", "/login", "Público", "Formulario de correo y contraseña; enlace a registro.", "Login.jsx"),
        ("Registro", "/registro", "Público", "Datos de acceso, datos escolares y aceptación del aviso de privacidad.", "Registro.jsx"),
        ("Aviso de privacidad", "/privacidad", "Público", "Responsable, datos, finalidades, seguridad, derechos ARCO, conservación.", "Privacidad.jsx"),
        ("Contacto", "/contacto", "Público", "Formulario de dudas, quejas y derechos ARCO.", "Contacto.jsx"),
        ("Inicio", "/app", "Ambos", "Admin: indicadores y ocupación. Estudiante: beneficio vigente y solicitudes recientes.", "Inicio.jsx"),
        ("Convocatorias", "/app/convocatorias", "Ambos", "Tarjetas de convocatorias; admin: crear/editar/eliminar; estudiante: solicitar.", "Convocatorias.jsx"),
        ("Solicitudes", "/app/solicitudes", "Ambos", "Admin: tabla con filtros y modal de revisión. Estudiante: «Mis solicitudes».", "Solicitudes.jsx"),
        ("Estudiantes", "/app/estudiantes", "ADMIN", "Tabla con búsqueda y modal de edición.", "Estudiantes.jsx"),
        ("Beneficiarios", "/app/beneficiarios", "ADMIN", "Tabla del padrón y modal de baja.", "Beneficiarios.jsx"),
        ("Usuarios", "/app/usuarios", "ADMIN", "Tabla de cuentas, modal de alta/edición y confirmación de eliminación.", "Usuarios.jsx"),
        ("Mensajes", "/app/mensajes", "ADMIN", "Tarjetas de mensajes de contacto.", "Mensajes.jsx"),
        ("Mi perfil", "/app/perfil", "Ambos", "Datos de la cuenta; el estudiante edita sus datos escolares.", "Perfil.jsx"),
        ("Página no encontrada", "*", "Público", "Mensaje y enlace al inicio.", "NoEncontrada.jsx"),
    ]
    acciones = [
        ("Iniciar sesión", "Entrar · Ir a registro", "POST /api/auth/login"),
        ("Registro", "Crear cuenta · Leer aviso (pestaña nueva)", "POST /api/auth/registro"),
        ("Contacto", "Enviar mensaje", "POST /api/contacto"),
        ("Convocatorias (admin)", "Nueva · Editar · Eliminar (con confirmación)", "POST, PUT, DELETE /api/convocatorias"),
        ("Convocatorias (estudiante)", "Solicitar beca (modal)", "POST /api/solicitudes"),
        ("Solicitudes (admin)", "Filtrar por estado · Revisar · Aprobar · Rechazar", "GET /api/solicitudes, PUT …/aprobar, …/rechazar"),
        ("Mis solicitudes", "Cancelar solicitud pendiente (con confirmación)", "PUT /api/solicitudes/{id}/cancelar"),
        ("Estudiantes", "Buscar · Editar", "GET, PUT /api/estudiantes"),
        ("Beneficiarios", "Dar de baja (motivo obligatorio)", "PUT /api/beneficiarios/{id}/baja"),
        ("Usuarios", "Nuevo administrador · Editar · Activar/desactivar · Eliminar", "POST, PUT, DELETE /api/usuarios"),
        ("Mensajes", "Marcar como atendido", "PUT /api/contacto/{id}/atendido"),
        ("Mi perfil", "Guardar cambios (estudiante) · Cerrar sesión", "PUT /api/estudiantes/mi-perfil"),
    ]
    c = f"""
<h2>Pantallas y secciones</h2>
<p>La interfaz tiene cuatro páginas públicas y una zona privada (<code>/app</code>) con un menú lateral cuyo contenido depende del rol. Todas las pantallas privadas comparten la barra superior (logotipo, nombre y rol del usuario), el menú lateral (secciones, «Mi perfil» y «Cerrar sesión») y el pie de página con los enlaces al aviso de privacidad y a contacto.</p>
{tabla(["Pantalla", "Ruta", "Rol", "Secciones / contenido", "Componente"], [(f"<strong>{a}</strong>", f"<code>{b}</code>", c, d, f"<code>{x}</code>") for a, b, c, d, x in pantallas], ["15%", "17%", "9%", "41%", "18%"])}

<h2>Navegación entre pantallas</h2>
{figura("docs/diagramas/navegacion.svg", "Figura 1. Diagrama de navegación por rol.", sin_borde=True)}
<ul>
<li>Al entrar a <code>/</code>, el usuario va a <code>/login</code> si no tiene sesión o a <code>/app</code> si ya la tiene.</li>
<li><code>RutaProtegida</code> impide abrir <code>/app</code> sin sesión (redirige a <code>/login</code> y, al entrar, regresa a la página pedida) y regresa a <code>/app</code> a un estudiante que intenta abrir una pantalla de administrador.</li>
<li>Si el token vence, la API responde 401 y el frontend cierra la sesión con el aviso «Tu sesión expiró».</li>
<li>En pantallas menores a 900 px, el menú lateral se oculta y se abre con el botón de menú.</li>
</ul>

<h2>Acciones disponibles</h2>
{tabla(["Pantalla", "Acciones del usuario", "Petición a la API"], [(f"<strong>{a}</strong>", b, f"<code>{e(x)}</code>") for a, b, x in acciones], ["24%", "42%", "34%"])}

<h2>Flujos principales</h2>
<h3>F1. Registro de estudiante</h3>
<ol><li>El visitante abre «Regístrate» y llena datos de acceso y escolares.</li>
<li>Marca «He leído y acepto el aviso de privacidad».</li>
<li>El frontend valida (correo, contraseña de 8+ caracteres con letra y número, confirmación, número de control de 8 dígitos, semestre 1–14, promedio 0–100).</li>
<li>Se envía <code>POST /api/auth/registro</code>; el backend vuelve a validar, revisa que correo y número de control no existan, cifra la contraseña con BCrypt y guarda usuario y estudiante en una transacción.</li>
<li>Responde 201 con el token; el estudiante entra directo a su inicio.</li></ol>
<p><em>Alternos:</em> datos no válidos → 400 y los errores se muestran junto a cada campo; correo o número de control repetido → 409 con mensaje.</p>
<h3>F2. Inicio de sesión</h3>
<p>Ver el diagrama de secuencia de la figura 2. Si las credenciales no coinciden se responde 401 con «Correo o contraseña incorrectos» (no se revela cuál de los dos falló); si la cuenta está desactivada, 401 con un mensaje que indica comunicarse con la coordinación.</p>
<h3>F3. Solicitud de beca</h3>
<ol><li>El estudiante abre «Convocatorias»; solo ve las abiertas y en cada tarjeta un botón según su situación: «Solicitar beca», «Ya enviaste tu solicitud» o «Abre el …».</li>
<li>En el modal escribe el motivo (20+ caracteres), el ingreso familiar mensual y los dependientes.</li>
<li>El backend aplica RN-01 a RN-04 y guarda la solicitud como PENDIENTE (figura 3).</li>
<li>El estudiante ve el folio y el estado en «Mis solicitudes»; mientras siga pendiente puede cancelarla.</li></ol>
<h3>F4. Revisión, aprobación y rechazo</h3>
<ol><li>El administrador abre «Solicitudes» (filtro «Pendientes» por defecto) y pulsa «Revisar».</li>
<li>El modal muestra los datos del estudiante y de la solicitud.</li>
<li><strong>Aprobar:</strong> el backend bloquea la convocatoria, verifica el cupo, cambia la solicitud a APROBADA y crea el beneficiario con vigencia de 6 meses (figura 4).</li>
<li><strong>Rechazar:</strong> exige observaciones de 10 caracteres o más; la solicitud pasa a RECHAZADA y el estudiante ve las observaciones.</li></ol>
<p><em>Alternos:</em> sin cupo → 409 «La convocatoria ya no tiene cupo»; solicitud ya resuelta → 409.</p>
<h3>F5. Baja de beneficiario</h3>
<p>En «Beneficiarios», el administrador pulsa el ícono de baja, escribe el motivo y confirma; el registro queda con estado BAJA (se conserva) y el lugar del cupo queda libre.</p>
<h3>F6. Contacto y derechos ARCO</h3>
<p>Cualquier persona llena el formulario (tipo: duda, queja, derechos ARCO u otro); se guarda en <code>mensajes_contacto</code> y se muestra el plazo de respuesta. El administrador lo ve en «Mensajes» y lo marca como atendido después de responder por correo.</p>
<h3>F7. Gestión de convocatorias</h3>
<p>El administrador crea o edita una convocatoria (título, descripción, tipo de apoyo, fechas, cupo, promedio mínimo y estado). No se permite una fecha de cierre anterior a la de inicio, ni un cupo menor a los beneficiarios activos; una convocatoria con solicitudes no se elimina, se cierra.</p>

<h2>Diagramas de secuencia</h2>
{figura("docs/diagramas/secuencia-login.svg", "Figura 2. Secuencia del inicio de sesión.", sin_borde=True)}
{figura("docs/diagramas/secuencia-solicitud.svg", "Figura 3. Secuencia del envío de una solicitud de beca.", sin_borde=True)}
{figura("docs/diagramas/secuencia-aprobar.svg", "Figura 4. Secuencia de la aprobación de una solicitud (con control de cupo).", sin_borde=True)}
"""
    return documento("Documento de flujo de aplicación", 3, c)
