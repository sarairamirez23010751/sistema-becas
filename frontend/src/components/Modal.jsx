import { useEffect, useRef } from 'react'
import { X } from 'lucide-react'

/** Ventana modal con <dialog>: atrapa el foco, se cierra con Esc y devuelve el foco al cerrar. */
export default function Modal({ abierto, titulo, onCerrar, children }) {
  const ref = useRef(null)
  useEffect(() => {
    const d = ref.current
    if (!d) return
    if (abierto && !d.open) d.showModal()
    if (!abierto && d.open) d.close()
  }, [abierto])

  return (
    <dialog ref={ref} className="modal" aria-labelledby="modal-titulo" onClose={onCerrar} onCancel={onCerrar}>
      <div className="modal__cabecera">
        <h2 id="modal-titulo">{titulo}</h2>
        <button type="button" className="boton-icono" onClick={onCerrar} aria-label="Cerrar ventana">
          <X size={20} aria-hidden="true" />
        </button>
      </div>
      <div className="modal__cuerpo">{abierto && children}</div>
    </dialog>
  )
}
