import { useId } from 'react'

/** Campo de formulario accesible: etiqueta visible, ayuda y error ligados con aria-describedby. */
export default function Campo({ etiqueta, error, ayuda, requerido, como = 'input', opciones, ...props }) {
  const id = useId()
  const idAyuda = ayuda ? `${id}-ayuda` : undefined
  const idError = error ? `${id}-error` : undefined
  const describedBy = [idAyuda, idError].filter(Boolean).join(' ') || undefined
  const comunes = {
    id,
    'aria-invalid': error ? 'true' : undefined,
    'aria-describedby': describedBy,
    required: requerido,
    ...props,
  }
  return (
    <div className={`campo ${error ? 'campo--error' : ''}`}>
      <label htmlFor={id}>
        {etiqueta}
        {requerido && <span className="obligatorio" aria-hidden="true"> *</span>}
      </label>
      {como === 'textarea' && <textarea {...comunes} />}
      {como === 'select' && (
        <select {...comunes}>
          {opciones.map((o) => (
            <option key={o.valor} value={o.valor}>{o.texto}</option>
          ))}
        </select>
      )}
      {como === 'input' && <input {...comunes} />}
      {ayuda && <small id={idAyuda} className="ayuda">{ayuda}</small>}
      {error && <small id={idError} className="error-campo">{error}</small>}
    </div>
  )
}
