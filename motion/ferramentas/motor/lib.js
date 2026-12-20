// Motor ÓRBITA · lib.js: biblioteca de composição (camadas, keyframes, texto com estilos de camada, luz, fundo).
// Porta do motor do kit de engenharia reversa do dono (FONTE-008, recriação do V11 quadro a quadro), adaptada para o
// espaço nativo do Reel: 1080 x 1920. Saída em 2x (2160 x 3840) via setBase(2).
// Regras herdadas do kit (cap. 15 do manual): L.kf NÃO tem 3º argumento de easing (o easing vai em cada chave);
// escala/opacidade vindas de back/elastic usam limiar > 1e-3; cortes secos com fronteira em n,5.
const { createCanvas, GlobalFonts, loadImage, Path2D } = require('@napi-rs/canvas');
const fs = require('fs'), path = require('path');
// fontes: Inter e Inter Display do sistema + as famílias OFL do repositório (fontes/<família>/*.woff2, ver fontes/README.md),
// registradas com o nome da família para o CSS de fonte funcionar ("800 120px Montserrat")
const SISTEMA = '/usr/share/fonts/opentype/inter';
if (fs.existsSync(SISTEMA) && !GlobalFonts.has('Inter Display')) GlobalFonts.loadFontsFromDir(SISTEMA);
// Cada arquivo vira um apelido único ("OM montserrat 800", "OM montserrat 700i"): a @napi-rs/canvas 1.2 NÃO casa o peso
// quando várias variantes dividem o mesmo nome (medido: Montserrat 400 e 800 saíam idênticas). L.font() escolhe o
// arquivo do peso mais próximo, como o CSS faria. Use sempre L.font() (nunca ctx.font escrito à mão) com essas famílias.
const NOMES = { 'montserrat': 'Montserrat', 'inter-tight': 'Inter Tight', 'instrument-serif': 'Instrument Serif', 'archivo-black': 'Archivo Black', 'bricolage-grotesque': 'Bricolage Grotesque' };
const PASTA_FONTES = path.join(__dirname, 'fontes'), VARIANTES = {};
if (fs.existsSync(PASTA_FONTES)) for (const fam of fs.readdirSync(PASTA_FONTES)) {
  const d = path.join(PASTA_FONTES, fam);
  if (!fs.statSync(d).isDirectory()) continue;
  for (const f of fs.readdirSync(d)) {
    const m = f.match(/-(\d{3})-(normal|italic)\.(woff2?|ttf|otf)$/i);
    if (!m) continue;
    const alias = `OM ${fam} ${m[1]}${m[2] === 'italic' ? 'i' : ''}`;
    if (!GlobalFonts.has(alias)) GlobalFonts.registerFromPath(path.join(d, f), alias);
    (VARIANTES[NOMES[fam] || fam] = VARIANTES[NOMES[fam] || fam] || []).push({ w: +m[1], it: m[2] === 'italic', alias });
  }
}
const W = 1080, H = 1920;

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const E = {
  lin: t => t,
  in: t => t * t * t,
  out: t => 1 - Math.pow(1 - t, 3),
  io: t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  out2: t => 1 - (1 - t) * (1 - t),
  in2: t => t * t,
  io2: t => t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2,
  out5: t => 1 - Math.pow(1 - t, 5),
  in5: t => t ** 5,
  expo: t => t === 1 ? 1 : 1 - Math.pow(2, -10 * t),
  expoIn: t => t === 0 ? 0 : Math.pow(2, 10 * t - 10),
  expoIO: t => t === 0 ? 0 : t === 1 ? 1 : t < 0.5 ? Math.pow(2, 20 * t - 10) / 2 : (2 - Math.pow(2, -20 * t + 10)) / 2,
  back: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  backS: t => { const c1 = 1.0, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  elastic: t => t === 0 ? 0 : t === 1 ? 1 : Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * (2 * Math.PI) / 3) + 1,
};
// keyframes: [[t, v, ease?], ...]; o easing vale para o trecho que COMEÇA naquela chave (padrão 'io' = Easy Ease do AE).
function kf(t, keys) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, v0, e] = keys[i], [t1, v1] = keys[i + 1];
    if (t <= t1) {
      const p = (E[e || 'io'] || e)((t - t0) / (t1 - t0));
      if (Array.isArray(v0)) return v0.map((a, j) => lerp(a, v1[j], p));
      return lerp(v0, v1, p);
    }
  }
  return keys[keys.length - 1][1];
}
// mola amortecida (overshoot natural, sem a cara "back" de easing de IA): 0 → 1
function mola(t, { freq = 2.2, amort = 0.55 } = {}) {
  if (t <= 0) return 0; if (t >= 1.6) return 1;
  const w = 2 * Math.PI * freq, z = amort;
  return 1 - Math.exp(-z * w * t) * Math.cos(w * Math.sqrt(1 - z * z) * t);
}
function font(size, weight = 600, fam = 'Inter Display', italic = false) {
  const vs = VARIANTES[fam];
  if (vs) {   // família do repositório: arquivo do peso mais próximo (itálico real quando existe; senão, inclinação sintética)
    let best = vs[0], bd = Infinity;
    for (const v of vs) { const dd = Math.abs(v.w - weight) + (v.it !== !!italic ? 1000 : 0); if (dd < bd) { bd = dd; best = v; } }
    return `${italic && !best.it ? 'italic ' : ''}${size}px "${best.alias}"`;
  }
  return `${italic ? 'italic ' : ''}${weight} ${size}px "${fam}"`;
}

