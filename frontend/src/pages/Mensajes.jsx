import { useState } from 'react'
import { CheckCheck } from 'lucide-react'
import { api, formatoFecha } from '../api'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'

export default function Mensajes() {
  const { datos, cargando, error, recargar } = useDatos('/api/contacto')
  const [fallo, setFallo] = useState('')

  const atender = async (m) => {
    setFallo('')
    try {
      await api(`/api/contacto/${m.idMensaje}/atendido`, { metodo: 'PUT' })
      recargar()
    } catch (e) {
      setFallo(e.message)
    }
  }

  return (
    <>
      <h1>Mensajes de contacto</h1>
      <p className="subtitulo">Dudas, quejas y solicitudes de derechos ARCO enviadas desde el formulario público.</p>
      <Alerta tipo="error">{fallo}</Alerta>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0} textoVacio="No hay mensajes.">
        <div className="tarjetas">
          {datos?.map((m) => (
            <article key={m.idMensaje} className={`tarjeta ${m.atendido ? 'tarjeta--atenuada' : ''}`}>
              <div className="convocatoria__cabecera"><Insignia valor={m.tipo} /><small>{formatoFecha(m.fechaEnvio)}</small></div>
              <h2>{m.asunto}</h2>
              <p>{m.mensaje}</p>
              <p className="ayuda">{m.nombre} · <a href={`mailto:${m.correo}`}>{m.correo}</a></p>
              {m.atendido ? <span className="ayuda"><CheckCheck size={16} aria-hidden="true" /> Atendido</span> : (
                <button className="boton boton--secundario boton--chico" onClick={() => atender(m)}>Marcar como atendido</button>
              )}
            </article>
          ))}
        </div>
      </Estado>
    </>
  )
}
