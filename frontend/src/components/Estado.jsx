import { Inbox, Loader2 } from 'lucide-react'
import Alerta from './Alerta'

/** Envuelve una vista que carga datos: muestra cargando, error o vacío según corresponda. */
export default function Estado({ cargando, error, vacio, textoVacio = 'No hay registros todavía.', children }) {
  if (cargando)
    return (
      <p className="estado-carga" role="status">
        <Loader2 className="girar" size={20} aria-hidden="true" /> Cargando…
      </p>
    )
  if (error) return <Alerta tipo="error">{error}</Alerta>
  if (vacio)
    return (
      <div className="vacio">
        <Inbox size={36} aria-hidden="true" />
        <p>{textoVacio}</p>
      </div>
    )
  return children
}
