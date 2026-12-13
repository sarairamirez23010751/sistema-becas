"""Datos compartidos por todos los documentos (una sola fuente para que sean congruentes)."""

PROYECTO = "Sistema de Becas Alimenticias"
AUTORA = "Solano Ramírez Miriam Sarai"
NUM_CONTROL = "23010751"
MATERIA = "Desarrollo de Aplicaciones Web"
DOCENTE = "Mario Andrés Paredes Valverde"
HORARIO = "14:00 – 15:00 h"
CARRERA = "Ingeniería Informática"
SEMESTRE = "7.º"
INSTITUTO = "Instituto Tecnológico de Orizaba"
FECHA = "14 de diciembre de 2026"

# ---------------------------------------------------------------- Usuarios
TIPOS_USUARIO = [
    ("Visitante", "Persona sin sesión.", "Consultar convocatorias, leer el aviso de privacidad, enviar mensajes de contacto o de derechos ARCO y registrarse como estudiante."),
    ("Estudiante (ESTUDIANTE)", "Alumno del instituto que crea su cuenta con su número de control.", "Ver convocatorias abiertas, enviar solicitudes, consultar su estado, cancelar solicitudes pendientes, ver su beneficio y actualizar su perfil."),
    ("Administrador (ADMIN)", "Personal de la Coordinación de Becas.", "Gestionar convocatorias, revisar, aprobar o rechazar solicitudes, administrar beneficiarios, estudiantes y cuentas de administrador, atender mensajes y consultar indicadores."),
]

