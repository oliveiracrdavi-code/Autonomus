// OM-R000 · comum.js: utilidades da peça (câmera, mundos, sprites 3D, texto letra a letra, teclas, pílula, socos de câmera).
// Fica fora de cenas/ porque o render.js carrega como cena todo .js daquela pasta.
const path = require('path');
const MOTION = path.resolve(__dirname, '../../..');
const ARQ = {
  teclaC: path.join(MOTION, 'assets/3d/teclas/tecla_C_branca.png'),
  teclaV: path.join(MOTION, 'assets/3d/teclas/tecla_V_branca.png'),
  ctrl: path.join(MOTION, 'assets/3d/teclas/tecla_Ctrl_azul.png'),
  chuva: [0, 1, 2, 3, 4, 5].map(i => path.join(MOTION, `assets/3d/teclas/chuva_${i}.png`)),
  orbe: path.join(MOTION, 'assets/marca/logos/orbe-simbolo.png'),
  logoH: path.join(MOTION, 'assets/marca/logos/logo-horizontal.png'),
};
// geometria medida dos PNGs oficiais (recortar_logo.py): disco da esfera e estrela, em px do PNG
const ORBE = { w: 1278, h: 900, cx: 655.4, cy: 443.2, r: 399.2, estrela: [639.7, 495.2] };
const LOGOH = { w: 1600, h: 405, cx: 250.7, cy: 212.1, r: 163.1 };
const COR = { navy: [10, 26, 51], royal: [17, 75, 194], blue: [49, 120, 230], glow: [79, 147, 245], ice: [164, 206, 252], white: [244, 248, 255] };

let _img = null;
async function carregar(L) {
  if (_img) return _img;
  _img = {};
  for (const [k, v] of Object.entries(ARQ)) _img[k] = Array.isArray(v) ? await Promise.all(v.map(f => L.img(f))) : await L.img(v);
  return _img;
}
const img = () => _img;

// pseudoaleatório com semente (a chuva tem que ser idêntica em todo worker e em toda amostra de motion blur)
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// câmera { s, cx, cy, x, y, rot }: escala em torno de (cx,cy) + translação
function cam(ctx, L, c) { L.camera(ctx, c.s ?? 1, c.cx ?? 540, c.cy ?? 960, c.x ?? 0, c.y ?? 0, c.rot ?? 0); }
// soco de câmera numa batida: sobe em 2 quadros e decai (o "hit" do AE com easy ease de saída)
function soco(t) { if (t < 0) return 0; if (t < 2) return t / 2; return Math.exp(-(t - 2) / 4.5); }

// mundo claro do V11: cinza muito claro, ponto de luz central, grade de pontos que anda com a câmera, vinheta de lente
function mundoClaro(ctx, L, c, o = {}) {
  ctx.save(); ctx.fillStyle = o.base || '#eeeef1'; ctx.fillRect(-20, -20, L.W + 40, L.H + 40); ctx.restore();
  L.halo(ctx, o.lx ?? 540, o.ly ?? 900, 1050, 1300, [255, 255, 255], 0.95);
  ctx.save(); cam(ctx, L, c); L.pontos(ctx, { margem: 2200, dot: o.dot || 'rgba(146,146,152,0.5)' }); ctx.restore();
  L.vignette(ctx, o.vig ?? 1);
}
// mundo escuro tingido (nunca preto absoluto): base + luzes gaussianas + vinheta dupla
function mundoEscuro(ctx, L, base, luzes) { L.bgDark(ctx, { base, luzes }); }

// estilo de texto a partir do preset, sem as sombras "de borda de ajuste" (|desloc| ≥ 50 ou σ ≥ 39 com opacidade baixa)
const _est = {};
function est(L, id, mods = {}) {
  const key = id + JSON.stringify(mods);
  if (!_est[key]) {
    const P = JSON.parse(JSON.stringify(L.estilo(id)));
    P.shadows = (P.shadows || []).filter(s => !(Math.abs(s.dx) >= 50 || Math.abs(s.dy) >= 50 || s.sigma >= 39));
    _est[key] = Object.assign(P, mods);
  }
  return _est[key];
}
function texto(ctx, L, s, x, y, o) { L.text(ctx, s, x, y, o); }
function larg(ctx, L, s, o) { return L.largura(ctx, s, o); }
// letra a letra (V11: ~2 letras/quadro, cada letra entra em 3 quadros com blur e subida curta)
function letras(ctx, L, s, x, y, o, n, t0, op = {}) {
  const vel = op.vel ?? 2, dur = op.dur ?? 3, dy = op.dy ?? 22, bl = op.blur ?? 7;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i]; if (ch === ' ') continue;
    const p = L.clamp((n - (t0 + i / vel)) / dur); if (p <= 0.002) continue;
    const e = L.E.out(p), xi = x + L.largura(ctx, s.slice(0, i), o);
    ctx.save(); ctx.translate(0, (1 - e) * dy);
    L.text(ctx, ch, xi, y, Object.assign({}, o, { alpha: (o.alpha ?? 1) * e, blur: (1 - e) * bl }));
    ctx.restore();
  }
}

