# Sistema de Becas Alimenticias

Aplicación web para administrar un programa de becas alimenticias: convocatorias, solicitudes de estudiantes, aprobación con control de cupo, padrón de beneficiarios y atención de derechos ARCO.

- **Frontend:** React 19 + Vite 8 (`frontend/`)
- **Backend:** Java 21 + Spring Boot 4.2 (Spring Security con JWT, Spring Data JPA, Flyway) (`backend/`)
- **Base de datos:** PostgreSQL 17
- **Infraestructura local:** Docker Compose con Nginx como balanceador de dos instancias (`docker-compose.yml`, `infra/nginx/`)
- **Pruebas de rendimiento:** Grafana k6 (`k6/`)

## Ejecutar en local con Docker

```bash
cp .env.example .env        # cambia contraseñas y JWT_SECRETO
docker compose up -d --build
```

| Servicio | Dirección |
|---|---|
| Aplicación (Nginx) | http://localhost |
| Backend instancia 1 / 2 | http://localhost:8081 · http://localhost:8082 |
| PostgreSQL (pgAdmin) | localhost:5433, base `sistema_becas` |

Con `DATOS_DEMO=true` se cargan 4 convocatorias, 60 estudiantes (`estudiante01@becas.demo` … `estudiante60@becas.demo`, contraseña `DEMO_CONTRASENA`) y 45 solicitudes. El administrador es `ADMIN_CORREO` / `ADMIN_CONTRASENA`.

## Ejecutar en local sin Docker (Windows / PowerShell)

```powershell
# Backend (crear antes la base sistema_becas en pgAdmin)
cd backend
$env:DB_URL="jdbc:postgresql://localhost:5432/sistema_becas"; $env:DB_USUARIO="postgres"; $env:DB_CONTRASENA="..."
$env:ADMIN_CORREO="admin@becas.local"; $env:ADMIN_CONTRASENA="..."
mvn spring-boot:run

# Frontend (otra terminal; si PowerShell bloquea npm, usar npm.cmd)
cd frontend
npm.cmd install
npm.cmd run dev           # http://localhost:5173
```

## Pruebas

- Funcionales de la API: `pruebas/prueba-funcional-api.sh` (P-01 a P-27).
- Rendimiento: `k6/correr-escenarios.sh http://localhost:8081 evidencias/k6/una-instancia convocatorias solicitudes login`.

## Despliegue en la nube

Vercel (frontend) + Render (backend, `render.yaml`) + Neon (PostgreSQL). Paso a paso en `docs/GUIA_DESPLIEGUE.md`.

## Documentación

Los entregables en PDF están en `docs/entregables/`. Sus fuentes (Python) y los diagramas, en `docs/fuente/` y `docs/diagramas/`.

## Seguridad

No se suben credenciales: `.env` está en `.gitignore`; todas las claves se pasan como variables de entorno.