# ---------------------------------------------------------------- Requerimientos funcionales
# id, nombre, descripción, actor, componente React, endpoint(s), tablas, pruebas, resultado
RF = [
    ("RF-01", "Registro de estudiante", "El estudiante crea su cuenta con nombre, correo, contraseña, número de control, carrera, semestre, promedio y teléfono opcional; debe aceptar el aviso de privacidad.",
     "Visitante", "Registro.jsx", "POST /api/auth/registro", "usuarios, estudiantes", "P-07 (datos no válidos → 400), P-08 (registro válido → 201), P-09 (correo duplicado → 409); captura 04", "Correcto"),
    ("RF-02", "Inicio de sesión", "El usuario entra con correo y contraseña; el sistema responde con un token JWT válido por 8 horas.",
     "Todos", "Login.jsx, AuthContext.jsx", "POST /api/auth/login", "usuarios", "P-01 (credenciales correctas → 200), P-02 (incorrectas → 401); capturas 01–03", "Correcto"),
    ("RF-03", "Control de acceso por rol", "Cada pantalla y endpoint se habilita según el rol (ADMIN o ESTUDIANTE); sin token se responde 401 y sin permiso 403.",
     "Todos", "RutaProtegida.jsx, Layout.jsx", "Todos (SecurityConfig)", "usuarios (rol)", "P-03 (sin token → 401), P-06 (estudiante a /api/usuarios → 403), P-24 (token falso → 401); captura 25", "Correcto"),
    ("RF-04", "Perfil y cierre de sesión", "El usuario consulta sus datos de cuenta y cierra sesión.",
     "Todos", "Perfil.jsx, Layout.jsx", "GET /api/auth/perfil", "usuarios", "Captura 24; prueba manual de cerrar sesión", "Correcto"),
    ("RF-05", "Administración de usuarios", "El administrador lista, crea (solo administradores), edita, activa/desactiva y elimina cuentas.",
     "Administrador", "Usuarios.jsx", "GET/POST /api/usuarios · GET/PUT/DELETE /api/usuarios/{id}", "usuarios", "P-04 (lista sin contraseñas), P-26 (edición PUT); captura 16", "Correcto"),
    ("RF-06", "Gestión de estudiantes", "El administrador consulta, busca y edita los datos escolares de los estudiantes.",
     "Administrador", "Estudiantes.jsx", "GET /api/estudiantes · GET/PUT /api/estudiantes/{id}", "estudiantes, usuarios", "Captura 11; prueba manual de edición", "Correcto"),
    ("RF-07", "Actualización del perfil propio", "El estudiante corrige sus datos (derecho de rectificación).",
     "Estudiante", "Perfil.jsx, Estudiantes.jsx (FormEstudiante)", "GET/PUT /api/estudiantes/mi-perfil", "estudiantes, usuarios", "Captura 24; prueba manual", "Correcto"),
    ("RF-08", "Gestión de convocatorias", "El administrador crea, edita, cierra y elimina convocatorias (tipo de apoyo, periodo, cupo y promedio mínimo).",
     "Administrador", "Convocatorias.jsx (FormConvocatoria)", "POST /api/convocatorias · PUT/DELETE /api/convocatorias/{id}", "convocatorias", "P-23 (no elimina si tiene solicitudes → 409); capturas 12 y 18", "Correcto"),
    ("RF-09", "Consulta de convocatorias", "Cualquier persona consulta las convocatorias; el estudiante ve solo las abiertas y si ya se postuló.",
     "Visitante, Estudiante", "Convocatorias.jsx", "GET /api/convocatorias[?abiertas=true] · GET /api/convocatorias/{id}", "convocatorias", "P-10; captura 21; prueba de carga k6 (endpoint simple)", "Correcto"),
    ("RF-10", "Envío de solicitud de beca", "El estudiante envía su solicitud con motivo, ingreso familiar y dependientes, respetando las reglas RN-01 a RN-04.",
     "Estudiante", "Convocatorias.jsx (FormSolicitud)", "POST /api/solicitudes", "solicitudes, estudiantes, convocatorias", "P-11 (→ 201), P-12 (duplicada → 409), P-13 (cerrada → 409); captura 22", "Correcto"),
    ("RF-11", "Seguimiento de solicitudes propias", "El estudiante consulta el estado de sus solicitudes y cancela las pendientes.",
     "Estudiante", "Solicitudes.jsx (MisSolicitudes), Inicio.jsx", "GET /api/solicitudes/mias · PUT /api/solicitudes/{id}/cancelar", "solicitudes", "Captura 23; prueba manual de cancelación", "Correcto"),
    ("RF-12", "Revisión de solicitudes", "El administrador lista las solicitudes con filtro por estado y ve el detalle.",
     "Administrador", "Solicitudes.jsx (SolicitudesAdmin)", "GET /api/solicitudes[?estado=] · GET /api/solicitudes/{id}", "solicitudes, estudiantes, usuarios, convocatorias", "P-18; capturas 13 y 14; prueba de carga k6 (endpoint complejo)", "Correcto"),
    ("RF-13", "Aprobación de solicitud", "Al aprobar, la solicitud cambia a APROBADA y se crea el beneficiario, sin rebasar el cupo (bloqueo de fila).",
     "Administrador", "Solicitudes.jsx (Revision)", "PUT /api/solicitudes/{id}/aprobar", "solicitudes, beneficiarios, convocatorias", "P-15 (→ APROBADA), P-16 (aprobar dos veces → 409), P-17 (beneficio visible)", "Correcto"),
    ("RF-14", "Rechazo de solicitud", "El administrador rechaza indicando el motivo (obligatorio).",
     "Administrador", "Solicitudes.jsx (Revision)", "PUT /api/solicitudes/{id}/rechazar", "solicitudes", "P-14 (sin motivo → 409); captura 14b", "Correcto"),
    ("RF-15", "Administración de beneficiarios", "El administrador consulta los beneficiarios y da de baja con motivo (se conserva el historial).",
     "Administrador", "Beneficiarios.jsx", "GET /api/beneficiarios · PUT /api/beneficiarios/{id}/baja", "beneficiarios", "Captura 15; prueba manual de baja", "Correcto"),
    ("RF-16", "Consulta del beneficio propio", "El estudiante ve si es beneficiario y la vigencia del apoyo.",
     "Estudiante", "Inicio.jsx (InicioEstudiante)", "GET /api/beneficiarios/mios", "beneficiarios, solicitudes", "P-17; captura 20", "Correcto"),
    ("RF-17", "Panel de indicadores", "El administrador ve totales (estudiantes, convocatorias abiertas, solicitudes por estado, beneficiarios, mensajes) y la ocupación del cupo.",
     "Administrador", "Inicio.jsx (InicioAdmin)", "GET /api/estadisticas", "todas", "P-19; captura 10", "Correcto"),
    ("RF-18", "Contacto y derechos ARCO", "Cualquier persona envía dudas, quejas o solicitudes ARCO desde un formulario público.",
     "Visitante, Estudiante", "Contacto.jsx", "POST /api/contacto", "mensajes_contacto", "P-22 (→ 201); captura 06", "Correcto"),
    ("RF-19", "Atención de mensajes", "El administrador consulta los mensajes y los marca como atendidos.",
     "Administrador", "Mensajes.jsx", "GET /api/contacto · PUT /api/contacto/{id}/atendido", "mensajes_contacto", "Captura 17", "Correcto"),
    ("RF-20", "Aviso de privacidad", "El sistema publica el aviso de privacidad y guarda la aceptación con fecha al registrarse.",
     "Visitante", "Privacidad.jsx, Registro.jsx", "(incluido en POST /api/auth/registro)", "usuarios (acepto_privacidad, fecha_aceptacion_privacidad)", "P-07 (sin aceptar → 400); captura 05", "Correcto"),
]

