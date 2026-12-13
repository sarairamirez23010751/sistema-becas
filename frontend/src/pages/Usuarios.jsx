import { useState } from 'react'
import { Pencil, Plus, Trash2 } from 'lucide-react'
import { api, formatoFecha } from '../api'
import { useAuth } from '../context/AuthContext'
import { useDatos } from '../useDatos'
import Alerta from '../components/Alerta'
import Campo from '../components/Campo'
import Estado from '../components/Estado'
import Insignia from '../components/Insignia'
import Modal from '../components/Modal'

export default function Usuarios() {
  const { usuario: yo } = useAuth()
  const { datos, cargando, error, recargar } = useDatos('/api/usuarios')
  const [editando, setEditando] = useState(null) // null | {} (nuevo) | usuario
  const [borrando, setBorrando] = useState(null)
  const [mensaje, setMensaje] = useState({ tipo: '', texto: '' })

  const eliminar = async () => {
    try {
      await api(`/api/usuarios/${borrando.idUsuario}`, { metodo: 'DELETE' })
      setMensaje({ tipo: 'exito', texto: `Se eliminó la cuenta de ${borrando.nombre}.` })
      recargar()
    } catch (e) {
      setMensaje({ tipo: 'error', texto: e.message })
    } finally {
      setBorrando(null)
    }
  }

  return (
    <>
      <div className="seccion__cabecera">
        <div>
          <h1>Usuarios</h1>
          <p className="subtitulo">Cuentas de acceso. Los estudiantes se registran desde la página pública.</p>
        </div>
        <button className="boton boton--primario" onClick={() => { setMensaje({}); setEditando({}) }}>
          <Plus size={18} aria-hidden="true" /> Nuevo administrador
        </button>
      </div>
      <Alerta tipo={mensaje.tipo}>{mensaje.texto}</Alerta>
      <Estado cargando={cargando} error={error} vacio={datos?.length === 0}>
        <div className="tabla-contenedor">
          <table>
            <caption className="solo-lector">Lista de usuarios</caption>
            <thead>
              <tr><th scope="col">ID</th><th scope="col">Nombre</th><th scope="col">Correo</th><th scope="col">Rol</th><th scope="col">Estado</th><th scope="col">Registro</th><th scope="col"><span className="solo-lector">Acciones</span></th></tr>
            </thead>
            <tbody>
              {datos?.map((u) => (
                <tr key={u.idUsuario}>
                  <td data-titulo="ID">{u.idUsuario}</td>
                  <td data-titulo="Nombre">{u.nombre}</td>
                  <td data-titulo="Correo">{u.correo}</td>
                  <td data-titulo="Rol"><Insignia valor={u.rol} /></td>
                  <td data-titulo="Estado">{u.activo ? 'Activo' : 'Desactivado'}</td>
                  <td data-titulo="Registro">{formatoFecha(u.fechaRegistro)}</td>
                  <td className="acciones">
                    <button className="boton-icono" onClick={() => { setMensaje({}); setEditando(u) }} aria-label={`Editar a ${u.nombre}`}>
                      <Pencil size={18} aria-hidden="true" />
                    </button>
                    {u.idUsuario !== yo.idUsuario && (
                      <button className="boton-icono boton-icono--peligro" onClick={() => setBorrando(u)} aria-label={`Eliminar a ${u.nombre}`}>
                        <Trash2 size={18} aria-hidden="true" />
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Estado>

      <Modal abierto={!!editando} titulo={editando?.idUsuario ? 'Editar usuario' : 'Nuevo administrador'} onCerrar={() => setEditando(null)}>
        <FormUsuario usuario={editando} onGuardado={(texto) => { setEditando(null); setMensaje({ tipo: 'exito', texto }); recargar() }} />
      </Modal>

      <Modal abierto={!!borrando} titulo="Eliminar usuario" onCerrar={() => setBorrando(null)}>
        <p>¿Eliminar la cuenta de <strong>{borrando?.nombre}</strong>? {borrando?.rol === 'ESTUDIANTE' && 'También se eliminarán su perfil, sus solicitudes y sus beneficios.'} Esta acción no se puede deshacer.</p>
        <div className="acciones-form">
          <button className="boton boton--secundario" onClick={() => setBorrando(null)}>Cancelar</button>
          <button className="boton boton--peligro" onClick={eliminar}><Trash2 size={18} aria-hidden="true" /> Eliminar</button>
        </div>
      </Modal>
    </>
  )
}

function FormUsuario({ usuario, onGuardado }) {
  const nuevo = !usuario?.idUsuario
  const [f, setF] = useState({
    nombre: usuario?.nombre ?? '', correo: usuario?.correo ?? '', contrasena: '',
    rol: usuario?.rol ?? 'ADMIN', activo: usuario?.activo ?? true,
  })
  const [errores, setErrores] = useState({})
  const [error, setError] = useState('')
  const [enviando, setEnviando] = useState(false)

  const enviar = async (ev) => {
    ev.preventDefault()
    const e = {}
    if (f.nombre.trim().length < 3) e.nombre = 'Mínimo 3 caracteres'
    if (!/^\S+@\S+\.\S+$/.test(f.correo)) e.correo = 'Escribe un correo válido'
    if ((nuevo || f.contrasena) && !/^(?=.*[A-Za-z])(?=.*\d).{8,72}$/.test(f.contrasena))
      e.contrasena = 'Mínimo 8 caracteres, con al menos una letra y un número'
    setErrores(e)
    if (Object.keys(e).length) return
    setEnviando(true)
    setError('')
    try {
      if (nuevo) await api('/api/usuarios', { metodo: 'POST', cuerpo: f })
      else await api(`/api/usuarios/${usuario.idUsuario}`, { metodo: 'PUT', cuerpo: f })
      onGuardado(nuevo ? 'Administrador creado.' : 'Usuario actualizado.')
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
      <Campo etiqueta="Nombre" requerido value={f.nombre} onChange={(e) => setF({ ...f, nombre: e.target.value })} error={errores.nombre} />
      <Campo etiqueta="Correo electrónico" type="email" requerido value={f.correo} onChange={(e) => setF({ ...f, correo: e.target.value })} error={errores.correo} />
      <Campo etiqueta={nuevo ? 'Contraseña' : 'Nueva contraseña (opcional)'} type="password" autoComplete="new-password" requerido={nuevo}
        value={f.contrasena} onChange={(e) => setF({ ...f, contrasena: e.target.value })} error={errores.contrasena}
        ayuda={nuevo ? 'Mínimo 8 caracteres, con letras y números.' : 'Déjala vacía para conservar la actual.'} />
      {!nuevo && (
        <div className="casilla">
          <input id="activo" type="checkbox" checked={f.activo} onChange={(e) => setF({ ...f, activo: e.target.checked })} />
          <label htmlFor="activo">Cuenta activa (puede iniciar sesión)</label>
        </div>
      )}
      <div className="acciones-form">
        <button className="boton boton--primario" disabled={enviando}>{enviando ? 'Guardando…' : 'Guardar'}</button>
      </div>
    </form>
  )
}
