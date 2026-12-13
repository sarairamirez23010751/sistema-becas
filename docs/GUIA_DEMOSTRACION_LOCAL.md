# Guía de la demostración local (arquitectura experimental con Nginx)

Para los puntos 5 y 6 de la demostración: mostrar la arquitectura local y la distribución de solicitudes entre las dos instancias. Se prepara **en casa, con buen internet**, el día anterior: la primera construcción descarga las imágenes y las dependencias de Maven (unos 1.5 GB).

Requisitos: Linux con Docker (o Windows/macOS con Docker Desktop), unos 3 GB de RAM libres y los puertos 80, 8081, 8082 y 5433 libres en el equipo.

## 1. Instalar Docker (CachyOS / Arch, con root)

```bash
sudo pacman -S --needed docker docker-compose docker-buildx
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"     # después cerrar sesión y volver a entrar
docker compose version              # comprobar
```

Revertir: `sudo pacman -Rns docker docker-compose docker-buildx && sudo gpasswd -d "$USER" docker`.

> Si pacman da error 404 al descargar, primero hay que actualizar el sistema (`sudo pacman -Syu`).

## 2. Obtener el proyecto y configurarlo

```bash
git clone <URL del repositorio> sistema-becas
cd sistema-becas
cp .env.example .env
nano .env     # poner contraseñas propias y un JWT_SECRETO de 32+ caracteres
```

`.env` no se sube a GitHub ni se muestra en la presentación.

## 3. Levantar todo

```bash
docker compose up -d --build        # la primera vez tarda de 5 a 10 min
docker compose ps                   # backend-1 y backend-2 deben decir (healthy)
```

La aplicación queda en http://localhost. Los puertos solo se abren en `127.0.0.1`, así que no se ven desde la red de la escuela.

## 4. Durante la demostración

| Qué mostrar | Comando |
|---|---|
| Los 4 contenedores | `docker compose ps` |
| Reparto round robin | `for i in $(seq 1 10); do curl -s http://localhost/api/salud; echo; done` (alterna `backend-1` / `backend-2`) |
| Registro de Nginx | `docker logs --tail 10 becas-nginx` (campo `instancia=`) |
| Detener una instancia | `docker stop becas-backend-2` y repetir el `for`: todo responde con `backend-1` |
| Recuperarla | `docker start becas-backend-2` y, unos 15 s después, repetir el `for` |
| Todo el recorrido con evidencias | `pruebas/prueba-nginx.sh evidencias/nginx-demo` (unos 15 minutos con la comparación; para una demo corta basta con los comandos de arriba) |

En el navegador: abrir http://localhost, iniciar sesión, abrir DevTools → Network y ver el encabezado `X-Instancia` de las respuestas de `/api/…`.

## 5. Al terminar

```bash
docker compose down          # apaga; los datos se quedan en el volumen
docker compose down -v       # apaga y BORRA la base de datos local
```

## Si algo falla

- **`port is already allocated`:** otro programa usa ese puerto. Hay que detenerlo o cambiar `NGINX_PUERTO` en `.env` (por ejemplo, 8088) y entrar a http://localhost:8088.
- **Un backend no llega a `healthy`:** revisar `docker compose logs backend1`. Lo más común es un `.env` incompleto (falta `JWT_SECRETO` o tiene menos de 32 caracteres).
- **Plan B:** los entregables 7 y 8 traen las capturas de las ejecuciones reales.
