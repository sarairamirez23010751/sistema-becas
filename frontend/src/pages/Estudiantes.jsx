import { useMemo, useState } from 'react'
import { Pencil, Search } from 'lucide-react'
import { api } from '../api'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import Estado from '../components/Estado'
import Modal from '../components/Modal'
import { validarPerfil } from '../validaciones'

export default function Estudiantes() {
  const { datos, cargando, error, recargar } = useDatos('/api/estudiantes')
  const [busqueda, setBusqueda] = useState('')
  const [editando, setEditando] = useState(null)
  const [exito, setExito] = useState('')

  const filtrados = useMemo(() => {
    const q = busqueda.trim().toLowerCase()
    return (datos ?? []).filter((e) => !q || e.nombre.toLowerCase().includes(q) || e.numeroControl.includes(q) || e.carrera.toLowerCase().includes(q))
  }, [datos, busqueda])

  return (
    <>
      <h1>Estudiantes</h1>
      <p className="subtitulo">Estudiantes registrados en el sistema.</p>
      <Alerta tipo="exito">{exito}</Alerta>
      <div className="herramientas">
        <label className="buscador">
          <Search size={18} aria-hidden="true" />
          <span className="solo-lector">Buscar estudiante</span>
          <input type="search" placeholder="Buscar por nombre, número de control o carrera" value={busqueda} onChange={(e) => setBusqueda(e.target.value)} />
        </label>
      </div>
      <Estado cargando={cargando} error={error} vacio={filtrados.length === 0} textoVacio="No hay estudiantes que coincidan.">
        <div className="tabla-contenedor">
          <table>
            <caption className="solo-lector">Lista de estudiantes</caption>
            <thead>
              <tr><th scope="col">No. control</th><th scope="col">Nombre</th><th scope="col">Carrera</th><th scope="col">Semestre</th><th scope="col">Promedio</th><th scope="col">Correo</th><th scope="col"><span className="solo-lector">Acciones</span></th></tr>
            </thead>
            <tbody>
              {filtrados.map((e) => (
                <tr key={e.idEstudiante}>
                  <td data-titulo="No. control">{e.numeroControl}</td>
                  <td data-titulo="Nombre">{e.nombre}</td>
                  <td data-titulo="Carrera">{e.carrera}</td>
                  <td data-titulo="Semestre">{e.semestre}</td>
                  <td data-titulo="Promedio">{Number(e.promedio).toFixed(2)}</td>
                  <td data-titulo="Correo">{e.correo}</td>
                  <td>
                    <button className="boton-icono" onClick={() => { setExito(''); setEditando(e) }} aria-label={`Editar a ${e.nombre}`}>
                      <Pencil size={18} aria-hidden="true" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Estado>
      <Modal abierto={!!editando} titulo="Editar estudiante" onCerrar={() => setEditando(null)}>
        <FormEstudiante estudiante={editando} onGuardado={() => { setEditando(null); setExito('Estudiante actualizado.'); recargar() }} />
      </Modal>
    </>
  )
}

export function FormEstudiante({ estudiante, onGuardado, ruta }) {
  const [f, setF] = useState({
    nombre: estudiante.nombre, carrera: estudiante.carrera, semestre: String(estudiante.semestre),
    promedio: String(estudiante.promedio), telefono: estudiante.telefono ?? '',
  })
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)
  const cambiar = (c) => (ev) => setF({ ...f, [c]: ev.target.value })

  const enviar = async (ev) => {
    ev.preventDefault()
    const e = validarPerfil(f)
    setErrores(e)
    if (Object.keys(e).length) return
    setEnviando(true)
    setError('')
    try {
      const r = await api(ruta ?? `/api/estudiantes/${estudiante.idEstudiante}`, {
        metodo: 'PUT', cuerpo: { ...f, semestre: Number(f.semestre), promedio: Number(f.promedio) },
      })
      onGuardado(r)
    } catch (err) {
      setError(err.message)
      setErrores(err.campos)
    } finally {
      setEnviando(false)
    }
  }

  return (
    <form onSubmit={enviar} noValidate>
      <Alerta tipo="error">{error}</Alerta>
      <p className="ayuda">No. de control: <strong>{estudiante.numeroControl}</strong> · Correo: <strong>{estudiante.correo}</strong></p>
      <Campo etiqueta="Nombre completo" requerido value={f.nombre} onChange={cambiar('nombre')} error={errores.nombre} />
      <Campo etiqueta="Carrera" requerido value={f.carrera} onChange={cambiar('carrera')} error={errores.carrera} />
      <div className="rejilla-2">
        <Campo etiqueta="Semestre" type="number" min={1} max={14} requerido value={f.semestre} onChange={cambiar('semestre')} error={errores.semestre} />
        <Campo etiqueta="Promedio" type="number" step="0.01" min={0} max={100} requerido value={f.promedio} onChange={cambiar('promedio')} error={errores.promedio} />
      </div>
      <Campo etiqueta="Teléfono" type="tel" maxLength={10} value={f.telefono} onChange={cambiar('telefono')} error={errores.telefono} />
      <div className="acciones-form">
        <button className="boton boton--primario" disabled={enviando}>{enviando ? 'Guardando…' : 'Guardar cambios'}</button>
      </div>
    </form>
  )
}
