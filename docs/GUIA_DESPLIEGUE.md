# Guía de despliegue en la nube (Neon + Render + Vercel)

Orden: **1) base de datos → 2) backend → 3) frontend → 4) volver al backend para CORS**. Todo con planes gratuitos y la cuenta de GitHub donde está el repositorio. Tiempo aproximado: 40 minutos.

> No compartas contraseñas ni tokens en el reporte: en las capturas, tapa los valores secretos.

## 0. Subir el código a GitHub

```bash
cd SistemasBecas
git init
git add .
git commit -m "Sistema de Becas Alimenticias: versión final"
git branch -M main
git remote add origin https://github.com/<usuario>/sistema-becas.git
git push -u origin main
```

Verifica en GitHub que **no** aparezca el archivo `.env`.

## 1. PostgreSQL en Neon

1. Entra a https://neon.tech e inicia sesión con GitHub.
2. **New Project** → nombre `sistema-becas`, la versión de PostgreSQL que ofrezca (se usó la 18) y la región *AWS US East 2 (Ohio)*.
3. Se usa la base que crea Neon, `neondb`, en la rama `production` (la rama no va en la URL).
4. En **Connection Details** desactiva *Connection pooling* (Flyway necesita la conexión directa) y copia los datos:
   - host: `ep-xxxx-xxxx.us-east-2.aws.neon.tech`
   - usuario y contraseña
5. Arma la URL JDBC (no lleva usuario ni contraseña):
   `jdbc:postgresql://ep-xxxx-xxxx.c-8.us-east-2.aws.neon.tech/neondb?sslmode=require`
6. 📸 **Evidencia:** captura del proyecto en Neon (sin mostrar la contraseña).

## 2. Backend en Render

1. Entra a https://render.com con GitHub.
2. **New → Blueprint** y elige el repositorio: Render lee `render.yaml` y propone el servicio `sistema-becas-api` (Docker, plan Free).
   - Alternativa manual: **New → Web Service** → repositorio → *Root Directory* `backend` → *Runtime* Docker → *Instance type* Free → *Health Check Path* `/api/salud`.
3. Captura las variables de entorno:

   | Variable | Valor |
   |---|---|
   | `DB_URL` | la URL JDBC del paso 1.5 |
   | `DB_USUARIO` / `DB_CONTRASENA` | las de Neon |
   | `JWT_SECRETO` | la genera Render (o pon 48+ caracteres aleatorios) |
   | `CORS_ORIGENES` | por ahora `http://localhost:5173` (se cambia en el paso 4) |
   | `ADMIN_CORREO` / `ADMIN_CONTRASENA` | las del administrador (contraseña de 8+ con letras y números) |
   | `DATOS_DEMO` | `true` |
   | `DEMO_CONTRASENA` | contraseña de los estudiantes de prueba (**mínimo 8 caracteres**; si es más corta, el backend no crea los datos de demostración) |
   | `INSTANCIA` | `render-1` |

4. **Create / Deploy**. El primer despliegue tarda de 5 a 10 minutos (compila con Maven dentro de Docker).
5. Cuando diga *Live*, abre `https://sistema-becas-api.onrender.com/api/salud`: debe responder `{"estado":"OK","instancia":"render-1",…}`.
6. 📸 **Evidencias:** panel del servicio en estado *Live*, pestaña *Logs* con `Started BackendApplication` y `Administrador inicial creado`, y la respuesta de `/api/salud` en el navegador.

## 3. Frontend en Vercel

1. Entra a https://vercel.com con GitHub → **Add New → Project** → importa el repositorio.
2. *Root Directory*: `frontend`. *Framework Preset*: Vite (lo detecta solo). Build: `npm run build`, Output: `dist`.
3. *Environment Variables*: `VITE_API_URL` = `https://sistema-becas-api.onrender.com` (la URL de Render, **sin** `/` al final).
4. **Deploy**. Al terminar te da una URL como `https://sistema-becas.vercel.app`.
5. 📸 **Evidencia:** pantalla de despliegue exitoso de Vercel.

## 4. Permitir el frontend en CORS

1. En Render → servicio → *Environment* → cambia `CORS_ORIGENES` a la URL de Vercel, por ejemplo `https://sistema-becas.vercel.app` (puedes dejar también `http://localhost:5173` separado por coma).
2. Guarda: Render vuelve a desplegar solo.

## 5. Verificar que todo se comunica

1. Abre la URL de Vercel e inicia sesión como administrador → debe mostrar los indicadores.
2. Aprueba una solicitud pendiente.
3. En la consola SQL de Neon ejecuta:
   ```sql
   SELECT id_solicitud, estado, fecha_resolucion FROM solicitudes WHERE estado = 'APROBADA' ORDER BY fecha_resolucion DESC LIMIT 3;
   SELECT count(*) FROM beneficiarios WHERE estado = 'ACTIVO';
   ```
   Debe aparecer la solicitud que aprobaste: así se demuestra que el frontend (Vercel) habla con el backend (Render) y este con PostgreSQL (Neon).
4. En el navegador abre DevTools → *Network*, repite una acción y verifica que la petición va a `https://…onrender.com/api/…` con respuesta 200 y el encabezado `X-Instancia: render-1`.
5. 📸 **Evidencias:** pantalla de la app en la URL de Vercel, la consulta en Neon y la pestaña Network.

## 6. Anotar los enlaces

Llena la tabla de enlaces de `docs/entregables/12_Enlaces_y_evidencias_del_despliegue` (o pásale los enlaces a Claude para regenerar el PDF):

| Componente | URL |
|---|---|
| Frontend (Vercel) | |
| Backend (Render) | |
| Salud del backend | …/api/salud |
| Repositorio (GitHub) | |

## 7. Guardar las capturas con estos nombres

Guárdalas en `evidencias/nube/` con estos nombres exactos: así entran solas al PDF del entregable 12 (y al 9) cuando se regenera. Antes de guardarlas, tapa contraseñas, tokens y cadenas de conexión.

| Archivo | Qué muestra |
|---|---|
| `01-vercel-frontend.png` | Proyecto en Vercel con el despliegue en «Ready» |
| `02-render-backend.png` | Servicio en Render en estado «Live» |
| `03-neon-tablas.png` | Tablas en Neon (Tables) |
| `04-render-logs.png` | Logs de Render con `Started BackendApplication` |
| `05-render-variables.png` | Variables de entorno en Render (valores ocultos) |
| `06-api-salud.png` | `/api/salud` abierto en el navegador |
| `07-app-login.png` | La app en la URL de Vercel con la sesión iniciada |
| `08-app-operacion.png` | Una operación que guarda datos (aprobar una solicitud, crear una convocatoria) |
| `09-neon-consulta.png` | La consulta del paso 5.3 en el SQL Editor de Neon |

## Antes de la demostración

- Render (gratis) **se duerme** a los 15 minutos sin uso: abre `/api/salud` unos minutos antes para despertarlo (la primera respuesta puede tardar ~1 minuto).
- Si al iniciar sesión aparece «No hay conexión con el servidor», revisa `VITE_API_URL` en Vercel y `CORS_ORIGENES` en Render (deben coincidir exactamente con las URL, con `https://`).
