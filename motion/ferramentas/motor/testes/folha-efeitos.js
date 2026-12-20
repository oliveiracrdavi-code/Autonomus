// Teste visual do efeitos.js: cada efeito do AE em 4 momentos (p = 0,25 · 0,5 · 0,75 · 1). Gera 2 folhas JPG.
// uso: node motion/ferramentas/motor/testes/folha-efeitos.js PASTA_SAIDA
const path = require('path'), fs = require('fs');
const L = require('../lib'), F = require('../efeitos');
const { createCanvas } = L;
const OUT = path.resolve(process.argv[2] || '.');
const P = 480, CEL = 240, ROT = 230, PS = [0.25, 0.5, 0.75, 1];
const CLARO = [238, 238, 241], ESCURO = [12, 14, 24];
const AZUL = [49, 120, 230], NAVY = [10, 26, 51];

function fundo(g, cor) { g.fillStyle = `rgb(${cor.join(',')})`; g.fillRect(0, 0, P, P); if (cor === CLARO) L.halo(g, P / 2, P / 2, P * 0.8, P * 0.8, [255, 255, 255], 0.9); }
function palavra(g, s, x, y, size, cor, peso = 800) { g.save(); g.font = L.font(size, peso, 'Inter Display'); g.letterSpacing = (-0.04 * size) + 'px'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = `rgb(${cor.join(',')})`; g.fillText(s, x, y); g.restore(); }
const ZIG = Array.from({ length: 7 }, (_, i) => [40 + i * 67, i % 2 ? 190 : 290]);

const EFEITOS = [
  ['Trim Paths + Glow', 'F.trim (cabeça = cometa)', ESCURO, (g, p) => F.trim(g, L, ZIG, 0, p, { lw: 6, cor: [255, 70, 80], brilho: [14, 0.35], cabeca: 6 })],
  ['Trim Paths (Start/End)', 'F.trim(p0, p1) num arco', CLARO, (g, p) => F.trim(g, L, F.arco(240, 240, 150, 150, -Math.PI / 2, Math.PI * 1.5), Math.max(0, p - 0.35), p, { lw: 22, cor: AZUL, cap: 'butt' })],
  ['Rabisco + Turbulent Displace', 'F.rabisco (boil 12 fps)', CLARO, (g, p, t) => { palavra(g, 'valor', 240, 240, 96, NAVY); F.trim(g, L, F.rabisco(240, 244, 170, 92, t, 3), 0, p, { lw: 9, cor: [244, 200, 30] }); }],
  ['Typewriter + cursor', 'F.digitar + F.cursorTexto', AZUL, (g, p, t) => { const d = F.digitar('automatize', p * 30, 0, 20); g.save(); g.font = L.font(56, 500, 'Inter Display', true); g.fillStyle = '#fff'; g.fillText(d.txt, 60, 262); const w = g.measureText(d.txt).width; g.restore(); F.cursorTexto(g, 66 + w, 214, 62, t, !d.fim); }],
  ['Character Offset (scramble)', 'F.embaralhar', ESCURO, (g, p) => palavra(g, F.embaralhar('value.', p * 14, 0, { stagger: 1.4, dur: 5, seed: 4 }), 240, 240, 104, [240, 240, 244])],
  ['Slider + Math.round()', 'F.contador (pt-BR)', CLARO, (g, p) => palavra(g, F.contador(L, p, 0, 1, 0, 1240, { prefixo: '+' }), 240, 240, 110, NAVY)],
  ['Echo (6 ecos, decai 0,7)', 'F.eco', ESCURO, (g, p, t) => F.eco(g, L, p * 24, { n: 6, dt: 1, decai: 0.7 }, (h, tk) => { const x = 60 + tk * 15; h.fillStyle = 'rgb(255,214,64)'; h.beginPath(); h.arc(x, 240 + 40 * Math.sin(tk / 4), 34, 0, 7); h.fill(); })],
  ['Directional Blur (slam)', 'F.blurDirecional', CLARO, (g, p) => F.blurDirecional(g, L, 0, 160 * (1 - p), h => palavra(h, 'price.', 240 + 120 * (1 - L.E.out(p)), 240, 104, [224, 0, 17]), 14)],
  ['CC Radial Blur (zoom)', 'F.blurRadial', ESCURO, (g, p) => F.blurRadial(g, L, 240, 240, 0.6 * (1 - p), h => { L.halo(h, 240, 240, 120, 120, AZUL, 1); palavra(h, '✦', 240, 244, 120, [255, 255, 255]); }, 14)],
  ['Glow / Deep Glow', 'F.brilho', ESCURO, (g, p) => F.brilho(g, L, 6 + 14 * p, 0.4 + 0.6 * p, h => palavra(h, 'neon', 240, 240, 120, [80, 255, 160]))],
  ['Channel Shift (RGB split)', 'F.franjas', ESCURO, (g, p) => F.franjas(g, L, 10 * (1 - p) + 1, h => palavra(h, 'você', 240, 240, 120, [245, 245, 250]))],
  ['CC Light Sweep', 'F.varredura', CLARO, (g, p) => { const pil = h => { h.fillStyle = 'rgb(49,120,230)'; h.beginPath(); h.roundRect(60, 190, 360, 100, 50); h.fill(); }; pil(g); palavra(g, 'Saiba mais', 240, 242, 46, [255, 255, 255], 700); F.varredura(g, L, [60, 190, 420, 290], p * 0.999, h => { pil(h); }, { larg: 70 }); }],
  ['Linear Wipe + Feather', 'F.wipe', CLARO, (g, p) => F.wipe(g, L, [40, 170, 440, 310], p, h => palavra(h, 'revela', 240, 240, 110, NAVY), { pena: 60 })],
  ['Track Matte (painel)', 'F.matte', CLARO, (g, p) => { const px = 40 + 400 * p; g.fillStyle = 'rgb(10,26,51)'; g.fillRect(0, 0, px, P); palavra(g, 'divide', 240, 240, 120, NAVY); F.matte(g, L, h => { h.fillStyle = '#000'; h.fillRect(0, 0, px, P); }, h => palavra(h, 'divide', 240, 240, 120, [255, 255, 255])); }],
  ['Displacement em blocos', 'F.fatias (glitch)', ESCURO, (g, p, t) => F.fatias(g, L, t, [40, 170, 440, 310], h => palavra(h, 'not', 240, 240, 130, [245, 245, 250]), { n: 6, amp: 34 * (1 - p) })],
  ['Rectangle Size + Roundness', 'F.morfRet (linha → pílula)', CLARO, (g, p) => { const r = F.morfRet(L, { x: 60, y: 238, w: 360, h: 4, r: 2 }, { x: 90, y: 180, w: 300, h: 120 }, L.E.out(p)); g.fillStyle = 'rgb(49,120,230)'; g.beginPath(); g.roundRect(r.x, r.y, r.w, r.h, r.r); g.fill(); }],
  ['Ellipse Scale + Opacity', 'F.anel (toque)', CLARO, (g, p) => { F.anel(g, L, 240, 240, p * 0.98, { r0: 20, r1: 200 }); F.anel(g, L, 240, 240, Math.max(0.001, p - 0.25) * 0.98, { r0: 20, r1: 200 }); g.fillStyle = 'rgb(49,120,230)'; g.beginPath(); g.arc(240, 240, 22, 0, 7); g.fill(); }],
  ['Wave Warp (onda líquida)', 'F.onda', CLARO, (g, p, t) => F.onda(g, 460 - 300 * p, 22, 200, t / 3, AZUL, -10, 490, 490)],
  ['Particular (queda c/ gravidade)', 'F.particulas', ESCURO, (g, p) => { for (const q of F.particulas(21, 9, p * 26, { x0: 50, larg: 380, y0: -30, alt: 140, vy: 7, vyVar: 5, g: 0.45, janela: 10, s0: 0.5, sVar: 0.4 })) { g.save(); g.translate(q.x, q.y); g.rotate(q.rot); g.fillStyle = 'rgba(230,40,50,0.9)'; g.font = L.font(40 * q.s + 10, 800); g.fillText('−$', -20, 10); g.restore(); } }],
  ['Null + Parent (órbita)', 'F.orbita (50°/s)', CLARO, (g, p) => { const os = F.orbita(240, 240, 170, 60, 4, p * 90, 50); for (const o of os.filter(o => !o.frente)) { g.fillStyle = 'rgb(140,170,230)'; g.beginPath(); g.arc(o.x, o.y, 18, 0, 7); g.fill(); } L.halo(g, 240, 240, 70, 70, AZUL, 1); for (const o of os.filter(o => o.frente)) { g.fillStyle = 'rgb(49,120,230)'; g.beginPath(); g.arc(o.x, o.y, 26, 0, 7); g.fill(); } }],
];

