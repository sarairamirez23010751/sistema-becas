// Convierte salidas reales de la terminal (archivos .txt) en capturas PNG con aspecto de terminal.
// Uso: PLAYWRIGHT=<ruta a playwright/index.mjs> node terminal_a_png.mjs <salida.png> "<título>" <archivo.txt> [más .txt...]
import { readFileSync } from 'node:fs'
const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright')
const [salida, titulo, ...archivos] = process.argv.slice(2)
const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const texto = archivos.map((a) => readFileSync(a, 'utf8')).join('\n')
  .replace(/\x1b\[[0-9;]*m/g, '')        // quita colores ANSI
  .split('\n').filter((l, i, arr) => !(l.trim() === '' && (arr[i - 1] ?? '').trim() === '')).join('\n')
const color = esc(texto)
  .replace(/^(\$ .*)$/gm, '<span class="cmd">$1</span>')
  .replace(/(✓|HTTP 200|(?<![\d.])0\.00%)/g, '<span class="ok">$1</span>')
  .replace(/(✗|HTTP (?:4|5)\d\d|\[error\]|ERROR)/g, '<span class="mal">$1</span>')
const html = `<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:#e9edec;padding:14px;font-family:'DejaVu Sans Mono',monospace}
.v{background:#1e2423;border-radius:8px;box-shadow:0 2px 8px #0003;overflow:hidden;width:1000px}
.b{background:#323b39;color:#d8dfdd;font:13px 'Noto Sans',sans-serif;padding:7px 12px;display:flex;gap:7px;align-items:center}
.b i{width:11px;height:11px;border-radius:50%;display:inline-block}
pre{margin:0;padding:12px 14px;color:#e4ebe9;font-size:12.5px;line-height:1.4;white-space:pre-wrap;word-break:break-all}
.cmd{color:#8fd3c4;font-weight:bold}.ok{color:#8ee08a}.mal{color:#ff8a80}</style>
<div class="v"><div class="b"><i style="background:#ff5f56"></i><i style="background:#ffbd2e"></i><i style="background:#27c93f"></i>&nbsp;${esc(titulo)}</div><pre>${color}</pre></div>`
const nav = await chromium.launch()
const p = await nav.newPage({ viewport: { width: 1030, height: 400 }, deviceScaleFactor: 1.5 })
await p.setContent(html)
await p.locator('.v').screenshot({ path: salida })
await nav.close()
console.log('PNG:', salida)
