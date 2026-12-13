import { Navigate, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

/** Control de acceso en el frontend. El backend vuelve a validar el rol en cada endpoint. */
export default function RutaProtegida({ rol, children }) {
  const { usuario } = useAuth()
  const ubicacion = useLocation()
  if (!usuario) return <Navigate to="/login" replace state={{ desde: ubicacion.pathname }} />
  if (rol && usuario.rol !== rol) return <Navigate to="/app" replace />
  return children
}
