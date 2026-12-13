#!/bin/bash
# Pruebas funcionales de la API REST (P-01 a P-27) con curl.
# Uso: B=http://localhost ADMIN_CORREO=... ADMIN_CONTRASENA=... DEMO_CONTRASENA=... pruebas/prueba-funcional-api.sh
B=${B:-http://localhost:8080}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
OK=0; FALLA=0
j() { python3 -c "import json,sys; d=json.load(open('$TMP/r.json')); print($1)" 2>/dev/null; }
req() { curl -s -o "$TMP/r.json" -w "%{http_code}" "$@"; }
prueba() { # id, descripcion, esperado, obtenido, detalle
  if [ "$3" == "$4" ]; then r="OK"; OK=$((OK+1)); else r="FALLA"; FALLA=$((FALLA+1)); fi
  printf "%-5s %-62s esperado=%-4s obtenido=%-4s %-5s %s\n" "$1" "$2" "$3" "$4" "$r" "$5"
}
SUF=$(date +%H%M%S); NC="2399${SUF:0:4}"; CORREO="prueba$SUF@becas.demo"
H='Content-Type: application/json'
echo "Pruebas funcionales · $(date '+%Y-%m-%d %H:%M:%S') · API: $B"
echo "-----------------------------------------------------------------------------------------------------------"
c=$(req -X POST $B/api/auth/login -H "$H" -d "{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"$ADMIN_CONTRASENA\"}"); TA=$(j "d['token']")
prueba P-01 "Login de administrador con credenciales correctas" 200 $c "rol=$(j "d['usuario']['rol']")"
c=$(req -X POST $B/api/auth/login -H "$H" -d "{\"correo\":\"$ADMIN_CORREO\",\"contrasena\":\"incorrecta1\"}")
prueba P-02 "Login con contraseña incorrecta" 401 $c "$(j "d['mensaje']")"
c=$(req $B/api/usuarios); prueba P-03 "GET /api/usuarios sin token" 401 $c
c=$(req $B/api/usuarios -H "Authorization: Bearer $TA")
prueba P-04 "GET /api/usuarios como ADMIN (sin contraseñas)" 200 $c "usuarios=$(j 'len(d)') campo_contrasena=$(grep -c contrasena $TMP/r.json)"
c=$(req -X POST $B/api/auth/login -H "$H" -d "{\"correo\":\"estudiante01@becas.demo\",\"contrasena\":\"$DEMO_CONTRASENA\"}"); TE=$(j "d['token']")
prueba P-05 "Login de estudiante" 200 $c
c=$(req $B/api/usuarios -H "Authorization: Bearer $TE"); prueba P-06 "Estudiante intenta GET /api/usuarios" 403 $c
c=$(req -X POST $B/api/auth/registro -H "$H" -d '{"nombre":"A","correo":"x","contrasena":"123","numeroControl":"12","carrera":"","semestre":20,"promedio":120,"aceptaPrivacidad":false}')
prueba P-07 "Registro con datos no válidos" 400 $c "campos con error=$(j 'len(d["campos"])')"
c=$(req -X POST $B/api/auth/registro -H "$H" -d "{\"nombre\":\"Estudiante de Prueba\",\"correo\":\"$CORREO\",\"contrasena\":\"Clave1234\",\"numeroControl\":\"$NC\",\"carrera\":\"Ingeniería Informática\",\"semestre\":7,\"promedio\":91.5,\"aceptaPrivacidad\":true}")
TN=$(j "d['token']"); prueba P-08 "Registro de estudiante válido" 201 $c "$CORREO"
c=$(req -X POST $B/api/auth/registro -H "$H" -d "{\"nombre\":\"Duplicado\",\"correo\":\"$CORREO\",\"contrasena\":\"Clave1234\",\"numeroControl\":\"23019990\",\"carrera\":\"Ing\",\"semestre\":7,\"promedio\":90,\"aceptaPrivacidad\":true}")
prueba P-09 "Registro con correo duplicado" 409 $c "$(j "d['mensaje']")"
c=$(req $B/api/convocatorias); CID=$(j "[x['idConvocatoria'] for x in d if x['aceptaSolicitudes'] and float(x['promedioMinimo'])<=90][0]"); CERR=$(j "[x['idConvocatoria'] for x in d if x['estado']=='CERRADA'][0]")
prueba P-10 "GET /api/convocatorias (público)" 200 $c "convocatorias=$(j 'len(d)')"
S='{"idConvocatoria":%s,"motivo":"Necesito el apoyo porque vivo lejos y no alcanzo a comer.","ingresoFamiliarMensual":5000,"dependientes":2}'
c=$(req -X POST $B/api/solicitudes -H "Authorization: Bearer $TN" -H "$H" -d "$(printf "$S" $CID)"); SID=$(j "d['idSolicitud']")
prueba P-11 "Estudiante envía solicitud a convocatoria abierta" 201 $c "folio=$SID estado=$(j "d['estado']")"
c=$(req -X POST $B/api/solicitudes -H "Authorization: Bearer $TN" -H "$H" -d "$(printf "$S" $CID)")
prueba P-12 "Solicitud duplicada a la misma convocatoria" 409 $c "$(j "d['mensaje']")"
c=$(req -X POST $B/api/solicitudes -H "Authorization: Bearer $TN" -H "$H" -d "$(printf "$S" $CERR)")
prueba P-13 "Solicitud a convocatoria cerrada" 409 $c "$(j "d['mensaje']")"
c=$(req -X PUT $B/api/solicitudes/$SID/rechazar -H "Authorization: Bearer $TA" -H "$H" -d '{}')
prueba P-14 "Rechazar sin observaciones" 409 $c "$(j "d['mensaje']")"
c=$(req -X PUT $B/api/solicitudes/$SID/aprobar -H "Authorization: Bearer $TA" -H "$H" -d '{"observaciones":"Cumple requisitos"}')
prueba P-15 "Aprobar solicitud pendiente" 200 $c "estado=$(j "d['estado']")"
c=$(req -X PUT $B/api/solicitudes/$SID/aprobar -H "Authorization: Bearer $TA" -H "$H" -d '{}')
prueba P-16 "Aprobar una solicitud ya resuelta" 409 $c "$(j "d['mensaje']")"
c=$(req $B/api/beneficiarios/mios -H "Authorization: Bearer $TN")
prueba P-17 "Estudiante consulta su beneficio" 200 $c "$(j "[(b['tituloConvocatoria'],b['estado']) for b in d]")"
c=$(req "$B/api/solicitudes?estado=PENDIENTE" -H "Authorization: Bearer $TA")
prueba P-18 "ADMIN lista solicitudes pendientes" 200 $c "pendientes=$(j 'len(d)')"
c=$(req $B/api/estadisticas -H "Authorization: Bearer $TA")
prueba P-19 "Indicadores del panel" 200 $c "beneficiariosActivos=$(j "d['beneficiariosActivos']")"
c=$(curl -s -o /dev/null -D $TMP/h -w '%{http_code}' -X OPTIONS $B/api/usuarios/1 -H 'Origin: http://localhost:5173' -H 'Access-Control-Request-Method: PUT' -H 'Access-Control-Request-Headers: authorization,content-type')
prueba P-20 "Preflight CORS de PUT desde el frontend" 200 $c "$(grep -i 'access-control-allow-methods' $TMP/h | tr -d '\r')"
c=$(curl -s -o /dev/null -w '%{http_code}' -X OPTIONS $B/api/usuarios/1 -H 'Origin: http://malicioso.example' -H 'Access-Control-Request-Method: PUT')
prueba P-21 "Preflight CORS desde un origen no permitido" 403 $c
c=$(req -X POST $B/api/contacto -H "$H" -d '{"nombre":"Juan Pérez","correo":"juan@example.com","tipo":"DERECHOS_ARCO","asunto":"Acceso a mis datos","mensaje":"Quiero saber qué datos personales tienen registrados."}')
prueba P-22 "Formulario de contacto / derechos ARCO" 201 $c "idMensaje=$(j "d['idMensaje']")"
c=$(req -X DELETE $B/api/convocatorias/$CID -H "Authorization: Bearer $TA")
prueba P-23 "Eliminar convocatoria con solicitudes" 409 $c "$(j "d['mensaje']")"
c=$(req $B/api/estadisticas -H 'Authorization: Bearer abc.def.ghi'); prueba P-24 "Token falso" 401 $c
c=$(req $B/api/noexiste -H "Authorization: Bearer $TA"); prueba P-25 "Ruta inexistente" 404 $c "$(j "d['mensaje']")"
UID2=$(curl -s $B/api/auth/perfil -H "Authorization: Bearer $TN" | python3 -c "import json,sys;print(json.load(sys.stdin)['idUsuario'])")
c=$(req -X PUT $B/api/usuarios/$UID2 -H "Authorization: Bearer $TA" -H "$H" -d "{\"nombre\":\"Estudiante de Prueba Editado\",\"correo\":\"$CORREO\",\"rol\":\"ESTUDIANTE\",\"activo\":true}")
prueba P-26 "ADMIN edita un usuario (PUT)" 200 $c "nombre=$(j "d['nombre']")"
c=$(curl -s -o /dev/null -D $TMP/h -w '%{http_code}' $B/api/salud)
prueba P-27 "Encabezado X-Instancia en la respuesta" 200 $c "$(grep -i 'x-instancia' $TMP/h | tr -d '\r')"
echo "-----------------------------------------------------------------------------------------------------------"
echo "Resultado: $OK correctas, $FALLA fallidas"
