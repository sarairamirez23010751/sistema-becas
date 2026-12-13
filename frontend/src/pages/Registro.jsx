import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { UserPlus } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import PaginaPublica from '../components/PaginaPublica'
import { validarPerfil } from '../validaciones'

const INICIAL = {
  nombre: '', correo: '', contrasena: '', confirmar: '', numeroControl: '',
  carrera: '', semestre: '', promedio: '', telefono: '', aceptaPrivacidad: false,
}

export default function Registro() {
  const { registrar } = useAuth()
  const [f, setF] = useState(INICIAL)
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)
  const navegar = useNavigate()

  const cambiar = (campo) => (ev) =>
    setF({ ...f, [campo]: ev.target.type === 'checkbox' ? ev.target.checked : ev.target.value })

  const validar = () => {
    const e = validarPerfil(f)
    if (!/^\S+@\S+\.\S+$/.test(f.correo)) e.correo = 'Escribe un correo válido'
    if (!/^(?=.*[A-Za-z])(?=.*\d).{8,72}$/.test(f.contrasena))
      e.contrasena = 'Mínimo 8 caracteres, con al menos una letra y un número'
    if (f.confirmar !== f.contrasena) e.confirmar = 'Las contraseñas no coinciden'
    if (!/^\d{8}$/.test(f.numeroControl)) e.numeroControl = 'El número de control tiene 8 dígitos'
    if (!f.aceptaPrivacidad) e.aceptaPrivacidad = 'Debes aceptar el aviso de privacidad'
    setErrores(e)
    return Object.keys(e).length === 0
  }

  const enviar = async (ev) => {
    ev.preventDefault()
    setError('')
    if (!validar()) {
      setError('Revisa los campos marcados.')
      return
    }
    setEnviando(true)
    try {
      // eslint-disable-next-line no-unused-vars
      const { confirmar, ...datos } = f
      await registrar({ ...datos, semestre: Number(f.semestre), promedio: Number(f.promedio) })
      navegar('/app', { replace: true })
    } catch (e) {
      setError(e.message)
      setErrores(e.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <PaginaPublica titulo="Registro de estudiante" ancho="medio">
      <p className="subtitulo">Crea tu cuenta para solicitar una beca alimenticia. Los campos con * son obligatorios.</p>
      <Alerta tipo="error">{error}</Alerta>
      <form onSubmit={enviar} noValidate>
        <fieldset>
          <legend>Datos de acceso</legend>
          <div className="rejilla-2">
            <Campo etiqueta="Nombre completo" requerido autoComplete="name" value={f.nombre} onChange={cambiar('nombre')} error={errores.nombre} />
            <Campo etiqueta="Correo electrónico" type="email" requerido autoComplete="email" value={f.correo} onChange={cambiar('correo')} error={errores.correo} />
            <Campo etiqueta="Contraseña" type="password" requerido autoComplete="new-password" value={f.contrasena}
              onChange={cambiar('contrasena')} error={errores.contrasena} ayuda="Mínimo 8 caracteres, con letras y números." />
            <Campo etiqueta="Confirmar contraseña" type="password" requerido autoComplete="new-password" value={f.confirmar} onChange={cambiar('confirmar')} error={errores.confirmar} />
          </div>
        </fieldset>
        <fieldset>
          <legend>Datos escolares</legend>
          <div className="rejilla-2">
            <Campo etiqueta="Número de control" requerido inputMode="numeric" maxLength={8} value={f.numeroControl} onChange={cambiar('numeroControl')} error={errores.numeroControl} />
            <Campo etiqueta="Carrera" requerido value={f.carrera} onChange={cambiar('carrera')} error={errores.carrera} />
            <Campo etiqueta="Semestre" type="number" min={1} max={14} requerido value={f.semestre} onChange={cambiar('semestre')} error={errores.semestre} />
            <Campo etiqueta="Promedio general" type="number" step="0.01" min={0} max={100} requerido value={f.promedio} onChange={cambiar('promedio')} error={errores.promedio} />
            <Campo etiqueta="Teléfono (opcional)" type="tel" inputMode="numeric" maxLength={10} value={f.telefono} onChange={cambiar('telefono')} error={errores.telefono} ayuda="10 dígitos, sin espacios." />
          </div>
        </fieldset>
        <div className={`casilla ${errores.aceptaPrivacidad ? 'campo--error' : ''}`}>
          <input id="acepta" type="checkbox" checked={f.aceptaPrivacidad} onChange={cambiar('aceptaPrivacidad')}
            aria-describedby={errores.aceptaPrivacidad ? 'acepta-error' : undefined} aria-invalid={errores.aceptaPrivacidad ? 'true' : undefined} />
          <label htmlFor="acepta">
            He leído y acepto el <Link to="/privacidad" target="_blank">aviso de privacidad</Link> (se abre en otra pestaña).
          </label>
        </div>
        {errores.aceptaPrivacidad && <small id="acepta-error" className="error-campo">{errores.aceptaPrivacidad}</small>}
        <button className="boton boton--primario boton--ancho" disabled={enviando}>
          <UserPlus size={18} aria-hidden="true" /> {enviando ? 'Creando cuenta…' : 'Crear cuenta'}
        </button>
      </form>
      <p className="centrado">¿Ya tienes cuenta? <Link to="/login">Inicia sesión</Link></p>
    </PaginaPublica>
  )
}
