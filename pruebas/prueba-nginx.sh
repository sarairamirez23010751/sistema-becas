#!/bin/bash
# Práctica 2 / entregable 8: balanceo de carga con Nginx y dos instancias de Spring Boot.
#  1) Distribución round robin   2) Detener una instancia (con y sin carga)   3) Comparar 1 contra 2 instancias con k6
# Uso (desde la raíz del proyecto, con docker compose arriba): pruebas/prueba-nginx.sh [carpeta-salida]
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"; cd "$RAIZ"
OUT="${1:-evidencias/nginx}"; mkdir -p "$OUT"
URL=http://localhost
calentar() { # JIT de la JVM: las instancias recién arrancadas son lentas al principio
  local tok; tok=$(curl -s -X POST "$URL/api/auth/login" -H 'Content-Type: application/json' -d "{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"$ADMIN_CONTRASENA\"}" | sed -E 's/.*"token":"([^"]+)".*/\1/')
  for i in $(seq 1 1500); do curl -s -o /dev/null "$URL/api/convocatorias"; curl -s -o /dev/null -H "Authorization: Bearer $tok" "$URL/api/solicitudes"; done
  for i in $(seq 1 40); do curl -s -o /dev/null -X POST "$URL/api/auth/login" -H 'Content-Type: application/json' -d "{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"$ADMIN_CONTRASENA\"}"; done
}
esperar_sano() { for i in $(seq 1 60); do [ "$(docker inspect -f '{{.State.Health.Status}}' "$1" 2>/dev/null)" = healthy ] && return 0; sleep 2; done; return 1; }
peticiones() { # $1 = cuántas
  for i in $(seq 1 "$1"); do
    curl -s -o /dev/null -D - "$URL/api/salud" -w 'HTTP %{http_code} t=%{time_total}s\n' | tr -d '\r' \
      | awk -v n="$i" '/^X-Instancia:/{inst=$2} /^X-Upstream:/{up=$2} /^HTTP [0-9]/{code=$2; t=$3} END{printf "%02d  HTTP %s  instancia=%s  upstream=%s  %s\n", n, code, inst, up, t}'
  done
}

set -a; source "$RAIZ/.env"; set +a
echo "== 0. Estado de los contenedores ($(date '+%F %T'))" | tee "$OUT/00-contenedores.txt"
docker compose ps --format 'table {{.Name}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}' | tee -a "$OUT/00-contenedores.txt"

echo; echo "== 1. Distribución: 20 solicitudes a $URL/api/salud" | tee "$OUT/01-distribucion.txt"
peticiones 20 | tee -a "$OUT/01-distribucion.txt"
echo "-- Conteo por instancia:" | tee -a "$OUT/01-distribucion.txt"
grep -o 'instancia=[^ ]*' "$OUT/01-distribucion.txt" | sort | uniq -c | tee -a "$OUT/01-distribucion.txt"
echo "-- Últimas líneas del registro de Nginx:" | tee -a "$OUT/01-distribucion.txt"
docker logs becas-nginx 2>&1 | grep 'GET /api/salud' | tail -8 | tee -a "$OUT/01-distribucion.txt"

echo; echo "== 2a. Detener backend-2 y seguir enviando solicitudes" | tee "$OUT/02-detener-instancia.txt"
docker stop becas-backend-2 | sed 's/^/detenido: /' | tee -a "$OUT/02-detener-instancia.txt"
docker compose ps --format 'table {{.Name}}\t{{.Status}}' | tee -a "$OUT/02-detener-instancia.txt"
peticiones 12 | tee -a "$OUT/02-detener-instancia.txt"
echo "-- Registro de errores de Nginx (intentos contra la instancia caída):" | tee -a "$OUT/02-detener-instancia.txt"
docker logs becas-nginx 2>&1 | grep -E '\[error\]|\[warn\]' | tail -4 | cut -c1-220 | tee -a "$OUT/02-detener-instancia.txt"
echo "-- Volver a encender backend-2" | tee -a "$OUT/02-detener-instancia.txt"
docker start becas-backend-2 >/dev/null; esperar_sano becas-backend-2 && echo "backend-2 sano otra vez ($(date +%T))" | tee -a "$OUT/02-detener-instancia.txt"
sleep 11   # pasa el fail_timeout de 10 s y Nginx lo vuelve a usar
peticiones 6 | tee -a "$OUT/02-detener-instancia.txt"

echo; echo "== 2b. Detener backend-2 a los 10 s de una prueba k6 de 20 usuarios (30 s)" | tee "$OUT/03-caida-con-carga.txt"
set -a; source .env; set +a
docker run --rm --network host --user "$(id -u):$(id -g)" -v "$RAIZ/k6:/scripts:ro" -v "$RAIZ/$OUT:/salida" \
  -e BASE_URL=$URL -e ENDPOINT=convocatorias -e VUS=20 -e DURACION=30s -e PAUSA=0.2 \
  -e ADMIN_CORREO="$ADMIN_CORREO" -e ADMIN_CONTRASENA="$ADMIN_CONTRASENA" \
  grafana/k6 run --summary-export /salida/03-caida-con-carga.json /scripts/prueba-api.js > "$OUT/03-caida-con-carga-k6.txt" 2>&1 &
K6=$!
sleep 10; echo "$(date +%T) docker stop becas-backend-2" | tee -a "$OUT/03-caida-con-carga.txt"; docker stop becas-backend-2 >/dev/null
wait $K6
grep -E "checks|http_req_failed|http_reqs|http_req_duration|instancia_backend" "$OUT/03-caida-con-carga-k6.txt" | tee -a "$OUT/03-caida-con-carga.txt"
docker start becas-backend-2 >/dev/null; esperar_sano becas-backend-2 && echo "backend-2 recuperado ($(date +%T))" | tee -a "$OUT/03-caida-con-carga.txt"

echo; echo "== 3. Comparación: una instancia contra dos (k6 por Nginx, sin pausa)"
for modo in una dos; do
  conf=nginx.conf; [ $modo = una ] && conf=nginx-una-instancia.conf
  NGINX_CONF=$conf docker compose up -d --force-recreate nginx >/dev/null 2>&1; sleep 3
  echo "-- $modo instancia(s): $conf · calentamiento $(date +%T)"; calentar; sleep 5
  PAUSA=0 NIVELES="${NIVELES:-10 20 50}" k6/correr-escenarios.sh $URL "$OUT/comparacion-$modo" convocatorias solicitudes login
done
NGINX_CONF=nginx.conf docker compose up -d --force-recreate nginx >/dev/null 2>&1
echo "== FIN $(date '+%F %T')"
