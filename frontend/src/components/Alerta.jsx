import { AlertCircle, CheckCircle2, Info } from 'lucide-react'

const ICONOS = { error: AlertCircle, exito: CheckCircle2, info: Info }

/** Mensaje que los lectores de pantalla anuncian (role="alert" para errores, "status" para el resto). */
export default function Alerta({ tipo = 'info', children }) {
  if (!children) return null
  const Icono = ICONOS[tipo]
  return (
    <div className={`alerta alerta--${tipo}`} role={tipo === 'error' ? 'alert' : 'status'}>
      <Icono size={18} aria-hidden="true" />
      <span>{children}</span>
    </div>
  )
}
