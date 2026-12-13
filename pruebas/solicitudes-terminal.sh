#!/bin/bash
# Entregable 7: solicitudes HTTP a la API desde la terminal (curl), antes de las pruebas de carga.
# Equivalente en PowerShell: Invoke-WebRequest / Measure-Command (ver docs/GUIA_DESPLIEGUE.md).
# Uso: pruebas/solicitudes-terminal.sh [BASE_URL]   (por defecto la instancia 1: http://localhost:8081)
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"; cd "$RAIZ"
set -a; source .env; set +a
B="${1:-http://localhost:8081}"
echo "\$ curl -s $B/api/salud"
curl -s "$B/api/salud"; echo; echo
echo "\$ curl -s -w '\\nHTTP %{http_code}  tiempo=%{time_total}s  bytes=%{size_download}\\n' $B/api/convocatorias | head -c 300"
curl -s -w '\nHTTP %{http_code}  tiempo=%{time_total}s  bytes=%{size_download}\n' "$B/api/convocatorias" > /tmp/conv.$$
head -c 300 /tmp/conv.$$; echo " …"; tail -1 /tmp/conv.$$; rm -f /tmp/conv.$$; echo
echo "\$ curl -s -X POST $B/api/auth/login -H 'Content-Type: application/json' -d '{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"********\"}'"
R=$(curl -s -w '\n%{http_code} %{time_total}' -X POST "$B/api/auth/login" -H 'Content-Type: application/json' -d "{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"$ADMIN_CONTRASENA\"}")
TOKEN=$(echo "$R" | head -1 | sed -E 's/.*"token":"([^"]+)".*/\1/')
echo "$R" | head -1 | sed -E 's/"token":"[^"]{12}[^"]*"/"token":"eyJ…(oculto)…"/'
echo "$R" | tail -1 | awk '{print "HTTP " $1 "  tiempo=" $2 "s"}'; echo
echo "\$ curl -s -H 'Authorization: Bearer <token>' $B/api/solicitudes | head -c 300"
curl -s -w '\nHTTP %{http_code}  tiempo=%{time_total}s  bytes=%{size_download}\n' -H "Authorization: Bearer $TOKEN" "$B/api/solicitudes" > /tmp/sol.$$
head -c 300 /tmp/sol.$$; echo " …"; tail -1 /tmp/sol.$$; rm -f /tmp/sol.$$; echo
echo "\$ curl -s -o /dev/null -w 'HTTP %{http_code}\\n' $B/api/solicitudes      # sin token"
curl -s -o /dev/null -w 'HTTP %{http_code}\n' "$B/api/solicitudes"; echo
echo "# 10 solicitudes seguidas a /api/convocatorias (tiempo de cada una)"
for i in $(seq 1 10); do curl -s -o /dev/null -w "%{http_code} %{time_total}s\n" "$B/api/convocatorias"; done
