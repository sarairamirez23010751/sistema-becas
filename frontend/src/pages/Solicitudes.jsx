import { useState } from 'react'
import { Check, Eye, X } from 'lucide-react'
import { api, formatoFecha, formatoMoneda } from '../api'
import { useAuth } from '../context/AuthContext'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'
import Modal from '../components/Modal'

const FILTROS = ['', 'PENDIENTE', 'APROBADA', 'RECHAZADA', 'CANCELADA']

export default function Solicitudes() {
  const { esAdmin } = useAuth()
  return esAdmin ? <SolicitudesAdmin /> : <MisSolicitudes />
}

function SolicitudesAdmin() {
  const [filtro, setFiltro] = useState('PENDIENTE')
  const { datos, cargando, error, recargar } = useDatos(`/api/solicitudes${filtro ? `?estado=${filtro}` : ''}`)
  const [revisando, setRevisando] = useState(null)
  const [mensaje, setMensaje] = useState({})

  return (
    <>
      <h1>Solicitudes</h1>
      <p className="subtitulo">Revisa las solicitudes y apruébalas o recházalas. Al aprobar se crea el beneficiario.</p>
      <Alerta tipo={mensaje.tipo}>{mensaje.texto}</Alerta>
      <div className="filtros" role="group" aria-label="Filtrar por estado">
        {FILTROS.map((f) => (
          <button key={f || 'todas'} className={`filtro ${filtro === f ? 'filtro--activo' : ''}`} aria-pressed={filtro === f} onClick={() => setFiltro(f)}>
            {f ? f.charAt(0) + f.slice(1).toLowerCase() + 's' : 'Todas'}
          </button>
        ))}
      </div>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0} textoVacio="No hay solicitudes con este estado.">
        <div className="tabla-contenedor">
          <table>
            <caption className="solo-lector">Solicitudes de beca</caption>
            <thead>
              <tr><th scope="col">Folio</th><th scope="col">Estudiante</th><th scope="col">Convocatoria</th><th scope="col">Promedio</th><th scope="col">Ingreso</th><th scope="col">Fecha</th><th scope="col">Estado</th><th scope="col"><span className="solo-lector">Acciones</span></th></tr>
            </thead>
            <tbody>
              {datos?.map((s) => (
                <tr key={s.idSolicitud}>
                  <td data-titulo="Folio">#{s.idSolicitud}</td>
                  <td data-titulo="Estudiante">{s.nombreEstudiante}<br /><small>{s.numeroControl}</small></td>
                  <td data-titulo="Convocatoria">{s.tituloConvocatoria}</td>
                  <td data-titulo="Promedio">{Number(s.promedio).toFixed(2)}</td>
                  <td data-titulo="Ingreso">{formatoMoneda(s.ingresoFamiliarMensual)}</td>
                  <td data-titulo="Fecha">{formatoFecha(s.fechaSolicitud)}</td>
                  <td data-titulo="Estado"><Insignia valor={s.estado} /></td>
                  <td>
                    <button className="boton boton--secundario boton--chico" onClick={() => { setMensaje({}); setRevisando(s) }}>
                      <Eye size={16} aria-hidden="true" /> {s.estado === 'PENDIENTE' ? 'Revisar' : 'Ver'}
                      <span className="solo-lector"> solicitud {s.idSolicitud}</span>
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Estado>
      <Modal abierto={!!revisando} titulo={`Solicitud #${revisando?.idSolicitud}`} onCerrar={() => setRevisando(null)}>
        <Revision solicitud={revisando} onResuelta={(t) => { setRevisando(null); setMensaje({ tipo: 'exito', texto: t }); recargar() }} />
      </Modal>
    </>
  )
}

function Detalle({ s }) {
  return (
    <dl className="datos datos--detalle">
      <div><dt>Estudiante</dt><dd>{s.nombreEstudiante} ({s.numeroControl})</dd></div>
      <div><dt>Convocatoria</dt><dd>{s.tituloConvocatoria}</dd></div>
      <div><dt>Promedio</dt><dd>{Number(s.promedio).toFixed(2)}</dd></div>
      <div><dt>Ingreso familiar</dt><dd>{formatoMoneda(s.ingresoFamiliarMensual)} al mes</dd></div>
      <div><dt>Dependientes</dt><dd>{s.dependientes}</dd></div>
      <div><dt>Enviada</dt><dd>{formatoFecha(s.fechaSolicitud)}</dd></div>
      <div className="datos__ancho"><dt>Motivo</dt><dd>{s.motivo}</dd></div>
      {s.observaciones && <div className="datos__ancho"><dt>Observaciones</dt><dd>{s.observaciones}</dd></div>}
    </dl>
  )
}

function Revision({ solicitud: s, onResuelta }) {
  const [observaciones, setObservaciones] = useState('')
  const [error, setError] = useState('')
  const [errorCampo, setErrorCampo] = useState('')
  const [enviando, setEnviando] = useState(false)

  const resolver = async (accion) => {
    setError('')
    setErrorCampo('')
    if (accion === 'rechazar' && observaciones.trim().length < 10) {
      setErrorCampo('Para rechazar escribe el motivo (al menos 10 caracteres)')
      return
    }
    setEnviando(true)
    try {
      await api(`/api/solicitudes/${s.idSolicitud}/${accion}`, { metodo: 'PUT', cuerpo: { observaciones } })
      onResuelta(accion === 'aprobar' ? `Solicitud #${s.idSolicitud} aprobada: ${s.nombreEstudiante} ya es beneficiario.` : `Solicitud #${s.idSolicitud} rechazada.`)
    } catch (e) {
      setError(e.message)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <>
      <p><Insignia valor={s.estado} /></p>
      <Detalle s={s} />
      {s.estado === 'PENDIENTE' && (
        <>
          <Alerta tipo="error">{error}</Alerta>
          <Campo etiqueta="Observaciones" como="textarea" rows={3} maxLength={500} value={observaciones} onChange={(e) => setObservaciones(e.target.value)}
            error={errorCampo} ayuda="Obligatorias al rechazar. El estudiante las verá." />
          <div className="acciones-form">
            <button className="boton boton--peligro" disabled={enviando} onClick={() => resolver('rechazar')}><X size={18} aria-hidden="true" /> Rechazar</button>
            <button className="boton boton--exito" disabled={enviando} onClick={() => resolver('aprobar')}><Check size={18} aria-hidden="true" /> Aprobar</button>
          </div>
        </>
      )}
    </>
  )
}

function MisSolicitudes() {
  const { datos, cargando, error, recargar } = useDatos('/api/solicitudes/mias')
  const [mensaje, setMensaje] = useState({})
  const [cancelando, setCancelando] = useState(null)

  const cancelar = async () => {
    try {
      await api(`/api/solicitudes/${cancelando.idSolicitud}/cancelar`, { metodo: 'PUT' })
      setMensaje({ tipo: 'exito', texto: 'Solicitud cancelada.' })
      recargar()
    } catch (e) {
      setMensaje({ tipo: 'error', texto: e.message })
    } finally {
      setCancelando(null)
    }
  }

  return (
    <>
      <h1>Mis solicitudes</h1>
      <p className="subtitulo">Estado de tus solicitudes de beca.</p>
      <Alerta tipo={mensaje.tipo}>{mensaje.texto}</Alerta>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0} textoVacio="Todavía no envías solicitudes.">
        <div className="tarjetas">
          {datos?.map((s) => (
            <article className="tarjeta" key={s.idSolicitud}>
              <div className="convocatoria__cabecera"><span>Folio #{s.idSolicitud}</span><Insignia valor={s.estado} /></div>
              <h2>{s.tituloConvocatoria}</h2>
              <Detalle s={s} />
              {s.estado === 'PENDIENTE' && (
                <button className="boton boton--peligro-texto" onClick={() => setCancelando(s)}>Cancelar solicitud</button>
              )}
            </article>
          ))}
        </div>
      </Estado>
      <Modal abierto={!!cancelando} titulo="Cancelar solicitud" onCerrar={() => setCancelando(null)}>
        <p>¿Cancelar tu solicitud para «{cancelando?.tituloConvocatoria}»? No podrás volver a enviarla para esta convocatoria.</p>
        <div className="acciones-form">
          <button className="boton boton--secundario" onClick={() => setCancelando(null)}>Volver</button>
          <button className="boton boton--peligro" onClick={cancelar}>Cancelar solicitud</button>
        </div>
      </Modal>
    </>
  )
}
