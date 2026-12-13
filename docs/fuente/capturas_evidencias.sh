#!/bin/bash
# Genera las capturas PNG de las evidencias de terminal (k6, curl, Nginx) a partir de las salidas reales guardadas.
# Uso: PLAYWRIGHT=<ruta a playwright/index.mjs> docs/fuente/capturas_evidencias.sh   (requiere node en el PATH)
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$RAIZ"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
PNG() { node docs/fuente/terminal_a_png.mjs "$@"; }
# Salida de k6 sin las líneas de avance intermedias (se queda la última)
k6limpio() { # $1 archivo, $2 comando mostrado
  { echo "\$ $2"; grep -vE '^(running \(|carga )' "$1"; grep -E '^carga .*✓' "$1" | tail -1; grep -E '^running \(' "$1" | tail -1; } > "$T/k6.txt"
}
mkdir -p evidencias/k6/capturas evidencias/nginx/capturas
PNG evidencias/k6/capturas/00-solicitudes-terminal.png "Terminal — solicitudes a la API con curl" evidencias/k6/00-solicitudes-terminal.txt
for ep in convocatorias solicitudes login; do
  k6limpio evidencias/k6/practica-pausa1/$ep-50vu.txt "k6 run -e ENDPOINT=$ep -e VUS=50 -e DURACION=30s -e PAUSA=1 k6/prueba-api.js"
  PNG evidencias/k6/capturas/k6-$ep-50vu.png "Terminal — Grafana k6: $ep, 50 usuarios virtuales" "$T/k6.txt"
done
k6limpio evidencias/k6/carga-maxima/login-50vu.txt "k6 run -e ENDPOINT=login -e VUS=50 -e DURACION=30s -e PAUSA=0 k6/prueba-api.js"
PNG evidencias/k6/capturas/k6-login-50vu-max.png "Terminal — Grafana k6: login sin pausa, 50 usuarios virtuales" "$T/k6.txt"
{ echo '$ docker compose ps'; tail -n +2 evidencias/nginx/00-contenedores.txt; } > "$T/ps.txt"
PNG evidencias/nginx/capturas/00-contenedores.png "Terminal — contenedores en ejecución" "$T/ps.txt"
{ echo '$ for i in $(seq 1 20); do curl -s -D - http://localhost/api/salud ...; done'; cat evidencias/nginx/01-distribucion.txt; } > "$T/d.txt"
PNG evidencias/nginx/capturas/01-distribucion.png "Terminal — distribución round robin a través de Nginx" "$T/d.txt"
PNG evidencias/nginx/capturas/02-detener-instancia.png "Terminal — detener backend-2 y volver a encenderlo" evidencias/nginx/02-detener-instancia.txt
k6limpio evidencias/nginx/03-caida-con-carga-k6.txt "k6 run -e BASE_URL=http://localhost -e ENDPOINT=convocatorias -e VUS=20 -e PAUSA=0.2 k6/prueba-api.js   # y a los 10 s: docker stop becas-backend-2"
{ cat evidencias/nginx/03-caida-con-carga.txt | head -1; tail -n +2 "$T/k6.txt" | grep -vE '^\s*(/|\\|\|)' ; } > "$T/c.txt"
PNG evidencias/nginx/capturas/03-caida-con-carga.png "Terminal — caída de una instancia durante la prueba de carga" "$T/c.txt"
