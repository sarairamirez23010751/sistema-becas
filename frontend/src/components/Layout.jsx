import { useState } from 'react'
import { NavLink, Outlet, useNavigate } from 'react-router-dom'
import {
  Award, FileText, GraduationCap, Home, LogOut, Mail, Megaphone, Menu, UserCircle, Users, X,
} from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import Insignia from './Insignia'
import Logo from './Logo'

const MENU = {
  ADMIN: [
    { a: '/app', texto: 'Inicio', Icono: Home, fin: true },
    { a: '/app/estudiantes', texto: 'Estudiantes', Icono: GraduationCap },
    { a: '/app/convocatorias', texto: 'Convocatorias', Icono: Megaphone },
    { a: '/app/solicitudes', texto: 'Solicitudes', Icono: FileText },
    { a: '/app/beneficiarios', texto: 'Beneficiarios', Icono: Award },
    { a: '/app/usuarios', texto: 'Usuarios', Icono: Users },
    { a: '/app/mensajes', texto: 'Mensajes', Icono: Mail },
  ],
  ESTUDIANTE: [
    { a: '/app', texto: 'Inicio', Icono: Home, fin: true },
    { a: '/app/convocatorias', texto: 'Convocatorias', Icono: Megaphone },
    { a: '/app/solicitudes', texto: 'Mis solicitudes', Icono: FileText },
  ],
}

export default function Layout() {
  const { usuario, cerrarSesion } = useAuth()
  const [menuAbierto, setMenuAbierto] = useState(false)
  const navegar = useNavigate()
  const cerrarMenu = () => setMenuAbierto(false)

  const salir = () => {
    cerrarSesion()
    navegar('/login')
  }

  return (
    <div className="app">
      <a className="saltar" href="#contenido">Saltar al contenido</a>
      <header className="barra">
        <button
          className="boton-icono barra__menu"
          onClick={() => setMenuAbierto((v) => !v)}
          aria-expanded={menuAbierto}
          aria-controls="menu-lateral"
          aria-label={menuAbierto ? 'Cerrar menú' : 'Abrir menú'}
        >
          {menuAbierto ? <X size={22} aria-hidden="true" /> : <Menu size={22} aria-hidden="true" />}
        </button>
        <Logo />
        <div className="barra__usuario">
          <span className="barra__nombre">{usuario.nombre}</span>
          <Insignia valor={usuario.rol} />
        </div>
      </header>

      <nav id="menu-lateral" className={`lateral ${menuAbierto ? 'lateral--abierto' : ''}`} aria-label="Menú principal">
        <ul>
          {MENU[usuario.rol].map(({ a, texto, Icono, fin }) => (
            <li key={a}>
              <NavLink to={a} end={fin} onClick={cerrarMenu}>
                <Icono size={20} aria-hidden="true" />
                {texto}
              </NavLink>
            </li>
          ))}
        </ul>
        <ul className="lateral__pie">
          <li>
            <NavLink to="/app/perfil" onClick={cerrarMenu}>
              <UserCircle size={20} aria-hidden="true" />
              Mi perfil
            </NavLink>
          </li>
          <li>
            <button type="button" onClick={salir}>
              <LogOut size={20} aria-hidden="true" />
              Cerrar sesión
            </button>
          </li>
        </ul>
      </nav>

      <main id="contenido" className="contenido" tabIndex={-1}>
        <Outlet />
      </main>
      <footer className="pie">
        <span>Sistema de Becas Alimenticias · Instituto Tecnológico de Orizaba</span>
        <span>
          <a href="/privacidad">Aviso de privacidad</a> · <a href="/contacto">Contacto y derechos ARCO</a>
        </span>
      </footer>
    </div>
  )
}
