// Motor ÓRBITA · aefx.js: estilos de camada do After Effects reimplementados (Drop Shadow, extrusão, face em degradê,
// Bevel & Emboss "smooth" interno). Porta do aefx/fx.js do kit de engenharia reversa do dono (FONTE-008), onde os
// parâmetros foram AJUSTADOS por mínimos quadrados contra o V11. Aqui o mesmo modelo vale para TEXTO e para FORMAS
// (pílulas, botões, balões, ícones), porque o modelo só precisa de uma máscara alfa.
// Ordem de composição (igual ao AE): sombras → extrusão (silhueta varrida em ex,ey, cor sólida) → face (degradê vertical
// face→face2) com bisel interno (altura = gauss(alfa, size/2); normal pela inclinação × depth; luz em angle/alt;
// realce em screen, sombra em multiply, ambos suavizados por soften).
// Comprimentos em px do espaço LOCAL (escalam e giram com a camada, como no AE).
const { createCanvas } = require('@napi-rs/canvas');

function boxes(sigma) {
  const n = 3, wI = Math.sqrt(12 * sigma * sigma / n + 1);
  let wl = Math.floor(wI); if (wl % 2 === 0) wl--;
  const wu = wl + 2, m = Math.round((12 * sigma * sigma - n * wl * wl - 4 * n * wl - 3 * n) / (-4 * wl - 4));
  return [0, 1, 2].map(i => (i < m ? wl : wu));
}
function boxH(src, dst, w, h, r) {
  const k = 1 / (2 * r + 1);
  for (let y = 0; y < h; y++) {
    const o = y * w; let acc = 0;
    for (let x = -r; x <= r; x++) if (x >= 0 && x < w) acc += src[o + x];
    for (let x = 0; x < w; x++) {
      dst[o + x] = acc * k;
      const xa = x + r + 1, xr = x - r; if (xa < w) acc += src[o + xa]; if (xr >= 0) acc -= src[o + xr];
    }
  }
}
function boxV(src, dst, w, h, r) {
  const k = 1 / (2 * r + 1);
  for (let x = 0; x < w; x++) {
    let acc = 0;
    for (let y = -r; y <= r; y++) if (y >= 0 && y < h) acc += src[y * w + x];
    for (let y = 0; y < h; y++) {
      dst[y * w + x] = acc * k;
      const ya = y + r + 1, yr = y - r; if (ya < h) acc += src[ya * w + x]; if (yr >= 0) acc -= src[yr * w + x];
    }
  }
}
function gauss(a, w, h, sigma) {
  if (!(sigma > 0.35)) return Float32Array.from(a);
  const t = new Float32Array(a.length), b = Float32Array.from(a);
  for (const bw of boxes(sigma)) { const r = (bw - 1) >> 1; boxH(b, t, w, h, r); boxV(t, b, w, h, r); }
  return b;
}
function shift(a, w, h, dx, dy) {
  const o = new Float32Array(a.length); dx = Math.round(dx); dy = Math.round(dy);
  for (let y = 0; y < h; y++) { const sy = y - dy; if (sy < 0 || sy >= h) continue;
    for (let x = 0; x < w; x++) { const sx = x - dx; if (sx >= 0 && sx < w) o[y * w + x] = a[sy * w + sx]; } }
  return o;
}
const c255 = v => Math.max(0, Math.min(255, v));
function erf(x) { const t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y; }
const lin = (m, x, y) => [m.a * x + m.c * y, m.b * x + m.d * y];

function setFont(g, o, F) { g.font = F.font(o.size || 40, o.weight || 600, o.fam || 'Inter Display', o.italic); g.letterSpacing = ((o.ls ?? -0.03) * (o.size || 40)) + 'px'; g.textAlign = o.align || 'left'; g.textBaseline = o.base || 'alphabetic'; }

