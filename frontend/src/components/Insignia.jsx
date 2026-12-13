const TEXTOS = {
  PENDIENTE: 'Pendiente', APROBADA: 'Aprobada', RECHAZADA: 'Rechazada', CANCELADA: 'Cancelada',
  ABIERTA: 'Abierta', CERRADA: 'Cerrada', ACTIVO: 'Activo', BAJA: 'Baja',
  ADMIN: 'Administrador', ESTUDIANTE: 'Estudiante',
  DESAYUNO: 'Desayuno', COMIDA: 'Comida', DESPENSA: 'Despensa', VALE: 'Vale',
  DUDA: 'Duda', QUEJA: 'Queja', DERECHOS_ARCO: 'Derechos ARCO', OTRO: 'Otro',
}

/** Insignia de estado: el color nunca es la única señal, siempre lleva texto. */
export default function Insignia({ valor }) {
  return <span className={`insignia insignia--${String(valor).toLowerCase()}`}>{TEXTOS[valor] ?? valor}</span>
}

// eslint-disable-next-line react-refresh/only-export-components
export const textoDe = (v) => TEXTOS[v] ?? v
