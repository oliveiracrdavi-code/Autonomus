// Motor ÓRBITA · render.js: renderiza um projeto de cenas em PNG (e MP4), com motion blur por amostragem do obturador.
// Porta generalizada do render.js do kit do dono (FONTE-008).
//
// uso: node render.js --projeto DIR [--frames 0-89,120] [--out DIR] [--escala 1|2] [--workers 4] [--mp4 ARQ.mp4] [--pular 1]
//   --pular 1 = retoma: não refaz quadros cujo PNG já existe
//   DIR/projeto.json  { "nome", "fps": 30, "total": N, "grao": 0.03 }
//   DIR/cenas/*.js    module.exports = { from, to, mb, shutter, z, preload(L, dir), draw(ctx, f, n, L) }
//   espaço de desenho = 1080 x 1920 (quadro nativo). --escala 2 = master 2160 x 3840.
const fs = require('fs'), path = require('path'), { spawn, spawnSync } = require('child_process');
const L = require('./lib');
const args = {}; process.argv.slice(2).forEach((a, i, arr) => { if (a.startsWith('--')) args[a.slice(2)] = arr[i + 1] && !arr[i + 1].startsWith('--') ? arr[i + 1] : true; });
if (!args.projeto) { console.error('uso: node render.js --projeto DIR [--frames a-b] [--out DIR] [--escala 1|2] [--workers N] [--mp4 ARQ]'); process.exit(1); }
const DIR = path.resolve(args.projeto);
const PJ = JSON.parse(fs.readFileSync(path.join(DIR, 'projeto.json'), 'utf8'));
const TOTAL = PJ.total, FPS = PJ.fps || 30, ESC = +(args.escala || 1);
const OUT = path.resolve(args.out || path.join(DIR, 'render', ESC === 1 ? 'frames' : `frames@${ESC}x`));
function parseFrames(s) {
  if (!s || s === true) return [...Array(TOTAL).keys()];
  return s.split(',').flatMap(p => { if (p.includes('-')) { const [a, b] = p.split('-').map(Number); return [...Array(b - a + 1).keys()].map(i => a + i); } return [Number(p)]; });
}
const frames = parseFrames(args.frames);
const NW = +(args.workers || 1);

if (NW > 1 && args.worker === undefined) {          // coordenador: divide os quadros entre processos e junta o MP4
  fs.mkdirSync(OUT, { recursive: true });
  var FILA = path.join(OUT, `.fila-${process.pid}`); fs.mkdirSync(FILA, { recursive: true });
  const t0 = Date.now(); let vivos = NW, falhou = false;
  for (let w = 0; w < NW; w++) {
    // fila dinâmica: todos os workers recebem a lista inteira e reservam quadro a quadro (arquivo .trava criado com 'wx'),
    // assim um trecho pesado (mergulho, chicote) não deixa os outros núcleos parados
    const p = spawn(process.execPath, ['--expose-gc', __filename, '--projeto', DIR, '--frames', String(args.frames || `0-${TOTAL - 1}`), '--out', OUT, '--escala', String(ESC), '--worker', String(w), '--fila', FILA].concat(args.pular ? ['--pular', '1'] : []), { stdio: ['ignore', 'inherit', 'inherit'], env: Object.assign({}, process.env, { MALLOC_ARENA_MAX: '2', MALLOC_MMAP_THRESHOLD_: '131072', MALLOC_TRIM_THRESHOLD_: '131072' }) });   // blocos grandes via mmap: memória volta ao sistema ao liberar
    p.on('exit', code => { if (code) falhou = true; if (--vivos === 0) fim(); });
  }
  function fim() {
    fs.rmSync(FILA, { recursive: true, force: true });
    console.log(`[render] ${frames.length} quadros em ${((Date.now() - t0) / 1000).toFixed(1)} s${falhou ? ' (COM FALHAS: confira os logs)' : ''}`);
    if (args.mp4 && !falhou) mp4();
  }
  return;
}
function mp4() {
  const saida = path.resolve(args.mp4);
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(OUT, 'r_%04d.png'), '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida], { stdio: 'inherit' });
  console.log(r.status === 0 ? `[render] MP4: ${saida}` : '[render] ffmpeg falhou');
}