# Requerimientos identificados que todavía NO se implementan
PENDIENTES = [
    ("RP-01", "Recuperación de contraseña por correo", "Alta", "No implementado: requiere un servicio de correo (SMTP) y tokens de un solo uso."),
    ("RP-02", "Límite de intentos de inicio de sesión", "Alta", "No implementado: hoy no hay bloqueo temporal tras varios intentos fallidos."),
    ("RP-03", "Bitácora de auditoría de acciones administrativas", "Alta", "No implementado: no se registra quién aprobó, rechazó o dio de baja."),
    ("RP-04", "Carga de documentos comprobantes", "Media", "No implementado: el ingreso familiar se declara sin comprobante digital."),
    ("RP-05", "Descarga de datos personales y eliminación de cuenta por el propio usuario", "Media", "Parcial: la rectificación existe (Mi perfil); acceso, cancelación y oposición se atienden por el formulario de contacto, no de forma automática."),
    ("RP-06", "Notificaciones por correo al cambiar el estado de la solicitud", "Media", "No implementado."),
    ("RP-07", "Paginación y búsqueda del lado del servidor", "Media", "No implementado: las listas se devuelven completas (ver reporte de rendimiento)."),
]

# ---------------------------------------------------------------- Reglas de negocio
RN = [
    ("RN-01", "Solo se aceptan solicitudes en convocatorias con estado ABIERTA y con la fecha actual dentro del periodo (fecha_inicio a fecha_fin)."),
    ("RN-02", "El promedio del estudiante debe ser mayor o igual al promedio mínimo de la convocatoria."),
    ("RN-03", "Un estudiante solo puede enviar una solicitud por convocatoria (restricción UNIQUE en la base de datos)."),
    ("RN-04", "Toda solicitud nace con estado PENDIENTE."),
    ("RN-05", "Solo se aprueban, rechazan o cancelan solicitudes PENDIENTES."),
    ("RN-06", "No se aprueba una solicitud si los beneficiarios activos de la convocatoria ya igualan el cupo. La fila de la convocatoria se bloquea (SELECT … FOR UPDATE) para que aprobaciones simultáneas no rebasen el cupo."),
    ("RN-07", "Al aprobar se crea el beneficiario con vigencia de 6 meses a partir de la fecha de aprobación."),
    ("RN-08", "Para rechazar es obligatorio escribir las observaciones (mínimo 10 caracteres), que el estudiante puede ver."),
    ("RN-09", "La baja de un beneficiario conserva el registro con su motivo y libera el lugar del cupo."),
    ("RN-10", "No se elimina una convocatoria que ya tiene solicitudes; se debe cerrar."),
    ("RN-11", "El cupo de una convocatoria no puede ser menor que sus beneficiarios activos."),
    ("RN-12", "Los estudiantes se registran solos; el administrador solo crea cuentas de administrador. Debe quedar al menos un administrador, nadie puede eliminarse ni desactivarse a sí mismo y el rol de una cuenta no cambia."),
    ("RN-13", "El registro exige aceptar el aviso de privacidad; se guarda la fecha de aceptación."),
    ("RN-14", "Una cuenta desactivada no puede iniciar sesión."),
    ("RN-15", "El estudiante solo puede ver y cancelar sus propias solicitudes."),
    ("RN-16", "Correo y número de control son únicos; el número de control tiene 8 dígitos."),
]

