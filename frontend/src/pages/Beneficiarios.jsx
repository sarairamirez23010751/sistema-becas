import { useState } from 'react'
import { UserMinus } from 'lucide-react'
import { api, formatoFecha } from '../api'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'
import Modal from '../components/Modal'

export default function Beneficiarios() {
  const { datos, cargando, error, recargar } = useDatos('/api/beneficiarios')
  const [baja, setBaja] = useState(null)
  const [motivo, setMotivo] = useState('')
  const [errorMotivo, setErrorMotivo] = useState('')
  const [mensaje, setMensaje] = useState({})

  const confirmar = async () => {
    if (motivo.trim().length < 10) {
      setErrorMotivo('Escribe el motivo de la baja (al menos 10 caracteres)')
      return
    }
    try {
      await api(`/api/beneficiarios/${baja.idBeneficiario}/baja`, { metodo: 'PUT', cuerpo: { motivo } })
      setMensaje({ tipo: 'exito', texto: `${baja.nombreEstudiante} fue dado de baja; su lugar quedó libre.` })
      recargar()
    } catch (e) {
      setMensaje({ tipo: 'error', texto: e.message })
    }
    setBaja(null)
  }

  return (
    <>
      <h1>Beneficiarios</h1>
      <p className="subtitulo">Estudiantes con beca alimenticia asignada.</p>
      <Alerta tipo={mensaje.tipo}>{mensaje.texto}</Alerta>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0} textoVacio="Aún no hay beneficiarios.">
        <div className="tabla-contenedor">
          <table>
            <caption className="solo-lector">Beneficiarios</caption>
            <thead>
              <tr><th scope="col">No. control</th><th scope="col">Estudiante</th><th scope="col">Carrera</th><th scope="col">Convocatoria</th><th scope="col">Apoyo</th><th scope="col">Vigencia</th><th scope="col">Estado</th><th scope="col"><span className="solo-lector">Acciones</span></th></tr>
            </thead>
            <tbody>
              {datos?.map((b) => (
                <tr key={b.idBeneficiario}>
                  <td data-titulo="No. control">{b.numeroControl}</td>
                  <td data-titulo="Estudiante">{b.nombreEstudiante}</td>
                  <td data-titulo="Carrera">{b.carrera}</td>
                  <td data-titulo="Convocatoria">{b.tituloConvocatoria}</td>
                  <td data-titulo="Apoyo"><Insignia valor={b.tipoApoyo} /></td>
                  <td data-titulo="Vigencia">{formatoFecha(b.fechaAlta)} – {formatoFecha(b.fechaFinVigencia)}</td>
                  <td data-titulo="Estado"><Insignia valor={b.estado} />{b.motivoBaja && <><br /><small>{b.motivoBaja}</small></>}</td>
                  <td>
                    {b.estado === 'ACTIVO' && (
                      <button className="boton-icono boton-icono--peligro" onClick={() => { setMotivo(''); setErrorMotivo(''); setBaja(b) }} aria-label={`Dar de baja a ${b.nombreEstudiante}`}>
                        <UserMinus size={18} aria-hidden="true" />
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Estado>
      <Modal abierto={!!baja} titulo="Dar de baja" onCerrar={() => setBaja(null)}>
        <p>Dar de baja a <strong>{baja?.nombreEstudiante}</strong> de «{baja?.tituloConvocatoria}». El registro se conserva en el historial.</p>
        <Campo etiqueta="Motivo de la baja" como="textarea" rows={3} requerido maxLength={300} value={motivo} onChange={(e) => setMotivo(e.target.value)} error={errorMotivo} />
        <div className="acciones-form">
          <button className="boton boton--secundario" onClick={() => setBaja(null)}>Cancelar</button>
          <button className="boton boton--peligro" onClick={confirmar}>Confirmar baja</button>
        </div>
      </Modal>
    </>
  )
}