const cenas = fs.readdirSync(path.join(DIR, 'cenas')).filter(f => f.endsWith('.js')).sort().map(f => require(path.join(DIR, 'cenas', f)));
const CW = Math.round(L.W * ESC), CH = Math.round(L.H * ESC);
L.setBase(ESC);
const main = L.createCanvas(CW, CH), mctx = main.getContext('2d');
const tmp = L.createCanvas(CW, CH), tctx = tmp.getContext('2d');
function drawAt(ctx, n) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = PJ.fundo || '#000'; ctx.fillRect(0, 0, CW, CH);
  ctx.setTransform(ESC, 0, 0, ESC, 0, 0);
  const act = cenas.filter(s => n >= s.from && n < s.to).sort((a, b) => (a.z ?? a.from) - (b.z ?? b.from));
  for (const s of act) { ctx.save(); s.draw(ctx, n - s.from, n, L); ctx.restore(); }
}
const ativo = (s, n) => n >= s.from && n < s.to;
// ORBITA_MB=N força N amostras em todo quadro (diagnóstico e pares "bonito × feio": ORBITA_MB=1 = sem motion blur)
function mbSamples(n) { if (process.env.ORBITA_MB) return Math.max(1, +process.env.ORBITA_MB); let m = 1; for (const s of cenas) if (ativo(s, n)) m = Math.max(m, typeof s.mb === 'function' ? s.mb(n - s.from) : (s.mb || 1)); return m; }
function shutterAt(n) { let v = 0.5; for (const s of cenas) if (ativo(s, n) && s.shutter) v = Math.max(v, typeof s.shutter === 'function' ? s.shutter(n - s.from) : s.shutter); return v; }
// A @napi-rs/canvas só devolve a memória nativa (ImageData, bitmaps do Skia) quando o coletor do V8 roda E o loop de
// eventos gira (finalizadores adiados). Um quadro com 22 amostras de motion blur é síncrono: sem "respirar", as
// construções de estilo de camada empilhavam ~4 GB por worker e o sistema matava os processos (OOM real na OM-R000).
// Medido: 120 getImageData de 1080×1920 sem respirar = +1 GB; com respira() a cada lote = estável.
const gcNativo = global.gc || (() => { try { require('v8').setFlagsFromString('--expose_gc'); return require('vm').runInNewContext('gc'); } catch (e) { return null; } })();
async function respira() { if (gcNativo) gcNativo(); await new Promise(r => setImmediate(r)); }
async function renderFrame(n) {
  L.curFrame = n;
  const S = mbSamples(n);
  if (S <= 1) drawAt(mctx, n);
  else {
    mctx.setTransform(1, 0, 0, 1, 0, 0);
    for (let i = 0; i < S; i++) {
      const off = (i / (S - 1) - 0.5) * shutterAt(n);          // obturador centrado no quadro (180° = 0,5)
      drawAt(tctx, Math.max(0, n + off));                        // sem amostras antes do quadro 0
      mctx.setTransform(1, 0, 0, 1, 0, 0); mctx.filter = 'none'; mctx.globalCompositeOperation = 'source-over';
      mctx.globalAlpha = 1 / (i + 1); mctx.drawImage(tmp, 0, 0);
      await respira();
    }
    mctx.globalAlpha = 1;
  }
  const g = PJ.grao ?? 0.03; if (g > 0 && !process.env.SEMGRAO) L.grain(mctx, n, g, ESC);
  return main;
}
(async () => {
  for (const s of cenas) if (s.preload) await s.preload(L, DIR);
  fs.mkdirSync(OUT, { recursive: true });
  const t0 = Date.now();
  for (const n of frames) {
    const arq = path.join(OUT, `r_${String(n).padStart(4, '0')}.png`);
    if (args.pular && fs.existsSync(arq)) continue;
    if (args.fila) { try { fs.closeSync(fs.openSync(path.join(args.fila, `${n}.trava`), 'wx')); } catch (e) { continue; } }
    const c = await renderFrame(n);
    fs.writeFileSync(arq + '.tmp', await c.encode('png')); fs.renameSync(arq + '.tmp', arq);   // nunca deixa PNG pela metade
    await respira();
    if (process.env.ORBITA_MEMLOG) { const u = process.memoryUsage(); const fx = require('./aefx.js').estado(); console.log(`[mem] q${n} rss ${(u.rss / 1e6) | 0} MB · heap ${(u.heapUsed / 1e6) | 0} · ext ${(u.external / 1e6) | 0} · ab ${(u.arrayBuffers / 1e6) | 0} · cache aefx ${fx.camadas} camadas / ${fx.mb} MB`); }
  }
  if (args.worker === undefined) {
    console.log(`[render] ${frames.length} quadros em ${((Date.now() - t0) / 1000).toFixed(1)} s → ${OUT}`);
    if (args.mp4) mp4();
  }
})().catch(e => { console.error(e); process.exit(1); });
