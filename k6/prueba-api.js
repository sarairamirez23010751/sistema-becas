// Prueba de carga de la API REST del Sistema de Becas Alimenticias con Grafana k6.
// Variables: BASE_URL, ENDPOINT (convocatorias | solicitudes | login), VUS, DURACION, PAUSA (s, por defecto 1),
//            ADMIN_CORREO, ADMIN_CONTRASENA
// Ejemplo:  k6 run -e ENDPOINT=convocatorias -e VUS=10 k6/prueba-api.js
import http from 'k6/http'
import { check, sleep } from 'k6'
import { Counter } from 'k6/metrics'

const BASE = __ENV.BASE_URL || 'http://localhost:8081'
const ENDPOINT = __ENV.ENDPOINT || 'convocatorias'
const CORREO = __ENV.ADMIN_CORREO || 'admin@becas.local'
const CONTRASENA = __ENV.ADMIN_CONTRASENA || ''
// Pausa entre peticiones de cada usuario virtual (como en la práctica: sleep(1)); 0 = carga máxima
const PAUSA = Number(__ENV.PAUSA ?? 1)

// Cuenta qué instancia atendió cada solicitud (encabezado X-Instancia)
const porInstancia = {
  'backend-1': new Counter('instancia_backend_1'),
  'backend-2': new Counter('instancia_backend_2'),
}

export const options = {
  scenarios: {
    carga: {
      executor: 'constant-vus',
      vus: Number(__ENV.VUS || 1),
      duration: __ENV.DURACION || '30s',
    },
  },
  summaryTrendStats: ['avg', 'min', 'med', 'max', 'p(90)', 'p(95)'],
  tags: { endpoint: ENDPOINT },
}

// Se ejecuta una vez antes de la prueba: obtiene el token del administrador
export function setup() {
  const r = http.post(`${BASE}/api/auth/login`, JSON.stringify({ correo: CORREO, contrasena: CONTRASENA }), {
    headers: { 'Content-Type': 'application/json' },
  })
  if (r.status !== 200) throw new Error(`No se pudo iniciar sesión (${r.status}): ${r.body}`)
  return { token: r.json('token') }
}

export default function (datos) {
  let r
  if (ENDPOINT === 'convocatorias') {
    // Simple: lectura pública de una tabla pequeña, sin autenticación
    r = http.get(`${BASE}/api/convocatorias`)
  } else if (ENDPOINT === 'solicitudes') {
    // Compleja: autenticación JWT + consulta con JOIN de 4 tablas (solicitudes, estudiantes, usuarios, convocatorias)
    r = http.get(`${BASE}/api/solicitudes`, { headers: { Authorization: `Bearer ${datos.token}` } })
  } else if (ENDPOINT === 'login') {
    // Costosa en CPU: verificación de contraseña con BCrypt + firma del JWT
    r = http.post(`${BASE}/api/auth/login`, JSON.stringify({ correo: CORREO, contrasena: CONTRASENA }), {
      headers: { 'Content-Type': 'application/json' },
    })
  } else {
    throw new Error(`ENDPOINT desconocido: ${ENDPOINT}`)
  }
  check(r, { 'estado 200': (res) => res.status === 200 })
  const inst = r.headers['X-Instancia']
  if (porInstancia[inst]) porInstancia[inst].add(1)
  if (PAUSA > 0) sleep(PAUSA)
}
