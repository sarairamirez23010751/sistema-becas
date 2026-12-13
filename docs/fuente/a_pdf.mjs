// Convierte docs/fuente/html/*.html en docs/entregables/*.pdf con Chromium (Playwright).
// Uso: PLAYWRIGHT=<ruta>/node_modules/playwright/index.mjs node docs/fuente/a_pdf.mjs [filtro]
const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright')
import { readdirSync, mkdirSync } from 'fs'
import { dirname, join } from 'path'
import { fileURLToPath } from 'url'
const aqui = dirname(fileURLToPath(import.meta.url))
const salida = join(aqui, '..', 'entregables')
mkdirSync(salida, { recursive: true })
const filtro = process.argv[2] || ''
const b = await chromium.launch()
const p = await b.newPage()
for (const f of readdirSync(join(aqui, 'html')).filter((f) => f.endsWith('.html') && f.includes(filtro))) {
  await p.goto('file://' + join(aqui, 'html', f), { waitUntil: 'networkidle' })
  await p.pdf({
    path: join(salida, f.replace('.html', '.pdf')), format: 'Letter', preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7.5pt;color:#6b7774;width:100%;padding:0 2cm;font-family:Segoe UI,Noto Sans,sans-serif">Sistema de Becas Alimenticias</div>',
    footerTemplate: '<div style="font-size:7.5pt;color:#6b7774;width:100%;padding:0 2cm;text-align:right;font-family:Segoe UI,Noto Sans,sans-serif">Página <span class="pageNumber"></span> de <span class="totalPages"></span></div>',
    margin: { top: '2.2cm', bottom: '2.2cm', left: '2cm', right: '2cm' },
  })
  console.log('PDF:', f.replace('.html', '.pdf'))
}
await b.close()
