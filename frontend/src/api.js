// Cliente HTTP de la API REST. Agrega el token JWT y convierte los errores en mensajes claros.
const BASE = import.meta.env.VITE_API_URL ?? 'http://localhost:8080'
const CLAVE_SESION = 'becas.sesion'

export class ApiError extends Error {
  constructor(estado, mensaje, campos) {
    super(mensaje)
    this.estado = estado
    this.campos = campos || {}
  }
}

export function leerSesion() {
  try {
    return JSON.parse(sessionStorage.getItem(CLAVE_SESION))
  } catch {
    return null
  }
}

export function guardarSesion(sesion) {
  if (sesion) sessionStorage.setItem(CLAVE_SESION, JSON.stringify(sesion))
  else sessionStorage.removeItem(CLAVE_SESION)
}

let alExpirar = () => {}
export function registrarAlExpirar(fn) {
  alExpirar = fn
}

export async function api(ruta, { metodo = 'GET', cuerpo } = {}) {
  const sesion = leerSesion()
  const headers = {}
  if (cuerpo !== undefined) headers['Content-Type'] = 'application/json'
  if (sesion?.token) headers.Authorization = `Bearer ${sesion.token}`

  let res
  try {
    res = await fetch(`${BASE}${ruta}`, {
      method: metodo,
      headers,
      body: cuerpo !== undefined ? JSON.stringify(cuerpo) : undefined,
    })
  } catch {
    throw new ApiError(0, 'No hay conexión con el servidor. Revisa tu internet o intenta más tarde.')
  }

  if (res.status === 204) return null
  const texto = await res.text()
  let datos
  try {
    datos = texto ? JSON.parse(texto) : null
  } catch {
    datos = texto
  }

  if (!res.ok) {
    if (res.status === 401 && sesion?.token) alExpirar()
    const mensaje = (datos && datos.mensaje) || `Error ${res.status}`
    throw new ApiError(res.status, mensaje, datos?.campos)
  }
  return datos
}

export const formatoFecha = (f) =>
  f ? new Date(f.length === 10 ? `${f}T12:00:00` : f).toLocaleDateString('es-MX', { day: '2-digit', month: 'short', year: 'numeric' }) : '—'

export const formatoMoneda = (n) =>
  n == null ? '—' : Number(n).toLocaleString('es-MX', { style: 'currency', currency: 'MXN', maximumFractionDigits: 0 })