// ── estilos de camada (aefx) ──────────────────────────────────────────────────────────────────────────────────────
// o.fx = 'nome' (preset de estilos.json) ou um objeto de parâmetros. Os presets guardam o tamanho de referência (ref):
// os comprimentos escalam por o.size / ref. o.cor = [r,g,b] recolore a face (mantém o degradê e escurece a extrusão).
let _FX = null, _EST = null;
function estilo(id) {
  if (!_EST) { const f = process.env.ESTILOS || path.join(__dirname, 'estilos.json'); _EST = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : {}; }
  return _EST[id] || null;
}
function escalarP(P, k) {
  if (!P || Math.abs(k - 1) < 1e-6) return P;
  const Q = JSON.parse(JSON.stringify(P));
  if (Q.bevel) { Q.bevel.size *= k; if (Q.bevel.soften) Q.bevel.soften *= k; }
  if (Q.ext) { Q.ext.dx *= k; Q.ext.dy *= k; }
  if (Q.shadows) for (const s of Q.shadows) { s.dx *= k; s.dy *= k; s.sigma *= k; }
  if (Q.glow) for (const g of Q.glow) g.sigma *= k;
  if (Q.blur) Q.blur *= k; if (Q.thick) Q.thick *= k;
  return Q;
}
function recolorir(P, cor, ext) {
  const Q = Object.assign({}, P), f = P.face || cor, f2 = P.face2 || f;
  Q.face = cor.slice(0, 3); Q.face2 = cor.map((v, i) => clamp(v + (f2[i] - f[i]), 0, 255));
  if (Q.ext) Q.ext = Object.assign({}, Q.ext, { col: ext || cor.map(v => v * 0.62) });
  return Q;
}
function resolverFx(o) {
  let P = typeof o.fx === 'string' ? estilo(o.fx) : o.fx;
  if (!P) return null;
  if (P.ref) P = escalarP(P, (o.size || 40) / P.ref);
  if (o.cor) P = recolorir(P, o.cor, o.corExt);
  if (o.fxMix !== undefined && o.fxDe) { const m = o.fxMix, mx = (a, b) => a.map((v, i) => v + (b[i] - v) * m); P = Object.assign({}, P, { face: mx(o.fxDe, P.face), face2: mx(o.fxDe, P.face2 || P.face) }); }
  return P;
}
function text(ctx, s, x, y, o = {}) {
  if (o.fx && !process.env.FXOFF) {
    const P = resolverFx(o);
    if (P) { if (!_FX) _FX = require('./aefx.js'); _FX.drawText(ctx, s, x, y, o, P, module.exports); return; }
  }
  ctx.save();
  ctx.font = font(o.size || 40, o.weight || 600, o.fam || 'Inter Display', o.italic);
  ctx.letterSpacing = ((o.ls ?? -0.03) * (o.size || 40)) + 'px';
  ctx.textAlign = o.align || 'left';
  ctx.textBaseline = o.base || 'alphabetic';
  ctx.globalAlpha *= (o.alpha ?? 1);
  if (o.shadow) { ctx.shadowColor = o.shadow[0]; ctx.shadowBlur = o.shadow[1]; ctx.shadowOffsetX = o.shadow[2] || 0; ctx.shadowOffsetY = o.shadow[3] || 0; }
  if (o.blur) ctx.filter = `blur(${o.blur}px)`;
  ctx.fillStyle = o.color || '#111';
  ctx.fillText(s, x, y);
  if (o.stroke) { ctx.lineWidth = o.stroke; ctx.lineJoin = 'round'; ctx.strokeStyle = o.color || '#111'; ctx.strokeText(s, x, y); }
  ctx.restore();
}
// forma com estilos de camada (bisel, extrusão, sombras): pathFn(ctx) traça o caminho no espaço local; caixa = [x0,y0,x1,y1]
function shape(ctx, chave, caixa, pathFn, P, o = {}) {
  if (typeof P === 'string') P = estilo(P);
  if (o.escala && P) P = escalarP(P, o.escala);
  if (o.cor && P) P = recolorir(P, o.cor, o.corExt);
  if (!_FX) _FX = require('./aefx.js');
  _FX.drawShape(ctx, chave, caixa, pathFn, P, o, module.exports);
}
// zoom rápido de câmera: estilos de camada reaproveitados entre escalas vizinhas (0 = exato; 0,03 = passos de 3 %)
function fxPasso(v) { if (!_FX) _FX = require('./aefx.js'); _FX.fxPasso(v); }
function measure(ctx, s, o = {}) {
  ctx.save(); ctx.font = font(o.size || 40, o.weight || 600, o.fam || 'Inter Display', o.italic);
  ctx.letterSpacing = ((o.ls ?? -0.03) * (o.size || 40)) + 'px';
  const m = ctx.measureText(s); ctx.restore(); return m;
}
const largura = (ctx, s, o) => measure(ctx, s, o).width;

