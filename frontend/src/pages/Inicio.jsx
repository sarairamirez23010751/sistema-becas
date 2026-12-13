import { Link } from 'react-router-dom'
import { Award, Clock, FileText, GraduationCap, Mail, Megaphone } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { useDatos } from '../useDatos'
import { formatoFecha } from '../api'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'

function Tarjeta({ Icono, valor, texto, a }) {
  return (
    <Link to={a} className="indicador">
      <Icono size={26} aria-hidden="true" />
      <span className="indicador__valor">{valor}</span>
      <span className="indicador__texto">{texto}</span>
    </Link>
  )
}

function InicioAdmin() {
  const { datos, cargando, error } = useDatos('/api/estadisticas')
  return (
    <Estado cargando={cargando} error={error}>
      {datos && (
        <>
          <div className="indicadores">
            <Tarjeta Icono={GraduationCap} valor={datos.estudiantes} texto="Estudiantes registrados" a="/app/estudiantes" />
            <Tarjeta Icono={Megaphone} valor={datos.convocatoriasAbiertas} texto="Convocatorias abiertas" a="/app/convocatorias" />
            <Tarjeta Icono={Clock} valor={datos.solicitudesPendientes} texto="Solicitudes por revisar" a="/app/solicitudes" />
            <Tarjeta Icono={Award} valor={datos.beneficiariosActivos} texto="Beneficiarios activos" a="/app/beneficiarios" />
            <Tarjeta Icono={Mail} valor={datos.mensajesSinAtender} texto="Mensajes sin atender" a="/app/mensajes" />
          </div>
          <section className="tarjeta">
            <h2>Ocupación del cupo por convocatoria</h2>
            <ul className="ocupacion">
              {datos.ocupacion.map((o) => {
                const pct = Math.min(100, Math.round((o.beneficiarios / o.cupo) * 100))
                return (
                  <li key={o.idConvocatoria}>
                    <div className="ocupacion__fila">
                      <span>{o.titulo}</span>
                      <span>{o.beneficiarios} de {o.cupo} ({pct} %)</span>
                    </div>
                    <div className="barra-progreso" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}
                      aria-label={`Ocupación de ${o.titulo}`}>
                      <span style={{ width: `${pct}%` }} />
                    </div>
                  </li>
                )
              })}
            </ul>
          </section>
        </>
      )}
    </Estado>
  )
}

function InicioEstudiante() {
  const sol = useDatos('/api/solicitudes/mias')
  const ben = useDatos('/api/beneficiarios/mios')
  const activo = ben.datos?.find((b) => b.estado === 'ACTIVO')
  return (
    <>
      {activo && (
        <section className="tarjeta tarjeta--destacada">
          <h2><Award size={22} aria-hidden="true" /> Eres beneficiario</h2>
          <p><strong>{activo.tituloConvocatoria}</strong> ({activo.tipoApoyo.toLowerCase()}). Vigente hasta el {formatoFecha(activo.fechaFinVigencia)}.</p>
        </section>
      )}
      <section className="tarjeta">
        <div className="seccion__cabecera">
          <h2>Mis solicitudes recientes</h2>
          <Link className="boton boton--secundario" to="/app/convocatorias"><Megaphone size={18} aria-hidden="true" /> Ver convocatorias</Link>
        </div>
        <Estado cargando={sol.cargando} error={sol.error} vacio={sol.datos?.length === 0}
          textoVacio="Todavía no envías solicitudes. Revisa las convocatorias abiertas.">
          <ul className="lista-simple">
            {sol.datos?.slice(0, 5).map((s) => (
              <li key={s.idSolicitud}>
                <FileText size={18} aria-hidden="true" />
                <span>{s.tituloConvocatoria}</span>
                <Insignia valor={s.estado} />
              </li>
            ))}
          </ul>
        </Estado>
      </section>
    </>
  )
}

export default function Inicio() {
  const { usuario, esAdmin } = useAuth()
  return (
    <>
      <h1>Hola, {usuario.nombre.split(' ')[0]}</h1>
      <p className="subtitulo">{esAdmin ? 'Resumen del programa de becas alimenticias.' : 'Aquí ves el estado de tus trámites.'}</p>
      {esAdmin ? <InicioAdmin /> : <InicioEstudiante />}
    </>
  )
}
