#!/bin/bash
# Corre k6 (imagen grafana/k6 en Docker) con 1, 10, 20 y 50 usuarios virtuales por endpoint
# y registra el uso de CPU de los contenedores del backend durante cada escenario.
# Uso: k6/correr-escenarios.sh <BASE_URL> <carpeta-salida> <endpoints...>
#   Ej.: k6/correr-escenarios.sh http://localhost:8081 evidencias/k6/practica1 convocatorias solicitudes login
# Variables opcionales: DURACION (30s), PAUSA (1), NIVELES ("1 10 20 50")
set -euo pipefail
BASE="$1"; SALIDA="$2"; shift 2
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
set -a; source "$RAIZ/.env"; set +a
mkdir -p "$RAIZ/$SALIDA"
for ep in "$@"; do
  for vus in ${NIVELES:-1 10 20 50}; do
    nombre="${ep}-${vus}vu"
    echo "=== $nombre (pausa ${PAUSA:-1}s) contra $BASE ==="
    # Muestreo de CPU y memoria cada 2 s mientras corre la prueba
    ( while true; do docker stats --no-stream --format '{{.Name}},{{.CPUPerc}},{{.MemUsage}}' becas-backend-1 becas-backend-2 becas-postgres 2>/dev/null | sed "s/^/$(date +%T),/"; sleep 2; done ) > "$RAIZ/$SALIDA/${nombre}-recursos.csv" &
    MUESTREO=$!
    docker run --rm --network host --user "$(id -u):$(id -g)" \
      -v "$RAIZ/k6:/scripts:ro" -v "$RAIZ/$SALIDA:/salida" \
      -e BASE_URL="$BASE" -e ENDPOINT="$ep" -e VUS="$vus" -e DURACION="${DURACION:-30s}" -e PAUSA="${PAUSA:-1}" \
      -e ADMIN_CORREO="$ADMIN_CORREO" -e ADMIN_CONTRASENA="$ADMIN_CONTRASENA" \
      -e K6_WEB_DASHBOARD=true -e K6_WEB_DASHBOARD_EXPORT="/salida/${nombre}-reporte.html" -e K6_WEB_DASHBOARD_PORT=-1 \
      grafana/k6 run --summary-export "/salida/${nombre}.json" /scripts/prueba-api.js \
      > "$RAIZ/$SALIDA/${nombre}.txt" 2>&1 || echo "k6 terminó con código $? (umbral o error)"
    kill $MUESTREO 2>/dev/null || true
    tail -32 "$RAIZ/$SALIDA/${nombre}.txt" | grep -E "http_reqs|http_req_duration|http_req_failed|checks" || true
    sleep 5
  done
done
