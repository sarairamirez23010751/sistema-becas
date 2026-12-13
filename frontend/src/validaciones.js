// Validaciones del lado del cliente (el backend vuelve a validar todo con Bean Validation)
export function validarPerfil(f) {
  const e = {}
  if (f.nombre.trim().length < 3) e.nombre = 'Escribe tu nombre completo (mínimo 3 caracteres)'
  if (!f.carrera.trim()) e.carrera = 'Escribe tu carrera'
  const sem = Number(f.semestre)
  if (!Number.isInteger(sem) || sem < 1 || sem > 14) e.semestre = 'El semestre va de 1 a 14'
  const prom = Number(f.promedio)
  if (f.promedio === '' || Number.isNaN(prom) || prom < 0 || prom > 100) e.promedio = 'El promedio va de 0 a 100'
  if (f.telefono && !/^\d{10}$/.test(f.telefono)) e.telefono = 'El teléfono debe tener 10 dígitos'
  return e
}