# ---------------------------------------------------------------- Requerimientos no funcionales
RNF = [
    ("RNF-01", "Seguridad", "Contraseñas con BCrypt; autenticación con JWT firmado (HS256, 8 h); autorización por rol en cada endpoint; CORS limitado a los orígenes del frontend; secretos solo en variables de entorno."),
    ("RNF-02", "Rendimiento", "Con 20 usuarios simultáneos, las consultas principales deben responder con P95 menor a 500 ms y menos de 1 % de errores (medido con k6)."),
    ("RNF-03", "Escalabilidad", "El backend no guarda sesión (stateless), de modo que puede ejecutarse en varias instancias detrás de un balanceador."),
    ("RNF-04", "Usabilidad", "Interfaz en español, navegación según el rol, mensajes de error claros junto a cada campo y confirmación antes de acciones destructivas."),
    ("RNF-05", "Accesibilidad", "Criterios WCAG 2.1 nivel AA: etiquetas en todos los campos, contraste mínimo 4.5:1, uso completo con teclado, foco visible, mensajes anunciados por lectores de pantalla y enlace «Saltar al contenido»."),
    ("RNF-06", "Diseño adaptable", "La interfaz funciona desde 360 px de ancho (celular) hasta escritorio."),
    ("RNF-07", "Integridad de datos", "Llaves primarias y foráneas, restricciones UNIQUE y CHECK en PostgreSQL, y operaciones compuestas dentro de transacciones."),
    ("RNF-08", "Privacidad", "Aviso de privacidad, consentimiento registrado, datos mínimos y la API nunca devuelve contraseñas."),
    ("RNF-09", "Mantenibilidad", "Arquitectura en capas (controlador, servicio, repositorio), DTO, migraciones versionadas con Flyway y control de versiones con Git."),
    ("RNF-10", "Portabilidad", "El backend y el frontend se empaquetan con Docker; la configuración depende solo de variables de entorno."),
]

