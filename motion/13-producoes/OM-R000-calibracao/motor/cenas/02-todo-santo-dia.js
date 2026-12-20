// OM-R000 · S2 (3,2–5,3 s): mundo escuro tingido de vermelho (a dor) com chuva de teclas 3D em profundidade de campo.
// Técnica do V11 (mundo vermelho com números caindo): luz gaussiana tingida, nunca preto absoluto, objetos com a luz do
// mundo já no render (Blender, clima escuro-vermelho), desfoque por profundidade (longe = pequeno, lento e borrado;
// perto = grande, rápido e fora de foco NA FRENTE do texto).
const C = require('../comum');
const INI = 96, FIM = 160;
const R = C.rnd(4242);
// legibilidade > densidade (regra do V11: no mundo vermelho os objetos ficam nas bordas e o miolo atrás do texto é escuro).
// Teclas médias/próximas (z > 0,62) cruzam a FAIXA DO TEXTO (y ≈ 1000) já na borda; só as distantes (pequenas, borradas,
// apagadas) podem passar pelo miolo, e ainda escurecem ao cruzar a faixa.
const Y_TXT = 1000;
const GOTAS = Array.from({ length: 20 }, (_, i) => {
  const z = 0.32 + R() * 0.95, esq = R() < 0.5;
  const xb = z > 0.62 ? (esq ? -150 + R() * 250 : 980 + R() * 250) : 120 + R() * 840;
  return { k: i % 6, xb, fase: R(), z, r0: (R() - 0.5) * 1.4, vr: (R() - 0.5) * 0.07 };
}).sort((a, b) => a.z - b.z);

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  mb: f => { const t = f - 0.5; return (t < 9 || t >= 57) ? 22 : 10; },
  shutter: f => { const t = f - 0.5; return t >= 57 ? 1.0 : 0.6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img(), t = n - INI;
    // câmera: continua o mergulho (vem de dentro, escala 1,28 → 1) e sai em chicote para a esquerda
    const s = L.kf(t, [[0, 1.28, 'expo'], [9, 1.0, 'lin'], [64, 1.045]]);
    const wx = L.kf(t, [[57, 0, 'expoIn'], [64, -1500]]);
    C.mundoEscuro(ctx, L, [17, 5, 8], [
      { x: 170, y: 250, rx: 950, ry: 800, cor: [156, 14, 24], a: 0.95 },
      { x: 990, y: 1720, rx: 950, ry: 720, cor: [96, 8, 15], a: 0.75 },
    ]);
    const cam = { s, x: wx, y: 0 };
    const gota = (g, frente) => {
      const v = 24 + 30 * g.z, y = ((g.fase * 2700 + v * t) % 2700) - 380, x = g.xb - 0.12 * (y - Y_TXT) * g.z;
      const w = 150 + 270 * g.z, rot = g.r0 + g.vr * t;
      let blur = 0, a = 1;
      if (g.z < 0.75) { blur = (0.75 - g.z) * 18; a = 0.35 + 0.55 * (g.z - 0.32) / 0.43; }
      if (Math.abs(x - 540) < 560) a *= 1 - 0.6 * Math.exp(-(((y - Y_TXT) / 300) ** 2));   // passa atrás do texto: apaga
      if (frente) { blur = (g.z - 1.12) * 34 + 3; a = 0.92; }
      C.sprite(ctx, L, I.chuva[g.k], x, y, w, { rot, blur, alpha: a });
    };
    ctx.save(); C.cam(ctx, L, cam);
    for (const g of GOTAS) if (g.z <= 1.12) gota(g, false);
    ctx.restore();

    // ── texto: "Todo" pequeno (contexto) + "santo dia." grande e vermelho (sentido), letra a letra ──────────────
    ctx.save(); C.cam(ctx, L, { s: s * 1.0, x: wx * 1.15, y: 0 });     // texto um pouco mais rápido no chicote (paralaxe)
    const oT = { size: 116, weight: 500, ls: -0.03, fx: C.est(L, 'titulo-claro-no-escuro') };
    const oS = { size: 218, weight: 800, ls: -0.05, fx: C.est(L, 'palavra-no-escuro') };
    const wT = C.larg(ctx, L, 'Todo', oT), wS = C.larg(ctx, L, 'santo dia.', oS);
    const aT = L.kf(t, [[1, 0, 'out'], [6, 1]]), dyT = L.kf(t, [[1, 30, 'out'], [7, 0]]);
    // brilho vermelho atrás da palavra (o "glow" do concorrente no V11)
    L.halo(ctx, 540, 1010, 500, 150, [235, 30, 40], 0.24 * L.kf(t, [[4, 0, 'out'], [14, 1]]), 'lighter');
    ctx.save(); ctx.translate(0, dyT); C.texto(ctx, L, 'Todo', 540 - wT / 2, 860, Object.assign({ alpha: aT }, oT)); ctx.restore();
    C.letras(ctx, L, 'santo dia.', 540 - wS / 2, 1078, oS, n, INI + 4, { vel: 2.2, dur: 3, dy: 26, blur: 8 });
    ctx.restore();

    ctx.save(); C.cam(ctx, L, { s: s * 1.02, x: wx * 1.35, y: 0 });   // frente: mais paralaxe ainda
    for (const g of GOTAS) if (g.z > 1.12) gota(g, true);
    ctx.restore();
  },
};
