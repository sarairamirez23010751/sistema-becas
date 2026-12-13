import { useState } from 'react'
import { CalendarDays, Pencil, Plus, Send, Trash2, Users } from 'lucide-react'
import { api, formatoFecha } from '../api'
import { useAuth } from '../context/AuthContext'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'
import Modal from '../components/Modal'

const TIPOS = [
  { valor: 'COMIDA', texto: 'Comida' }, { valor: 'DESAYUNO', texto: 'Desayuno' },
  { valor: 'DESPENSA', texto: 'Despensa' }, { valor: 'VALE', texto: 'Vale de alimentos' },
]

export default function Convocatorias() {
  const { esAdmin } = useAuth()
  const { datos, cargando, error, recargar } = useDatos(esAdmin ? '/api/convocatorias' : '/api/convocatorias?abiertas=true')
  const mias = useDatos(esAdmin ? null : '/api/solicitudes/mias')
  const [editando, setEditando] = useState(null)
  const [borrando, setBorrando] = useState(null)
  const [solicitando, setSolicitando] = useState(null)
  const [mensaje, setMensaje] = useState({})

  const yaSolicitada = (id) => !esAdmin && mias.datos?.some((s) => s.idConvocatoria === id && s.estado !== 'CANCELADA')

  const eliminar = async () => {
    try {
      await api(`/api/convocatorias/${borrando.idConvocatoria}`, { metodo: 'DELETE' })
      setMensaje({ tipo: 'exito', texto: 'Convocatoria eliminada.' })
      recargar()
    } catch (e) {
      setMensaje({ tipo: 'error', texto: e.message })
    } finally {
      setBorrando(null)
    }
  }

  return (
    <>
      <div className="seccion__cabecera">
        <div>
          <h1>Convocatorias</h1>
          <p className="subtitulo">{esAdmin ? 'Crea, edita y cierra las convocatorias de becas.' : 'Convocatorias abiertas a las que puedes postularte.'}</p>
        </div>
        {esAdmin && (
          <button className="boton boton--primario" onClick={() => { setMensaje({}); setEditando({}) }}>
            <Plus size={18} aria-hidden="true" /> Nueva convocatoria
          </button>
        )}
      </div>
      <Alerta tipo={mensaje.tipo}>{mensaje.texto}</Alerta>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0} textoVacio="No hay convocatorias por ahora.">
        <div className="tarjetas">
          {datos?.map((c) => (
            <article key={c.idConvocatoria} className="tarjeta convocatoria">
              <div className="convocatoria__cabecera">
                <Insignia valor={c.tipoApoyo} />
                <Insignia valor={c.estado} />
              </div>
              <h2>{c.titulo}</h2>
              <p>{c.descripcion}</p>
              <dl className="datos">
                <div><dt><CalendarDays size={16} aria-hidden="true" /> Periodo</dt><dd>{formatoFecha(c.fechaInicio)} – {formatoFecha(c.fechaFin)}</dd></div>
                <div><dt><Users size={16} aria-hidden="true" /> Cupo</dt><dd>{c.cupo} lugares</dd></div>
                <div><dt>Promedio mínimo</dt><dd>{Number(c.promedioMinimo) > 0 ? Number(c.promedioMinimo).toFixed(1) : 'Sin mínimo'}</dd></div>
              </dl>
              <div className="convocatoria__acciones">
                {esAdmin ? (
                  <>
                    <button className="boton boton--secundario" onClick={() => { setMensaje({}); setEditando(c) }} aria-label={`Editar ${c.titulo}`}>
                      <Pencil size={18} aria-hidden="true" /> Editar
                    </button>
                    <button className="boton boton--peligro-texto" onClick={() => setBorrando(c)} aria-label={`Eliminar ${c.titulo}`}>
                      <Trash2 size={18} aria-hidden="true" /> Eliminar
                    </button>
                  </>
                ) : yaSolicitada(c.idConvocatoria) ? (
                  <span className="ayuda">Ya enviaste tu solicitud.</span>
                ) : c.aceptaSolicitudes ? (
                  <button className="boton boton--primario" onClick={() => { setMensaje({}); setSolicitando(c) }}>
                    <Send size={18} aria-hidden="true" /> Solicitar beca
                  </button>
                ) : (
                  <span className="ayuda">Abre el {formatoFecha(c.fechaInicio)}.</span>
                )}
              </div>
            </article>
          ))}
        </div>
      </Estado>

      <Modal abierto={!!editando} titulo={editando?.idConvocatoria ? 'Editar convocatoria' : 'Nueva convocatoria'} onCerrar={() => setEditando(null)}>
        <FormConvocatoria convocatoria={editando} onGuardado={(t) => { setEditando(null); setMensaje({ tipo: 'exito', texto: t }); recargar() }} />
      </Modal>
      <Modal abierto={!!borrando} titulo="Eliminar convocatoria" onCerrar={() => setBorrando(null)}>
        <p>¿Eliminar «{borrando?.titulo}»? Solo se puede eliminar si todavía no tiene solicitudes; si ya tiene, ciérrala.</p>
        <div className="acciones-form">
          <button className="boton boton--secundario" onClick={() => setBorrando(null)}>Cancelar</button>
          <button className="boton boton--peligro" onClick={eliminar}>Eliminar</button>
        </div>
      </Modal>
      <Modal abierto={!!solicitando} titulo="Solicitar beca" onCerrar={() => setSolicitando(null)}>
        <FormSolicitud convocatoria={solicitando} onGuardado={() => {
          setSolicitando(null)
          setMensaje({ tipo: 'exito', texto: 'Tu solicitud se envió. Puedes ver su estado en «Mis solicitudes».' })
          mias.recargar()
        }} />
      </Modal>
    </>
  )
}