# ---------------------------------------------------------------- Endpoints
# método, ruta, acceso, descripción, códigos
ENDPOINTS = [
    ("GET", "/", "Público", "Mensaje de bienvenida", "200"),
    ("GET", "/api/salud", "Público", "Estado del servicio e instancia que responde", "200"),
    ("POST", "/api/auth/registro", "Público", "Registro de estudiante (devuelve token)", "201, 400, 409"),
    ("POST", "/api/auth/login", "Público", "Inicio de sesión (devuelve token)", "200, 400, 401"),
    ("GET", "/api/auth/perfil", "Autenticado", "Datos de la cuenta en sesión", "200, 401"),
    ("GET", "/api/usuarios", "ADMIN", "Lista de usuarios", "200, 401, 403"),
    ("GET", "/api/usuarios/{id}", "ADMIN", "Detalle de usuario", "200, 404"),
    ("POST", "/api/usuarios", "ADMIN", "Crear administrador", "201, 400, 409"),
    ("PUT", "/api/usuarios/{id}", "ADMIN", "Editar usuario / activar o desactivar", "200, 400, 404, 409"),
    ("DELETE", "/api/usuarios/{id}", "ADMIN", "Eliminar usuario", "204, 404, 409"),
    ("GET", "/api/estudiantes", "ADMIN", "Lista de estudiantes", "200"),
    ("GET", "/api/estudiantes/{id}", "ADMIN", "Detalle de estudiante", "200, 404"),
    ("PUT", "/api/estudiantes/{id}", "ADMIN", "Editar estudiante", "200, 400, 404"),
    ("GET", "/api/estudiantes/mi-perfil", "ESTUDIANTE", "Perfil escolar propio", "200"),
    ("PUT", "/api/estudiantes/mi-perfil", "ESTUDIANTE", "Actualizar perfil propio", "200, 400"),
    ("GET", "/api/convocatorias", "Público", "Lista (?abiertas=true para solo abiertas)", "200"),
    ("GET", "/api/convocatorias/{id}", "Público", "Detalle de convocatoria", "200, 404"),
    ("POST", "/api/convocatorias", "ADMIN", "Crear convocatoria", "201, 400, 409"),
    ("PUT", "/api/convocatorias/{id}", "ADMIN", "Editar o cerrar convocatoria", "200, 400, 404, 409"),
    ("DELETE", "/api/convocatorias/{id}", "ADMIN", "Eliminar convocatoria sin solicitudes", "204, 404, 409"),
    ("GET", "/api/solicitudes", "ADMIN", "Lista (?estado=PENDIENTE|APROBADA|…)", "200"),
    ("GET", "/api/solicitudes/{id}", "ADMIN", "Detalle de solicitud", "200, 404"),
    ("GET", "/api/solicitudes/mias", "ESTUDIANTE", "Solicitudes propias", "200"),
    ("POST", "/api/solicitudes", "ESTUDIANTE", "Enviar solicitud", "201, 400, 404, 409"),
    ("PUT", "/api/solicitudes/{id}/aprobar", "ADMIN", "Aprobar y crear beneficiario", "200, 404, 409"),
    ("PUT", "/api/solicitudes/{id}/rechazar", "ADMIN", "Rechazar con observaciones", "200, 404, 409"),
    ("PUT", "/api/solicitudes/{id}/cancelar", "ESTUDIANTE", "Cancelar solicitud propia pendiente", "200, 404, 409"),
    ("GET", "/api/beneficiarios", "ADMIN", "Lista de beneficiarios", "200"),
    ("GET", "/api/beneficiarios/mios", "ESTUDIANTE", "Beneficio propio", "200"),
    ("PUT", "/api/beneficiarios/{id}/baja", "ADMIN", "Dar de baja con motivo", "200, 400, 404, 409"),
    ("POST", "/api/contacto", "Público", "Enviar mensaje de contacto / ARCO", "201, 400"),
    ("GET", "/api/contacto", "ADMIN", "Lista de mensajes", "200"),
    ("PUT", "/api/contacto/{id}/atendido", "ADMIN", "Marcar mensaje como atendido", "200, 404"),
    ("GET", "/api/estadisticas", "ADMIN", "Indicadores del panel", "200"),
]

# ---------------------------------------------------------------- Despliegue (los llena Sarai al desplegar; None = pendiente)
URL_FRONTEND = None   # p. ej. "https://sistema-becas.vercel.app"
URL_BACKEND = None    # p. ej. "https://sistema-becas-api.onrender.com"
URL_REPO = None       # p. ej. "https://github.com/<usuario>/sistema-becas"
REGION_NEON = None    # p. ej. "AWS us-east-1"