// sprite (render 3D com alfa) centrado em (cx,cy) com largura w; sombras = [[cor, blur, dx, dy], ...] (drop shadow do AE)
// o.filtro = filtro CSS do objeto (ex.: 'brightness(0.55) saturate(0.8)'): perspectiva atmosférica = o que está longe
// some na cor do mundo (no escuro, escurece e perde saturação; no claro, clareia). É o "Levels/Hue-Sat" por camada do AE.
function sprite(ctx, L, im, cx, cy, w, o = {}) {
  const h = im.height * w / im.width;
  const pinta = g => { g.translate(cx, cy); if (o.rot) g.rotate(o.rot); if (o.sx !== undefined || o.sy !== undefined) g.scale(o.sx ?? 1, o.sy ?? 1); if (o.filtro) L.rawFilter(g, o.filtro); g.drawImage(im, -w / 2, -h / 2, w, h); };
  if (o.sombras || (o.blur || 0) >= 0.15 || (o.alpha ?? 1) < 0.999 || o.op) L.layer(ctx, { blur: o.blur, alpha: o.alpha ?? 1, op: o.op, shadows: o.sombras }, pinta);
  else { ctx.save(); pinta(ctx); ctx.restore(); }
}
// "Levels: preto de saída" do AE: nenhum pixel abaixo do piso tingido (regra G2: mundo escuro nunca chega a preto puro).
// 'lighten' fica com o maior valor por canal: só levanta o que está abaixo do piso; o resto não muda.
function piso(ctx, cor = [11, 4, 6]) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'lighten'; ctx.globalAlpha = 1;
  ctx.fillStyle = `rgb(${cor.join(',')})`; ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore();
}
// tecla 3D: press 0..1 afunda a tecla e aperta a sombra (contato fica mais escuro e curto)
function tecla(ctx, L, im, cx, cy, w, press = 0, o = {}) {
  const p = L.clamp(press), k = w / 600;
  const sombras = [[`rgba(14,18,40,${(0.30 + 0.12 * p).toFixed(3)})`, (7 - 3 * p) * k, 3 * k, (12 - 6 * p) * k],
                   [`rgba(14,18,40,${(0.15 - 0.04 * p).toFixed(3)})`, (40 - 12 * p) * k, 26 * k, (58 - 22 * p) * k]];
  sprite(ctx, L, im, cx, cy + p * 0.03 * w, w, Object.assign({ sombras }, o));
}
// curva de pressionar: desce em 2 quadros, segura h, sobe em 3
function aperto(t, h = 3) { if (t < 0) return 0; if (t < 2) return L_E_out(t / 2); if (t < 2 + h) return 1; return Math.max(0, 1 - (t - 2 - h) / 3); }
function L_E_out(x) { return 1 - Math.pow(1 - x, 3); }

// pílula azul com bisel (barra de busca / botão), estilo de camada ajustado para ler como a pílula do V11
const PILULA = {
  face: [58, 128, 240], face2: [20, 78, 205],
  bevel: { size: 10, depth: 0.85, soften: 1.8, angle: 112, alt: 42, hi: [255, 255, 255, 0.6], sh: [6, 16, 64, 0.5] },
  ext: { dx: 0, dy: 8, col: [13, 44, 136] },
  shadows: [{ dx: 1, dy: 7, sigma: 7, op: 0.30, col: [10, 20, 60] }, { dx: 18, dy: 38, sigma: 32, op: 0.22, col: [10, 20, 60] }],
};
function pilula(ctx, L, chave, x, y, w, h, o = {}) {
  L.shape(ctx, chave, [x, y, x + w, y + h], g => g.roundRect(x, y, w, h, h / 2), o.P || PILULA, o);
}
// lupa branca (ícone da busca) desenhada com traço grosso e sombra curta
function lupa(ctx, x, y, r, cor = '#ffffff') {
  ctx.save(); ctx.strokeStyle = cor; ctx.lineCap = 'round'; ctx.lineWidth = r * 0.36;
  ctx.shadowColor = 'rgba(8,20,70,0.35)'; ctx.shadowBlur = r * 0.3; ctx.shadowOffsetY = r * 0.12;
  ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x + r * 0.72, y + r * 0.72); ctx.lineTo(x + r * 1.55, y + r * 1.55); ctx.stroke();
  ctx.restore();
}
// brilho de estrela de 4 pontas (flare da ✦ da marca): duas faixas gaussianas cruzadas + núcleo, em 'lighter'
function flare(ctx, L, x, y, tam, a, cor = [180, 215, 255]) {
  if (a <= 0.002) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  L.halo(ctx, x, y, tam * 0.55, tam * 0.55, cor, 0.55 * a, 'lighter');
  L.halo(ctx, x, y, tam * 1.6, tam * 0.06, [255, 255, 255], 0.85 * a, 'lighter');
  L.halo(ctx, x, y, tam * 0.06, tam * 1.3, [255, 255, 255], 0.85 * a, 'lighter');
  L.halo(ctx, x, y, tam * 0.16, tam * 0.16, [255, 255, 255], 1.0 * a, 'lighter');
  ctx.restore();
}
module.exports = { MOTION, ARQ, ORBE, LOGOH, COR, carregar, img, rnd, cam, soco, mundoClaro, mundoEscuro, est, texto, larg, letras, sprite, piso, tecla, aperto, pilula, PILULA, lupa, flare };
