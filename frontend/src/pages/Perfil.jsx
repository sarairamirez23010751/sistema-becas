import { useState } from 'react'
import { useAuth } from '../context/AuthContext'
import { useDatos } from '../useDatos'
import { formatoFecha } from '../api'
import Alerta from '../components/Alerta'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'
import { FormEstudiante } from './Estudiantes'

export default function Perfil() {
  const { usuario, esAdmin, actualizarUsuario } = useAuth()
  return (
    <>
      <h1>Mi perfil</h1>
      <section className="tarjeta">
        <dl className="datos datos--detalle">
          <div><dt>Nombre</dt><dd>{usuario.nombre}</dd></div>
          <div><dt>Correo</dt><dd>{usuario.correo}</dd></div>
          <div><dt>Rol</dt><dd><Insignia valor={usuario.rol} /></dd></div>
          <div><dt>Miembro desde</dt><dd>{formatoFecha(usuario.fechaRegistro)}</dd></div>
        </dl>
      </section>
      {!esAdmin && <PerfilEstudiante onCambio={(nombre) => actualizarUsuario({ ...usuario, nombre })} />}
    </>
  )
}

function PerfilEstudiante({ onCambio }) {
  const { datos, cargando, error, recargar } = useDatos('/api/estudiantes/mi-perfil')
  const [exito, setExito] = useState('')
  return (
    <section className="tarjeta">
      <h2>Datos escolares</h2>
      <p className="ayuda">Mantén tus datos al día (derecho de rectificación). Para cambiar tu correo o número de control, usa el formulario de contacto.</p>
      <Alerta tipo="exito">{exito}</Alerta>
      <Estado cargando={cargando} error={error}>
        {datos && (
          <FormEstudiante key={datos.idEstudiante + String(datos.promedio) + datos.nombre} estudiante={datos} ruta="/api/estudiantes/mi-perfil"
            onGuardado={(r) => { setExito('Tus datos se actualizaron.'); onCambio(r.nombre); recargar() }} />
        )}
      </Estado>
    </section>
  )
}
