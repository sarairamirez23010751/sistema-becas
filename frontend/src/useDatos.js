import { useCallback, useEffect, useState } from 'react'
import { api } from './api'

/**
 * Carga datos de un endpoint (si ruta es null no hace nada).
 * recargar() vuelve a pedirlos después de crear, editar o borrar.
 */
export function useDatos(ruta) {
  const [estado, setEstado] = useState({ datos: null, cargando: Boolean(ruta), error: '' })
  const [version, setVersion] = useState(0)

  useEffect(() => {
    if (!ruta) return undefined
    let vigente = true // evita escribir el resultado de una petición vieja
    api(ruta)
      .then((datos) => vigente && setEstado({ datos, cargando: false, error: '' }))
      .catch((e) => vigente && setEstado((s) => ({ ...s, cargando: false, error: e.message })))
    return () => {
      vigente = false
    }
  }, [ruta, version])

  const recargar = useCallback(() => setVersion((v) => v + 1), [])

  return { ...estado, recargar }
}
