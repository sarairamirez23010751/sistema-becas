import { Navigate, Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import RutaProtegida from './components/RutaProtegida'
import { useAuth } from './context/AuthContext'
import Login from './pages/Login'
import Registro from './pages/Registro'
import Privacidad from './pages/Privacidad'
import Contacto from './pages/Contacto'
import Inicio from './pages/Inicio'
import Estudiantes from './pages/Estudiantes'
import Usuarios from './pages/Usuarios'
import Convocatorias from './pages/Convocatorias'
import Solicitudes from './pages/Solicitudes'
import Beneficiarios from './pages/Beneficiarios'
import Mensajes from './pages/Mensajes'
import Perfil from './pages/Perfil'
import NoEncontrada from './pages/NoEncontrada'

export default function App() {
  const { usuario } = useAuth()
  return (
    <Routes>
      <Route path="/" element={<Navigate to={usuario ? '/app' : '/login'} replace />} />
      <Route path="/login" element={usuario ? <Navigate to="/app" replace /> : <Login />} />
      <Route path="/registro" element={usuario ? <Navigate to="/app" replace /> : <Registro />} />
      <Route path="/privacidad" element={<Privacidad />} />
      <Route path="/contacto" element={<Contacto />} />

      <Route path="/app" element={<RutaProtegida><Layout /></RutaProtegida>}>
        <Route index element={<Inicio />} />
        <Route path="convocatorias" element={<Convocatorias />} />
        <Route path="solicitudes" element={<Solicitudes />} />
        <Route path="perfil" element={<Perfil />} />
        <Route path="estudiantes" element={<RutaProtegida rol="ADMIN"><Estudiantes /></RutaProtegida>} />
        <Route path="usuarios" element={<RutaProtegida rol="ADMIN"><Usuarios /></RutaProtegida>} />
        <Route path="beneficiarios" element={<RutaProtegida rol="ADMIN"><Beneficiarios /></RutaProtegida>} />
        <Route path="mensajes" element={<RutaProtegida rol="ADMIN"><Mensajes /></RutaProtegida>} />
      </Route>
      <Route path="*" element={<NoEncontrada />} />
    </Routes>
  )
}