// ── fundo claro com grade de pontos e vinheta de lente (medidos no V11 pelo kit, convertidos para 1080x1920) ────────
// vinheta: m = 1 - .0711 ny² - .004 nx² - .1144 nx² ny² - .0015 ny, nx = (x-540)/488, ny = (y-981)/960
let _vig = null;
function vignetteMap() {
  if (_vig) return _vig;
  const w = 216, h = 384, c = createCanvas(w, h), g = c.getContext('2d'), im = g.createImageData(w, h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const x = (i + 0.5) * W / w, y = (j + 0.5) * H / h, nx = (x - 540) / 488, ny = (y - 981) / 960;
    const m = 1 - 0.0711 * ny * ny - 0.004 * nx * nx - 0.1144 * nx * nx * ny * ny - 0.0015 * ny;
    const v = Math.round(255 * clamp(m)), o = (j * w + i) * 4;
    im.data[o] = im.data[o + 1] = im.data[o + 2] = v; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0); _vig = c; return c;
}
function vignette(ctx, k = 1) {
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha *= k;
  ctx.drawImage(vignetteMap(), -4, -4, W + 8, H + 8); ctx.restore();
}
// grade: P = período (px), (px,py) = posição de um ponto; cam = [s, cx, cy, tx, ty] move a grade junto com a câmera
function bgLight(ctx, o = {}) {
  const P = o.P ?? 89.7, px = o.px ?? 89.7, py = o.py ?? 10;
  ctx.save();
  const b = o.base || '#f4f4f5'; ctx.fillStyle = Array.isArray(b) ? `rgb(${b.map(Math.round).join(',')})` : b; ctx.fillRect(-8, -8, W + 16, H + 16);
  if (P > 6 && o.dot !== null) {
    ctx.fillStyle = o.dot || 'rgba(150,150,154,0.55)';
    const r = o.r ?? Math.max(1.1, 1.73 * Math.sqrt(P / 89.7));
    const x0 = px - Math.ceil((px + 8) / P) * P, y0 = py - Math.ceil((py + 8) / P) * P;
    for (let y = y0; y < H + P; y += P) for (let x = x0; x < W + P; x += P) { ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
  }
  if (o.vig !== 0) vignette(ctx, o.vig ?? 1);
  ctx.restore();
}
// só a grade de pontos, no espaço do MUNDO (chame dentro da câmera: a grade escala e desliza junto, dando profundidade)
function pontos(ctx, o = {}) {
  const P = o.P ?? 89.7, px = o.px ?? 44.85, py = o.py ?? 10, m = o.margem ?? 900;
  const r = o.r ?? Math.max(1.1, 1.73 * Math.sqrt(P / 89.7));
  ctx.save(); ctx.fillStyle = o.dot || 'rgba(150,150,154,0.55)';
  const x0 = px - Math.ceil((px + m) / P) * P, y0 = py - Math.ceil((py + m) / P) * P;
  for (let y = y0; y < H + m; y += P) for (let x = x0; x < W + m; x += P) { ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
  ctx.restore();
}
// fundo escuro tingido: base + luzes (gaussianas elípticas em 'lighter') + vinheta forte. Nunca preto absoluto.
function bgDark(ctx, o = {}) {
  ctx.save();
  const b = o.base || 'rgb(6,9,22)'; ctx.fillStyle = Array.isArray(b) ? `rgb(${b.map(Math.round).join(',')})` : b; ctx.fillRect(-8, -8, W + 16, H + 16);
  for (const l of (o.luzes || [])) halo(ctx, l.x, l.y, l.rx, l.ry ?? l.rx, l.cor, l.a ?? 1, 'lighter');
  if (o.vig !== 0) { vignette(ctx, 1); vignette(ctx, (o.vig ?? 1) * 0.8); }
  ctx.restore();
}
// halo: gradiente radial elíptico (luz, brilho, sombra de contato com op 'multiply' ou cor escura)
function rgb(c) {
  if (Array.isArray(c)) return c;
  const h = c.replace('#', ''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16));
}
function halo(ctx, x, y, rx, ry, cor, a = 1, op = 'source-over') {
  if (a <= 1e-3 || rx <= 0 || ry <= 0) return;
  const [r, g, b] = rgb(cor);
  ctx.save(); ctx.globalCompositeOperation = op; ctx.globalAlpha *= a;
  ctx.translate(x, y); ctx.scale(1, ry / rx);
  const G = ctx.createRadialGradient(0, 0, 0, 0, 0, rx);
  // perfil gaussiano aproximado (o AE usa gaussiana; degradê linear parece "spotlight barato")
  for (const [p, q] of [[0, 1], [0.18, 0.86], [0.36, 0.6], [0.54, 0.33], [0.72, 0.13], [0.86, 0.04], [1, 0]]) G.addColorStop(p, `rgba(${r},${g},${b},${q})`);
  ctx.fillStyle = G; ctx.beginPath(); ctx.arc(0, 0, rx, 0, 7); ctx.fill(); ctx.restore();
}
// sombra de contato sob um objeto (elipse borrada, multiply)
function contato(ctx, x, y, w, h, a = 0.35, cor = [20, 24, 40]) { halo(ctx, x, y, w / 2, h / 2, cor, a, 'multiply'); }
// grão de filme: tira a cara de render limpo de IA (o original tem textura de captura/compressão). semente por quadro.
let _grao = null;
function grain(ctx, n, amt = 0.035, s = 1) {
  if (!_grao) {
    const w = 512, c = createCanvas(w, w), g = c.getContext('2d'), im = g.createImageData(w, w); let seed = 1337;
    const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
    for (let i = 0; i < w * w; i++) { const v = 128 + (rnd() + rnd() + rnd() - 1.5) * 90; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
    g.putImageData(im, 0, 0); _grao = c;
  }
  const ox = -((Math.floor(n) * 197) % 512), oy = -((Math.floor(n) * 331) % 512);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = amt;
  const cw = ctx.canvas.width, ch = ctx.canvas.height, k = 512 * s;
  for (let y = oy * s; y < ch; y += k) for (let x = ox * s; x < cw; x += k) ctx.drawImage(_grao, x, y, k, k);
  ctx.restore();
}
function rrect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
// câmera 2D: escala s em torno de (cx,cy) e translação (tx,ty)
function camera(ctx, s = 1, cx = W / 2, cy = H / 2, tx = 0, ty = 0, rot = 0) {
  ctx.translate(cx + tx, cy + ty); if (rot) ctx.rotate(rot); ctx.scale(s, s); ctx.translate(-cx, -cy);
}
const imgCache = {};
async function img(arquivo) {
  if (!imgCache[arquivo]) {
    if (fs.existsSync(arquivo)) imgCache[arquivo] = await loadImage(arquivo);
    else { console.warn('[lib] imagem ausente, usando placeholder: ' + arquivo); const c = createCanvas(400, 400), x = c.getContext('2d'); x.fillStyle = '#9a9a9a'; x.fillRect(0, 0, 400, 400); imgCache[arquivo] = c; }
  }
  return imgCache[arquivo];
}
function I(arquivo) { return imgCache[arquivo]; }
function tabAt(T, f) {
  const ks = Object.keys(T).map(Number).sort((a, b) => a - b), w = v => Array.isArray(v) ? v : [v];
  if (f <= ks[0]) return w(T[ks[0]]); if (f >= ks[ks.length - 1]) return w(T[ks[ks.length - 1]]);
  let i = 0; while (ks[i + 1] < f) i++;
  const A = T[ks[i]], B = T[ks[i + 1]], t = (f - ks[i]) / (ks[i + 1] - ks[i]);
  if (!Array.isArray(A)) return [A + (B - A) * t];
  return A.map((v, j) => v + (B[j] - v) * t);
}
// ── camadas fora da tela: blur gaussiano, opacidade, modo de mistura e sombras projetadas do alfa (como no AE) ──────
const _pool = []; let _depth = 0, _base = 1, _raw = false, _sh = null;
function setBase(b) {
  if (_base !== 1 || b === 1) { _base = b; return; }
  _base = b;
  const P = Object.getPrototypeOf(createCanvas(2, 2).getContext('2d'));
  for (const k of ['shadowBlur', 'shadowOffsetX', 'shadowOffsetY']) {
    const d = Object.getOwnPropertyDescriptor(P, k);
    Object.defineProperty(P, k, { get: d.get, set(v) { d.set.call(this, v * _base); }, configurable: true });
  }
  const f = Object.getOwnPropertyDescriptor(P, 'filter');
  Object.defineProperty(P, 'filter', { get: f.get, set(v) { f.set.call(this, (_raw || typeof v !== 'string') ? v : v.replace(/blur\(([\d.]+)px\)/g, (m, x) => `blur(${(parseFloat(x) * _base).toFixed(2)}px)`)); }, configurable: true });
}
function rawFilter(ctx, v) { _raw = true; ctx.filter = v; _raw = false; }
function layer(ctx, opt, fn) {
  const blur = opt.blur || 0, alpha = opt.alpha ?? 1;
  if (alpha <= 1e-3) return;
  if (blur < 0.15 && alpha >= 0.999 && !opt.force && !opt.op && !opt.shadows) { ctx.save(); fn(ctx); ctx.restore(); return; }
  const cw = ctx.canvas.width, ch = ctx.canvas.height;
  let c = _pool[_depth]; if (!c || c.width !== cw || c.height !== ch) { c = _pool[_depth] = createCanvas(cw, ch); }
  _depth++;
  const o = c.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.filter = 'none'; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, cw, ch);
  const m = ctx.getTransform(); o.setTransform(m.a, m.b, m.c, m.d, m.e, m.f);
  o.save(); fn(o); o.restore();
  _depth--;
  const dev = Math.hypot(m.a, m.b);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= alpha;
  if (blur >= 0.15) rawFilter(ctx, `blur(${(blur * dev).toFixed(2)}px)`);
  if (opt.op) ctx.globalCompositeOperation = opt.op;
  if (opt.shadows) {
    if (!_sh || _sh.width !== cw || _sh.height !== ch) _sh = createCanvas(cw, ch);
    const so = _sh.getContext('2d');
    for (const [col, sb, dx, dy] of opt.shadows) {
      so.setTransform(1, 0, 0, 1, 0, 0); so.globalCompositeOperation = 'source-over'; so.filter = 'none'; so.globalAlpha = 1;
      so.clearRect(0, 0, cw, ch); so.drawImage(c, 0, 0); so.globalCompositeOperation = 'source-in'; so.fillStyle = col; so.fillRect(0, 0, cw, ch);
      ctx.save(); rawFilter(ctx, `blur(${((sb + blur) * dev).toFixed(2)}px)`); ctx.drawImage(_sh, dx * dev, dy * dev); ctx.restore();
    }
  }
  if (!opt.shadowsOnly) ctx.drawImage(c, 0, 0);
  ctx.restore();
}
module.exports = {
  createCanvas, GlobalFonts, loadImage, Path2D, W, H, clamp, lerp, E, kf, mola, font, text, shape, measure, largura,
  estilo, escalarP, recolorir, rgb, bgLight, pontos, fxPasso, bgDark, vignette, halo, contato, grain, rrect, camera, img, I, tabAt, layer,
  setBase, rawFilter, get base() { return _base; },
};
