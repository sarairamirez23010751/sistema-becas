import { createContext, useCallback, useContext, useEffect, useState } from 'react'
import { api, guardarSesion, leerSesion, registrarAlExpirar } from '../api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [sesion, setSesion] = useState(() => leerSesion())
  const [aviso, setAviso] = useState('')

  const cerrarSesion = useCallback((mensaje = '') => {
    guardarSesion(null)
    setSesion(null)
    setAviso(mensaje)
  }, [])

  useEffect(() => {
    registrarAlExpirar(() => cerrarSesion('Tu sesión expiró. Vuelve a iniciar sesión.'))
  }, [cerrarSesion])

  const iniciar = (respuesta) => {
    const nueva = { token: respuesta.token, usuario: respuesta.usuario }
    guardarSesion(nueva)
    setSesion(nueva)
    setAviso('')
  }

  const login = async (correo, contrasena) => {
    iniciar(await api('/api/auth/login', { metodo: 'POST', cuerpo: { correo, contrasena } }))
  }

  const registrar = async (datos) => {
    iniciar(await api('/api/auth/registro', { metodo: 'POST', cuerpo: datos }))
  }

  const actualizarUsuario = (usuario) => {
    const nueva = { ...sesion, usuario }
    guardarSesion(nueva)
    setSesion(nueva)
  }

  const valor = {
    usuario: sesion?.usuario ?? null,
    esAdmin: sesion?.usuario?.rol === 'ADMIN',
    login,
    registrar,
    cerrarSesion,
    actualizarUsuario,
    aviso,
    setAviso,
  }
  return <AuthContext.Provider value={valor}>{children}</AuthContext.Provider>
}

// eslint-disable-next-line react-refresh/only-export-components
export const useAuth = () => useContext(AuthContext)
