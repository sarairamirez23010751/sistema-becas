import { useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { LogIn } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import PaginaPublica from '../components/PaginaPublica'

export default function Login() {
  const { login, aviso } = useAuth()
  const [correo, setCorreo] = useState('')
  const [contrasena, setContrasena] = useState('')
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)
  const navegar = useNavigate()
  const ubicacion = useLocation()

  const validar = () => {
    const e = {}
    if (!/^\S+@\S+\.\S+$/.test(correo)) e.correo = 'Escribe un correo válido'
    if (!contrasena) e.contrasena = 'Escribe tu contraseña'
    setErrores(e)
    return Object.keys(e).length === 0
  }

  const enviar = async (ev) => {
    ev.preventDefault()
    setError('')
    if (!validar()) return
    setEnviando(true)
    try {
      await login(correo, contrasena)
      navegar(ubicacion.state?.desde || '/app', { replace: true })
    } catch (e) {
      setError(e.message)
      setErrores(e.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <PaginaPublica titulo="Iniciar sesión">
      <p className="subtitulo">Consulta convocatorias, envía tu solicitud y revisa su estado.</p>
      <Alerta tipo="info">{aviso}</Alerta>
      <Alerta tipo="error">{error}</Alerta>
      <form onSubmit={enviar} noValidate>
        <Campo etiqueta="Correo electrónico" type="email" autoComplete="email" requerido
          value={correo} onChange={(e) => setCorreo(e.target.value)} error={errores.correo} />
        <Campo etiqueta="Contraseña" type="password" autoComplete="current-password" requerido
          value={contrasena} onChange={(e) => setContrasena(e.target.value)} error={errores.contrasena} />
        <button className="boton boton--primario boton--ancho" disabled={enviando}>
          <LogIn size={18} aria-hidden="true" /> {enviando ? 'Entrando…' : 'Entrar'}
        </button>
      </form>
      <p className="centrado">¿Eres estudiante y no tienes cuenta? <Link to="/registro">Regístrate</Link></p>
    </PaginaPublica>
  )
}
