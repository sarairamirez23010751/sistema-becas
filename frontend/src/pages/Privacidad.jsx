import { Link } from 'react-router-dom'
import PaginaPublica from '../components/PaginaPublica'

export default function Privacidad() {
  return (
    <PaginaPublica titulo="Aviso de privacidad" ancho="medio">
      <p className="subtitulo">Última actualización: 13 de diciembre de 2026.</p>
      <div className="texto-legal">
        <h2>Responsable</h2>
        <p>La Coordinación de Becas del Instituto Tecnológico de Orizaba es responsable del tratamiento de los datos
          personales que se recaban en este sistema, conforme a la Ley General de Protección de Datos Personales en
          Posesión de Sujetos Obligados.</p>
        <h2>Datos que recabamos</h2>
        <ul>
          <li>Identificación y contacto: nombre, correo electrónico y teléfono (opcional).</li>
          <li>Datos escolares: número de control, carrera, semestre y promedio.</li>
          <li>Datos socioeconómicos de la solicitud: ingreso familiar mensual, número de dependientes y motivo.</li>
        </ul>
        <p>No se recaban datos sensibles como salud, religión u origen étnico.</p>
        <h2>Finalidades</h2>
        <p>Los datos se usan únicamente para evaluar las solicitudes de beca alimenticia, administrar a los
          beneficiarios y comunicarnos contigo sobre el estado de tu trámite. No se usan con fines comerciales ni se
          transfieren a terceros, salvo requerimiento de una autoridad competente.</p>
        <h2>Medidas de seguridad</h2>
        <p>Las contraseñas se guardan cifradas con BCrypt, la comunicación con el servidor viaja por HTTPS y solo el
          personal de la Coordinación de Becas puede consultar las solicitudes.</p>
        <h2>Derechos ARCO</h2>
        <p>Puedes solicitar el Acceso, la Rectificación, la Cancelación u Oposición al tratamiento de tus datos desde el
          formulario de <Link to="/contacto">contacto</Link> eligiendo el tipo «Derechos ARCO». Responderemos en un
          plazo máximo de 20 días hábiles. Tus datos de perfil también los puedes corregir desde «Mi perfil».</p>
        <h2>Conservación</h2>
        <p>Las solicitudes y los registros de beneficiarios se conservan durante el ciclo escolar en curso y un año
          adicional para fines de auditoría; después se eliminan.</p>
      </div>
      <p><Link to="/">Volver al inicio</Link></p>
    </PaginaPublica>
  )
}
