import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Send } from 'lucide-react'
import { api } from '../api'
import { useAuth } from '../context/AuthContext'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import PaginaPublica from '../components/PaginaPublica'

const TIPOS = [
  { valor: 'DUDA', texto: 'Duda sobre una convocatoria' },
  { valor: 'QUEJA', texto: 'Queja o sugerencia' },
  { valor: 'DERECHOS_ARCO', texto: 'Derechos ARCO (acceso, rectificación, cancelación u oposición)' },
  { valor: 'OTRO', texto: 'Otro' },
]

export default function Contacto() {
  const { usuario } = useAuth()
  const [f, setF] = useState({ nombre: usuario?.nombre ?? '', correo: usuario?.correo ?? '', tipo: 'DUDA', asunto: '', mensaje: '' })
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [exito, setExito] = useState('')
  const [enviando, setEnviando] = useState(false)
  const cambiar = (c) => (ev) => setF({ ...f, [c]: ev.target.value })

  const enviar = async (ev) => {
    ev.preventDefault()
    setError('')
    setExito('')
    const e = {}
    if (!f.nombre.trim()) e.nombre = 'Escribe tu nombre'
    if (!/^\S+@\S+\.\S+$/.test(f.correo)) e.correo = 'Escribe un correo válido'
    if (f.asunto.trim().length < 5) e.asunto = 'El asunto debe tener al menos 5 caracteres'
    if (f.mensaje.trim().length < 10) e.mensaje = 'El mensaje debe tener al menos 10 caracteres'
    setErrores(e)
    if (Object.keys(e).length) return
    setEnviando(true)
    try {
      const r = await api('/api/contacto', { metodo: 'POST', cuerpo: f })
      setExito(r.mensaje)
      setF({ ...f, asunto: '', mensaje: '' })
    } catch (err) {
      setError(err.message)
      setErrores(err.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <PaginaPublica titulo="Contacto y atención" ancho="medio">
      <p className="subtitulo">Escríbenos tus dudas, quejas o solicitudes de derechos ARCO. Respondemos al correo que indiques.</p>
      <Alerta tipo="exito">{exito}</Alerta>
      <Alerta tipo="error">{error}</Alerta>
      <form onSubmit={enviar} noValidate>
        <div className="rejilla-2">
          <Campo etiqueta="Nombre" requerido value={f.nombre} onChange={cambiar('nombre')} error={errores.nombre} />
          <Campo etiqueta="Correo electrónico" type="email" requerido value={f.correo} onChange={cambiar('correo')} error={errores.correo} />
        </div>
        <Campo etiqueta="Tipo de mensaje" como="select" opciones={TIPOS} value={f.tipo} onChange={cambiar('tipo')} />
        <Campo etiqueta="Asunto" requerido maxLength={150} value={f.asunto} onChange={cambiar('asunto')} error={errores.asunto} />
        <Campo etiqueta="Mensaje" como="textarea" rows={5} requerido maxLength={2000} value={f.mensaje} onChange={cambiar('mensaje')} error={errores.mensaje} />
        <button className="boton boton--primario" disabled={enviando}>
          <Send size={18} aria-hidden="true" /> {enviando ? 'Enviando…' : 'Enviar mensaje'}
        </button>
      </form>
      <p><Link to="/">Volver al inicio</Link></p>
    </PaginaPublica>
  )
}