function folha(ids, arq) {
  const W = ROT + PS.length * (CEL + 8) + 8, H = ids.length * (CEL + 8) + 50;
  const S = createCanvas(W, H), s = S.getContext('2d');
  s.fillStyle = '#18181b'; s.fillRect(0, 0, W, H);
  s.font = L.font(20, 700); s.fillStyle = '#e4e4e7';
  PS.forEach((p, j) => s.fillText(`p = ${String(p).replace('.', ',')}`, ROT + j * (CEL + 8) + 14, 32));
  ids.forEach((i, r) => {
    const [nome, fn, cor, desenha] = EFEITOS[i], y = 46 + r * (CEL + 8);
    s.font = L.font(19, 700); s.fillStyle = '#fafafa'; s.fillText(nome, 12, y + 34);
    s.font = L.font(16, 500); s.fillStyle = '#a1a1aa'; s.fillText(fn, 12, y + 60);
    PS.forEach((p, j) => {
      const c = createCanvas(P, P), g = c.getContext('2d'); fundo(g, cor);
      g.save(); desenha(g, p, Math.round(p * 30)); g.restore();
      s.drawImage(c, ROT + j * (CEL + 8), y, CEL, CEL);
    });
  });
  fs.writeFileSync(arq, S.toBuffer('image/jpeg', 88)); console.log(arq);
}
fs.mkdirSync(OUT, { recursive: true });
folha([...Array(10).keys()], path.join(OUT, 'efeitos-1.jpg'));
folha([...Array(10).keys()].map(i => i + 10), path.join(OUT, 'efeitos-2.jpg'));
