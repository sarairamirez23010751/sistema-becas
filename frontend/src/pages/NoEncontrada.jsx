import { Link } from 'react-router-dom'
import PaginaPublica from '../components/PaginaPublica'

export default function NoEncontrada() {
  return (
    <PaginaPublica titulo="Página no encontrada">
      <p>La dirección que buscas no existe o cambió de lugar.</p>
      <Link className="boton boton--primario" to="/">Ir al inicio</Link>
    </PaginaPublica>
  )
}
