export default function Logo({ grande = false }) {
  return (
    <span className={`logo ${grande ? 'logo--grande' : ''}`}>
      <svg viewBox="0 0 32 32" width={grande ? 44 : 30} height={grande ? 44 : 30} aria-hidden="true">
        <rect width="32" height="32" rx="8" fill="#1B5E52" />
        <path d="M9 20c0-4 3-7 7-7s7 3 7 7H9z" fill="#F2A65A" />
        <rect x="7" y="21" width="18" height="2.5" rx="1.25" fill="#fff" />
        <path d="M16 8v3" stroke="#fff" strokeWidth="2" strokeLinecap="round" />
      </svg>
      <span>Becas <strong>Alimenticias</strong></span>
    </span>
  )
}