function FormConvocatoria({ convocatoria, onGuardado }) {
  const nueva = !convocatoria?.idConvocatoria
  const [f, setF] = useState({
    titulo: convocatoria?.titulo ?? '', descripcion: convocatoria?.descripcion ?? '', tipoApoyo: convocatoria?.tipoApoyo ?? 'COMIDA',
    fechaInicio: convocatoria?.fechaInicio ?? '', fechaFin: convocatoria?.fechaFin ?? '', cupo: convocatoria?.cupo ?? '',
    promedioMinimo: convocatoria?.promedioMinimo ?? '0', estado: convocatoria?.estado ?? 'ABIERTA',
  })
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)
  const cambiar = (c) => (ev) => setF({ ...f, [c]: ev.target.value })

  const enviar = async (ev) => {
    ev.preventDefault()
    const e = {}
    if (f.titulo.trim().length < 5) e.titulo = 'Mínimo 5 caracteres'
    if (f.descripcion.trim().length < 20) e.descripcion = 'Mínimo 20 caracteres'
    if (!f.fechaInicio) e.fechaInicio = 'Elige la fecha de inicio'
    if (!f.fechaFin) e.fechaFin = 'Elige la fecha de cierre'
    if (f.fechaInicio && f.fechaFin && f.fechaFin < f.fechaInicio) e.fechaFin = 'El cierre no puede ser antes del inicio'
    if (!(Number(f.cupo) >= 1)) e.cupo = 'El cupo debe ser mayor que cero'
    const p = Number(f.promedioMinimo)
    if (Number.isNaN(p) || p < 0 || p > 100) e.promedioMinimo = 'De 0 a 100'
    setErrores(e)
    if (Object.keys(e).length) return
    setEnviando(true)
    setError('')
    try {
      const cuerpo = { ...f, cupo: Number(f.cupo), promedioMinimo: p }
      if (nueva) await api('/api/convocatorias', { metodo: 'POST', cuerpo })
      else await api(`/api/convocatorias/${convocatoria.idConvocatoria}`, { metodo: 'PUT', cuerpo })
      onGuardado(nueva ? 'Convocatoria creada.' : 'Convocatoria actualizada.')
    } catch (err) {
      setError(err.message)
      setErrores(err.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <form onSubmit={enviar} noValidate>
      <Alerta tipo="error">{error}</Alerta>
      <Campo etiqueta="Título" requerido maxLength={150} value={f.titulo} onChange={cambiar('titulo')} error={errores.titulo} />
      <Campo etiqueta="Descripción" como="textarea" rows={3} requerido value={f.descripcion} onChange={cambiar('descripcion')} error={errores.descripcion} />
      <div className="rejilla-2">
        <Campo etiqueta="Tipo de apoyo" como="select" opciones={TIPOS} value={f.tipoApoyo} onChange={cambiar('tipoApoyo')} />
        <Campo etiqueta="Estado" como="select" opciones={[{ valor: 'ABIERTA', texto: 'Abierta' }, { valor: 'CERRADA', texto: 'Cerrada' }]} value={f.estado} onChange={cambiar('estado')} />
        <Campo etiqueta="Fecha de inicio" type="date" requerido value={f.fechaInicio} onChange={cambiar('fechaInicio')} error={errores.fechaInicio} />
        <Campo etiqueta="Fecha de cierre" type="date" requerido value={f.fechaFin} onChange={cambiar('fechaFin')} error={errores.fechaFin} />
        <Campo etiqueta="Cupo" type="number" min={1} requerido value={f.cupo} onChange={cambiar('cupo')} error={errores.cupo} />
        <Campo etiqueta="Promedio mínimo" type="number" step="0.1" min={0} max={100} requerido value={f.promedioMinimo} onChange={cambiar('promedioMinimo')} error={errores.promedioMinimo} ayuda="0 = sin mínimo" />
      </div>
      <div className="acciones-form">
        <button className="boton boton--primario" disabled={enviando}>{enviando ? 'Guardando…' : 'Guardar'}</button>
      </div>
    </form>
  )
}

function FormSolicitud({ convocatoria, onGuardado }) {
  const [f, setF] = useState({ motivo: '', ingresoFamiliarMensual: '', dependientes: '0' })
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)
  const cambiar = (c) => (ev) => setF({ ...f, [c]: ev.target.value })

  const enviar = async (ev) => {
    ev.preventDefault()
    const e = {}
    if (f.motivo.trim().length < 20) e.motivo = 'Explica tu situación en al menos 20 caracteres'
    if (f.ingresoFamiliarMensual === '' || Number(f.ingresoFamiliarMensual) < 0) e.ingresoFamiliarMensual = 'Escribe el ingreso mensual (0 o más)'
    const d = Number(f.dependientes)
    if (!Number.isInteger(d) || d < 0 || d > 20) e.dependientes = 'De 0 a 20'
    setErrores(e)
    if (Object.keys(e).length) return
    setEnviando(true)
    setError('')
    try {
      await api('/api/solicitudes', {
        metodo: 'POST',
        cuerpo: { idConvocatoria: convocatoria.idConvocatoria, motivo: f.motivo, ingresoFamiliarMensual: Number(f.ingresoFamiliarMensual), dependientes: d },
      })
      onGuardado()
    } catch (err) {
      setError(err.message)
      setErrores(err.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <form onSubmit={enviar} noValidate>
      <p>Convocatoria: <strong>{convocatoria.titulo}</strong></p>
      <Alerta tipo="error">{error}</Alerta>
      <Campo etiqueta="¿Por qué necesitas el apoyo?" como="textarea" rows={4} requerido maxLength={1500} value={f.motivo} onChange={cambiar('motivo')} error={errores.motivo}
        ayuda={`${f.motivo.trim().length} de 20 caracteres mínimos`} />
      <div className="rejilla-2">
        <Campo etiqueta="Ingreso familiar mensual (MXN)" type="number" min={0} step="1" requerido value={f.ingresoFamiliarMensual} onChange={cambiar('ingresoFamiliarMensual')} error={errores.ingresoFamiliarMensual} />
        <Campo etiqueta="Dependientes económicos" type="number" min={0} max={20} requerido value={f.dependientes} onChange={cambiar('dependientes')} error={errores.dependientes} />
      </div>
      <p className="ayuda">Tus datos se tratan según el <a href="/privacidad" target="_blank">aviso de privacidad</a>.</p>
      <div className="acciones-form">
        <button className="boton boton--primario" disabled={enviando}><Send size={18} aria-hidden="true" /> {enviando ? 'Enviando…' : 'Enviar solicitud'}</button>
      </div>
    </form>
  )
}