// núcleo: caixa local [l,t,r,b], pinta(g) desenha a silhueta em branco no espaço local (transform já aplicado)
function build(caixa, pinta, P, m, extraPad = 0) {
  const [l, t, r, b] = caixa;
  const scl = Math.hypot(m.a, m.b);
  const ss = Math.max(1, Math.ceil(3 / scl));
  const R = scl * ss;
  const sh = P.shadows || [], ex = P.ext ? P.ext.dx : 0, ey = P.ext ? P.ext.dy : 0;
  let pad = 2 + extraPad + Math.hypot(ex, ey) + (P.bevel ? P.bevel.size : 0);
  for (const q of sh) pad = Math.max(pad, Math.hypot(q.dx, q.dy) + 3.2 * q.sigma + Math.hypot(ex, ey) + 2);
  const pts = [[l - pad, t - pad], [r + pad, t - pad], [l - pad, b + pad], [r + pad, b + pad]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
  let X0 = Math.floor(Math.min(...pts.map(p => p[0]))), Y0 = Math.floor(Math.min(...pts.map(p => p[1])));
  let X1 = Math.ceil(Math.max(...pts.map(p => p[0]))), Y1 = Math.ceil(Math.max(...pts.map(p => p[1])));
  // camada gigante (mergulho de câmera, zoom de 10×): constrói só a parte que pode aparecer na tela, com margem para
  // sombra, extrusão, bisel e desfoque. Como o AE, que só calcula a região visível da composição. Sem isto, um único
  // quadro do mergulho guardava ~4 GB de bitmaps no cache e o sistema matava o processo (OOM real na OM-R000).
  const cheia = [X0, Y0, X1, Y1];
  let recorte = false, M = 0;
  if (m.clip) {
    const vw = m.clip[2] - m.clip[0], vh = m.clip[3] - m.clip[1];
    if ((X1 - X0) * (Y1 - Y0) > 2.5 * vw * vh) {
      M = Math.ceil(pad * scl + scl * (2 * (P.bevel ? P.bevel.size : 0) + 3 + 3.2 * (P.blur || 0)) + 8);
      const nx0 = Math.max(X0, Math.floor(m.clip[0] - M)), ny0 = Math.max(Y0, Math.floor(m.clip[1] - M));
      const nx1 = Math.min(X1, Math.ceil(m.clip[2] + M)), ny1 = Math.min(Y1, Math.ceil(m.clip[3] + M));
      recorte = true;
      if (nx1 <= nx0 || ny1 <= ny0) return { x0: 0, y0: 0, w: 1, h: 1, shadow: null, face: null, cheia, got: [0, 0, 0, 0], M, recorte };
      X0 = nx0; Y0 = ny0; X1 = nx1; Y1 = ny1;
    }
  }
  const DW = Math.max(1, X1 - X0), DH = Math.max(1, Y1 - Y0), Wd = DW * ss, Hd = DH * ss, N = Wd * Hd;
  if (N > 40e6) throw new Error('aefx: camada grande demais (escala/opacidade ~0 vindas de back/elastic? use limiar > 1e-3)');
  const mc = createCanvas(Wd, Hd), g = mc.getContext('2d');
  g.setTransform(ss * m.a, ss * m.b, ss * m.c, ss * m.d, ss * (m.e - X0), ss * (m.f - Y0));
  g.fillStyle = '#fff'; g.strokeStyle = '#fff';
  pinta(g);
  const md = g.getImageData(0, 0, Wd, Hd).data, A = new Float32Array(N);
  for (let i = 0; i < N; i++) A[i] = md[i * 4 + 3] / 255;
  if (P.thick && Math.abs(P.thick) > 0.01) {
    const sg = 0.8 * R, Ab = gauss(A, Wd, Hd, sg), z = -P.thick / 0.8, thr = 0.5 * (1 + erf(z / Math.SQRT2)), gain = Math.max(sg / 0.4, 0.55 / Math.max(thr, 1e-3), 0.55 / Math.max(1 - thr, 1e-3));
    for (let i = 0; i < N; i++) A[i] = Math.max(0, Math.min(1, 0.5 + (Ab[i] - thr) * gain));
  }
  if (P.blur > 0.02) { const Ab = gauss(A, Wd, Hd, P.blur * R); A.set(Ab); }
  let Ex = null;
  if (P.ext && (Math.abs(ex) + Math.abs(ey)) > 0.01) {
    const [vx, vy] = lin(m, ex, ey).map(v => v * ss); const K = Math.max(1, Math.ceil(Math.hypot(vx, vy)));
    Ex = new Float32Array(N);
    for (let k = 1; k <= K; k++) { const S = shift(A, Wd, Hd, vx * k / K, vy * k / K); for (let i = 0; i < N; i++) if (S[i] > Ex[i]) Ex[i] = S[i]; }
  }
  const fc = P.face || [0, 0, 0], fb = P.face2 || fc;
  const tY = (m.b * l + m.d * t + m.f - Y0) * ss, bY = (m.b * l + m.d * b + m.f - Y0) * ss;
  let hi = null, lo = null;
  if (P.bevel && P.bevel.size > 0.05) {
    const B = P.bevel, hgt = gauss(A, Wd, Hd, B.size * R / 2), k = B.depth * B.size * R;
    const an = B.angle * Math.PI / 180, al = B.alt * Math.PI / 180;
    const Lx = Math.cos(al) * Math.cos(an), Ly = -Math.cos(al) * Math.sin(an), Lz = Math.sin(al), flat = Lz;
    hi = new Float32Array(N); lo = new Float32Array(N);
    for (let yy = 1; yy < Hd - 1; yy++) for (let xx = 1; xx < Wd - 1; xx++) {
      const i = yy * Wd + xx; if (A[i] <= 0) continue;
      const gx = (hgt[i + 1] - hgt[i - 1]) * 0.5 * k, gy = (hgt[i + Wd] - hgt[i - Wd]) * 0.5 * k;
      const sd = (-gx * Lx - gy * Ly + Lz) / Math.sqrt(gx * gx + gy * gy + 1);
      if (sd > flat) hi[i] = Math.min(1, (sd - flat) / (1 - flat + 1e-6)); else lo[i] = Math.min(1, (flat - sd) / (flat + 1e-6));
    }
    if (B.soften > 0.05) { hi = gauss(hi, Wd, Hd, B.soften * R); lo = gauss(lo, Wd, Hd, B.soften * R); }
  }
  // a face vai direto para ImageData (sem canvas intermediário): na @napi-rs/canvas um canvas que recebeu drawImage de
  // outro canvas SEGURA o bitmap de origem; a face supersamplada (3×3 = 9× maior) ficava presa em cada camada do cache
  // (medido: 40 faces de 600×300 seguravam 260 MB em vez de 29 MB). Com putImageData não há referência presa.
  const face = createCanvas(DW, DH), qf = face.getContext('2d');
  const fimF = qf.createImageData(DW, DH), fd = ss === 1 ? fimF.data : new Uint8ClampedArray(N * 4);
  const Hc = P.bevel ? P.bevel.hi : null, Sc = P.bevel ? P.bevel.sh : null, Ce = P.ext ? P.ext.col : [0, 0, 0];
  for (let yy = 0; yy < Hd; yy++) {
    const tt = Math.max(0, Math.min(1, (yy - tY) / Math.max(1, bY - tY)));
    const f0 = fc[0] + (fb[0] - fc[0]) * tt, f1 = fc[1] + (fb[1] - fc[1]) * tt, f2 = fc[2] + (fb[2] - fc[2]) * tt;
    for (let xx = 0; xx < Wd; xx++) {
      const i = yy * Wd + xx, a = A[i], e = Ex ? Ex[i] * (1 - a) : 0, al = a + e;
      if (al <= 0) continue;
      let r0 = f0 / 255, r1 = f1 / 255, r2 = f2 / 255;
      if (hi) {
        const wh = hi[i] * Hc[3], ws = lo[i] * Sc[3];
        r0 = r0 * (1 - wh) + (1 - (1 - r0) * (1 - Hc[0] / 255)) * wh; r1 = r1 * (1 - wh) + (1 - (1 - r1) * (1 - Hc[1] / 255)) * wh; r2 = r2 * (1 - wh) + (1 - (1 - r2) * (1 - Hc[2] / 255)) * wh;
        r0 = r0 * (1 - ws) + r0 * (Sc[0] / 255) * ws; r1 = r1 * (1 - ws) + r1 * (Sc[1] / 255) * ws; r2 = r2 * (1 - ws) + r2 * (Sc[2] / 255) * ws;
      }
      const o4 = i * 4;
      fd[o4] = c255((r0 * 255 * a + Ce[0] * e) / al); fd[o4 + 1] = c255((r1 * 255 * a + Ce[1] * e) / al); fd[o4 + 2] = c255((r2 * 255 * a + Ce[2] * e) / al);
      fd[o4 + 3] = c255(al * 255);
    }
  }
  if (ss > 1) {   // resolve do supersampling: média ss×ss com alfa pré-multiplicado (caixa exata, sem viés de cor na borda)
    const od = fimF.data, s2 = ss * ss;
    for (let y = 0; y < DH; y++) for (let x = 0; x < DW; x++) {
      let A = 0, R = 0, G = 0, B = 0;
      for (let v = 0; v < ss; v++) {
        let i = ((y * ss + v) * Wd + x * ss) * 4;
        for (let u = 0; u < ss; u++, i += 4) { const al = fd[i + 3]; if (al) { A += al; R += fd[i] * al; G += fd[i + 1] * al; B += fd[i + 2] * al; } }
      }
      if (A > 0) { const o = (y * DW + x) * 4; od[o] = R / A; od[o + 1] = G / A; od[o + 2] = B / A; od[o + 3] = A / s2; }
    }
  }
  qf.putImageData(fimF, 0, 0);
  let shadow = null;
  if (sh.length) {
    const SIL = new Float32Array(N); for (let i = 0; i < N; i++) SIL[i] = Math.max(A[i], Ex ? Ex[i] : 0);
    const S1 = new Float32Array(DW * DH);
    for (let yy = 0; yy < Hd; yy++) for (let xx = 0; xx < Wd; xx++) S1[((yy / ss) | 0) * DW + ((xx / ss) | 0)] += SIL[yy * Wd + xx] / (ss * ss);
    shadow = sh.filter(q => q.op > 0.005).map(q => {
      const [vx, vy] = lin(m, q.dx, q.dy);
      const G = gauss(shift(S1, DW, DH, vx, vy), DW, DH, q.sigma * scl);
      const c = createCanvas(DW, DH), cg = c.getContext('2d'), im = cg.createImageData(DW, DH), d = im.data, col = q.col || [0, 0, 0];
      for (let i = 0; i < DW * DH; i++) { d[i * 4] = col[0]; d[i * 4 + 1] = col[1]; d[i * 4 + 2] = col[2]; d[i * 4 + 3] = c255(G[i] * q.op * 255); }
      cg.putImageData(im, 0, 0);
      return [c, q.mode || 'source-over'];
    });
  }
  return { x0: X0, y0: Y0, w: DW, h: DH, shadow, face, cheia, got: [X0, Y0, X1, Y1], M, recorte };
}
// cache LRU com orçamento em BYTES (não em número de camadas): uma camada do mergulho pesa 100× uma legenda
const CACHE = new Map();
let BYTES = 0;
const ORCAMENTO = 600e6;   // por processo; com 4 workers ≈ 2,4 GB de cache no total
function guardar(key, L) {
  const p = L.face ? L.w * L.h * 4 * (1 + (L.shadow ? L.shadow.length : 0)) : 64;
  L._p = p;
  if (p > ORCAMENTO * 0.3) return;   // grande demais para guardar: usa neste quadro e descarta
  const v = CACHE.get(key); if (v) { BYTES -= v._p; CACHE.delete(key); }
  CACHE.set(key, L); BYTES += p;
  while ((BYTES > ORCAMENTO || CACHE.size > 400) && CACHE.size > 1) {
    const [k0, L0] = CACHE.entries().next().value; CACHE.delete(k0); BYTES -= L0._p;
  }
}
// a camada guardada serve para esta vista? (camada inteira: sempre; recortada: só se cobre a parte visível + margem)
function serve(L, vis) {
  if (!L.recorte) return true;
  const [X0, Y0, X1, Y1] = L.cheia, M = L.M;
  const nx0 = Math.max(X0, vis[0] - M), ny0 = Math.max(Y0, vis[1] - M), nx1 = Math.min(X1, vis[2] + M), ny1 = Math.min(Y1, vis[3] + M);
  if (nx1 <= nx0 || ny1 <= ny0) return true;   // nada da camada aparece
  const g = L.got;
  return nx0 >= g[0] && ny0 >= g[1] && nx1 <= g[2] && ny1 <= g[3];
}
function compor(ctx, L, o, F) {
  if (!L.face) return;   // camada recortada fora da tela
  const m = ctx.getTransform();
  ctx.save();
  if (L.k && Math.abs(L.k - 1) > 1e-6) {
    // camada feita numa escala vizinha (zoom rápido): reaproveita o bitmap do estilo com escala k (como o AE faz com
    // estilos de camada: calculados na resolução da camada e depois transformados)
    ctx.setTransform(L.k, 0, 0, L.k, m.e - L.k * L.eb, m.f - L.k * L.fb);
  } else {
    ctx.setTransform(1, 0, 0, 1, Math.floor(m.e), Math.floor(m.f));
  }
  ctx.globalAlpha *= (o.alpha ?? 1);
  const bl = o.blur || 0;
  if (bl > 0.02) F.rawFilter(ctx, `blur(${(bl * Math.hypot(m.a, m.b) / (L.k || 1)).toFixed(3)}px)`);
  if (L.shadow && !o.noShadow) for (const [c, mode] of L.shadow) { ctx.globalCompositeOperation = mode; ctx.drawImage(c, L.x0, L.y0); }
  ctx.globalCompositeOperation = 'source-over';
  if (!o.shadowOnly) ctx.drawImage(L.face, L.x0, L.y0);
  ctx.restore();
}
let PASSO = 0;   // 0 = exato (padrão). > 0 = zoom rápido: escala quantizada em passos log de (1 + PASSO) e bitmap reescalado
function fxPasso(v) { PASSO = v || 0; }
function obter(chave, ctx, fazer) {
  const m = ctx.getTransform();
  const fx = m.e - Math.floor(m.e), fy = m.f - Math.floor(m.f), q = v => Math.round(v * 4) / 4;
  let a = m.a, b = m.b, c = m.c, d = m.d, k = 1;
  if (PASSO > 0) {
    const s = Math.hypot(m.a, m.b), lp = Math.log(1 + PASSO), sq = Math.exp(Math.round(Math.log(s) / lp) * lp);
    k = s / sq; a /= k; b /= k; c /= k; d /= k;
  }
  const qs = v => Math.round(v * 500) / 500;   // escala/rotação em passos de 0,002: zoom lento de câmera não reconstrói o estilo a cada amostra
  const key = JSON.stringify([chave, qs(a), qs(b), qs(c), qs(d), PASSO > 0 ? 0 : q(fx), PASSO > 0 ? 0 : q(fy)]);
  // janela visível no espaço em que a camada é construída (o compor desenha em floor(e,f), ou com escala k no modo passo)
  const W = ctx.canvas ? ctx.canvas.width : 1080, H = ctx.canvas ? ctx.canvas.height : 1920;
  const ox = PASSO > 0 ? m.e : Math.floor(m.e), oy = PASSO > 0 ? m.f : Math.floor(m.f), kk = PASSO > 0 ? k : 1;
  const vis = [-ox / kk, -oy / kk, (W - ox) / kk, (H - oy) / kk];
  let L = CACHE.get(key);
  if (L && !serve(L, vis)) L = null;
  if (L) { CACHE.delete(key); CACHE.set(key, L); }   // LRU: usada agora vai para o fim da fila
  else {
    const eb = PASSO > 0 ? 0 : q(fx), fb = PASSO > 0 ? 0 : q(fy), folga = 160 / kk;
    L = fazer({ a, b, c, d, e: eb, f: fb, clip: [vis[0] - folga, vis[1] - folga, vis[2] + folga, vis[3] + folga] });
    L.eb = eb; L.fb = fb;
    guardar(key, L);
  }
  return Object.assign({}, L, { k });
}
function drawText(ctx, s, x, y, o, P, F) {
  const L = obter(['t', s, x, y, o.size, o.weight, o.fam, o.ls, o.italic, o.stroke, o.align, o.base, P], ctx, m => {
    const g0 = createCanvas(4, 4).getContext('2d'); setFont(g0, o, F);
    const mt = g0.measureText(s);
    const caixa = [x - mt.actualBoundingBoxLeft, y - mt.actualBoundingBoxAscent, x + mt.actualBoundingBoxRight, y + mt.actualBoundingBoxDescent];
    return build(caixa, g => { setFont(g, o, F); if (o.stroke) { g.lineWidth = o.stroke; g.lineJoin = 'round'; g.strokeText(s, x, y); } g.fillText(s, x, y); }, P, m, o.stroke || 0);
  });
  compor(ctx, L, o, F);
}
function drawShape(ctx, chave, caixa, pathFn, P, o, F) {
  const L = obter(['s', chave, caixa, P], ctx, m => build(caixa, g => { g.beginPath(); pathFn(g); g.fill(o.regra || 'nonzero'); }, P, m));
  compor(ctx, L, o, F);
}
function estado() { return { camadas: CACHE.size, mb: Math.round(BYTES / 1e6) }; }
function limparCache() { CACHE.clear(); BYTES = 0; }
module.exports = { drawText, drawShape, build, gauss, fxPasso, estado, limparCache };
