import { Link } from 'react-router-dom'
import Logo from './Logo'

export default function PaginaPublica({ titulo, children, ancho = 'angosto' }) {
  return (
    <div className="publica">
      <a className="saltar" href="#contenido">Saltar al contenido</a>
      <header className="publica__cabecera">
        <Link to="/" aria-label="Ir al inicio"><Logo grande /></Link>
      </header>
      <main id="contenido" className={`tarjeta publica__tarjeta publica__tarjeta--${ancho}`}>
        <h1>{titulo}</h1>
        {children}
      </main>
      <footer className="publica__pie">
        <Link to="/privacidad">Aviso de privacidad</Link> · <Link to="/contacto">Contacto</Link>
      </footer>
    </div>
  )
}
