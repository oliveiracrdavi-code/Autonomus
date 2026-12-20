// OM-R000 · S2 (3,2–5,3 s): mundo escuro tingido de vermelho (a dor) com chuva de teclas 3D em profundidade de campo.
// Gramática do mundo escuro do V11 (quadro 5,50 s, medido): quase preto tingido, UMA luz vermelha forte num canto e outra
// fraca no alto, um brilho neutro e suave atrás do texto, objetos ao fundo escuros e desfocados (perspectiva atmosférica),
// texto BRANCO. A cor mora na luz, não na palavra. A auditoria v1 reprovou a versão com 20 teclas vermelhas vivas,
// palavra vermelha e luz espalhada (ocupação 0,47, cor viva 0,19, centro tão escuro quanto os cantos, preto puro nas
// faces das teclas): ver ../auditoria/auditoria.md.
const C = require('../comum');
const INI = 96, FIM = 160;
const R = C.rnd(4242);
const Y_TXT = 1000;
// 12 teclas: z < 0,75 = fundo (pequenas, lentas, escuras e borradas); 0,75–1,12 = meio (bordas, menos escuras);
// z > 1,12 = frente (grandes, fora de foco, NA FRENTE do texto, só nas laterais)
const GOTAS = Array.from({ length: 12 }, (_, i) => {
  const z = i < 7 ? 0.34 + R() * 0.4 : i < 10 ? 0.78 + R() * 0.3 : 1.16 + R() * 0.12, esq = i % 2 === 0;
  const xb = z > 0.62 ? (esq ? -120 + R() * 230 : 970 + R() * 230) : 140 + R() * 800;
  return { k: i % 6, xb, fase: R(), z, r0: (R() - 0.5) * 1.4, vr: (R() - 0.5) * 0.06 };
}).sort((a, b) => a.z - b.z);
// gráfico em serra que se repete (a "rotina": sobe, cai, sobe, cai): Trim Paths com brilho, como a linha do V11
const SERRA = Array.from({ length: 9 }, (_, i) => [-60 + i * 150, i % 2 ? 330 : 470]);

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  mb: f => { const t = f - 0.5; return (t < 9 || t >= 57) ? 22 : 10; },
  shutter: f => { const t = f - 0.5; return t >= 57 ? 1.0 : 0.6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img(), t = n - INI;
    // câmera: continua o mergulho (vem de dentro, escala 1,28 → 1), empurra devagar e sai em chicote para a esquerda
    const s = L.kf(t, [[0, 1.28, 'expo'], [9, 1.0, 'lin'], [64, 1.06]]);
    const wx = L.kf(t, [[57, 0, 'expoIn'], [64, -1500]]);
    const dy = L.kf(t, [[9, 0, 'lin'], [64, -40]]);                   // deriva lenta para cima: nada parado
    C.mundoEscuro(ctx, L, [16, 5, 8], [
      { x: 40, y: 1840, rx: 820, ry: 700, cor: [150, 12, 24], a: 0.9 },     // a luz vermelha do canto (a "dor")
      { x: 930, y: 160, rx: 640, ry: 520, cor: [72, 7, 13], a: 0.85 },      // contraluz fraca no alto
      { x: 540, y: Y_TXT, rx: 700, ry: 520, cor: [44, 28, 32], a: 0.8 },     // brilho neutro atrás do texto
    ]);
    const cam = { s, x: wx, y: dy };
    const gota = (g, frente) => {
      const v = 18 + 26 * g.z, y = ((g.fase * 2700 + v * t) % 2700) - 380, x = g.xb - 0.12 * (y - Y_TXT) * g.z;
      const w = 150 + 260 * g.z, rot = g.r0 + g.vr * t;
      // profundidade: longe = escuro, dessaturado e borrado; perto = mais claro (a luz do mundo pega nas arestas)
      let blur, bri, sat;
      if (frente) { blur = (g.z - 1.12) * 40 + 9; bri = 0.5; sat = 0.85; }
      else if (g.z < 0.75) { blur = 4 + (0.75 - g.z) * 16; bri = 0.28 + 0.3 * (g.z - 0.34) / 0.41; sat = 0.55; }
      else { blur = 1.5; bri = 0.62 + 0.25 * (g.z - 0.78) / 0.3; sat = 0.85; }
      if (Math.abs(x - 540) < 520) bri *= 1 - 0.55 * Math.exp(-(((y - Y_TXT) / 300) ** 2));   // passa atrás do texto: some no escuro
      C.sprite(ctx, L, I.chuva[g.k], x, y, w, { rot, blur, filtro: `brightness(${bri.toFixed(3)}) saturate(${sat})` });
    };
    ctx.save(); C.cam(ctx, L, cam);
    for (const g of GOTAS) if (g.z <= 1.12) gota(g, false);
    // linha em serra (Trim Paths 0 → 100 % em 26 quadros, traço 5 px, brilho 14 px, vermelho apagado)
    const tp = L.kf(t, [[3, 0, 'io'], [29, 1]]);
    if (tp > 0.001) {
      ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
      const comp = SERRA.slice(1).reduce((a, p, i) => a + Math.hypot(p[0] - SERRA[i][0], p[1] - SERRA[i][1]), 0);
      for (const [lw, a, blur] of [[16, 0.18, 14], [5, 0.75, 0]]) {
        ctx.save(); ctx.strokeStyle = `rgba(196,28,40,${a})`; ctx.lineWidth = lw; if (blur) L.rawFilter(ctx, `blur(${blur}px)`);
        ctx.setLineDash([comp * tp, comp]); ctx.beginPath(); SERRA.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); ctx.restore();
      }
      ctx.restore();
    }
    ctx.restore();

    // ── texto branco: "Todo" (contexto, médio) + "santo dia." (sentido, grande), letra a letra ──────────────────
    ctx.save(); C.cam(ctx, L, { s, x: wx * 1.15, y: dy * 0.6 });     // texto um pouco mais rápido no chicote (paralaxe)
    const oT = { size: 104, weight: 500, ls: -0.03, fx: C.est(L, 'titulo-claro-no-escuro') };
    const oS = { size: 212, weight: 800, ls: -0.05, fx: C.est(L, 'titulo-claro-no-escuro') };
    const wT = C.larg(ctx, L, 'Todo', oT), wS = C.larg(ctx, L, 'santo dia.', oS);
    const aT = L.kf(t, [[1, 0, 'out'], [6, 1]]), dyT = L.kf(t, [[1, 30, 'out'], [7, 0]]);
    // brilho quente e baixo atrás da palavra (separa o texto do fundo sem virar "neon")
    L.halo(ctx, 540, 1010, 520, 170, [150, 40, 48], 0.2 * L.kf(t, [[4, 0, 'out'], [14, 1]]), 'lighter');
    ctx.save(); ctx.translate(0, dyT); C.texto(ctx, L, 'Todo', 540 - wT / 2, 866, Object.assign({ alpha: aT }, oT)); ctx.restore();
    C.letras(ctx, L, 'santo dia.', 540 - wS / 2, 1078, oS, n, INI + 4, { vel: 2.2, dur: 3, dy: 26, blur: 8 });
    ctx.restore();

    ctx.save(); C.cam(ctx, L, { s: s * 1.02, x: wx * 1.35, y: dy * 1.4 });   // frente: mais paralaxe ainda
    for (const g of GOTAS) if (g.z > 1.12) gota(g, true);
    ctx.restore();
    C.piso(ctx, [11, 4, 6]);   // Levels: preto de saída tingido (G2)
  },
};
