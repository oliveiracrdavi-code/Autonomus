// OM-R000 · S4 (8,7–11 s): a Orbe OFICIAL (PNG recortado da logo, nunca recriada) sobe em mola e "engole" as teclas:
// cada tecla acelera para o centro, encolhe, entra atrás do vidro e a Orbe responde com pulso de luz. Depois a ✦ dá o
// brilho (micro-assinatura, 1× no vídeo) e a Orbe viaja até a posição exata da logo horizontal (corte casado com S5).
const C = require('../comum');
const INI = 262, FIM = 330;
// pose da Orbe: centro do DISCO na tela e raio do disco (px)
// v2 (auditoria v1): raio 312 → 280 e sprite centrado. Com 312 o anel encostava/cortava na borda direita e parecia
// acidente (anel = 2,25 × raio; com os pulsos de chegada, +7 %). Agora sobram ≥ 55 px de cada lado no pior quadro.
const P0 = { x: 552, y: 1236, r: 280 };
const P1 = { x: 251.6, y: 905.1, r: 163.1 * 840 / 1600 };          // = orbe da logo horizontal em S5 (largura 840)
const TECLAS = [
  { k: 'teclaC', de: [-340, 640], t0: 4, w: 520, giro: 2.4 },
  { k: 'ctrl', de: [1460, 930], t0: 8, w: 640, giro: -2.0 },
  { k: 'teclaV', de: [180, 2380], t0: 12, w: 520, giro: 2.8 },
];
const DUR = 12;

function poseOrbe(L, t) {
  const m = C.soco;
  let x = P0.x, y = P0.y, r = P0.r;
  // entrada em mola (de baixo, um pouco menor)
  const e = L.mola(t / 30, { freq: 1.7, amort: 0.5 });
  y += (1 - e) * 900; r *= 0.82 + 0.18 * e;
  // flutuação lenta (nada fica parado)
  y += 7 * Math.sin(t / 9.5); x += 3 * Math.cos(t / 12);
  // pulsos nas chegadas das teclas
  for (const tc of TECLAS) r *= 1 + 0.035 * m(t - (tc.t0 + DUR));
  // viagem para a logo horizontal (casa com S5)
  const v = L.kf(t, [[54, 0, 'expoIO'], [68, 1]]);
  return { x: L.lerp(x, P1.x, v), y: L.lerp(y, P1.y, v), r: L.lerp(r, P1.r, v), v };
}
function desenhaOrbe(ctx, L, I, p, a = 1) {
  const k = p.r / C.ORBE.r, w = C.ORBE.w * k;
  const cx = p.x - (C.ORBE.cx - C.ORBE.w / 2) * k, cy = p.y - (C.ORBE.cy - C.ORBE.h / 2) * k;
  C.sprite(ctx, L, I.orbe, cx, cy, w, { alpha: a, sombras: [['rgba(14,30,90,0.22)', 10 * k * 2.2, 4 * k, 18 * k], ['rgba(14,30,90,0.12)', 60 * k, 30 * k, 80 * k]] });
  return { sx: cx + (C.ORBE.estrela[0] - C.ORBE.w / 2) * k, sy: cy + (C.ORBE.estrela[1] - C.ORBE.h / 2) * k, k };
}

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  P1, poseOrbe, desenhaOrbe,
  mb: f => { const t = f - 0.5; return (t < 9 || (t >= 4 && t < 28) || t >= 53) ? 16 : 6; },
  shutter: f => { const t = f - 0.5; return t < 8 ? 1.0 : 0.6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img(), t = n - INI;
    const entra = L.kf(t, [[0, -1500, 'expo'], [8, 0]]);
    const p = poseOrbe(L, t);
    // a câmera volta a 1,0 e o ponto de luz vai para o lugar do de S5 enquanto a Orbe viaja (corte casado sem pulo)
    const cam = { s: L.lerp(L.lerp(1.0, 1.035, t / 68), 1.0, p.v), x: 0, y: entra };
    C.mundoClaro(ctx, L, cam, { ly: L.lerp(1150, 980, p.v) });
    ctx.save(); C.cam(ctx, L, cam);

    // halo azul suave atrás da Orbe (luz que ela "emite" no mundo claro) + sombra de contato no chão
    const chegadas = TECLAS.reduce((a, tc) => a + C.soco(t - (tc.t0 + DUR)), 0);
    L.halo(ctx, p.x, p.y, p.r * 1.75, p.r * 1.75, C.COR.glow, (0.30 + 0.16 * chegadas) * (1 - 0.5 * p.v));
    L.contato(ctx, p.x + p.r * 0.08, p.y + p.r * 1.18, p.r * 1.6, p.r * 0.26, 0.20 * (1 - p.v));

    // teclas indo para dentro: a parte final do trajeto passa ATRÁS da Orbe (entra no vidro)
    const tecla = (tc, atras) => {
      const u = (t - tc.t0) / DUR; if (u <= 0 || u >= 1) return;
      const e = L.E.in2(u);
      if ((e > 0.62) !== atras) return;
      const ctrlx = (tc.de[0] + p.x) / 2 + (tc.de[1] - p.y) * 0.25, ctrly = (tc.de[1] + p.y) / 2 - (tc.de[0] - p.x) * 0.25;
      const x = (1 - e) * (1 - e) * tc.de[0] + 2 * (1 - e) * e * ctrlx + e * e * p.x;
      const y = (1 - e) * (1 - e) * tc.de[1] + 2 * (1 - e) * e * ctrly + e * e * p.y;
      C.sprite(ctx, L, I[tc.k], x, y, tc.w * (1 - 0.82 * e), { rot: tc.giro * e, alpha: 1 - L.clamp((e - 0.8) / 0.2) });
    };
    for (const tc of TECLAS) tecla(tc, true);
    const est = desenhaOrbe(ctx, L, I, p);
    for (const tc of TECLAS) tecla(tc, false);
    // flash interno a cada chegada + brilho da ✦ (assinatura)
    L.halo(ctx, est.sx, est.sy, p.r * 0.9, p.r * 0.9, [190, 225, 255], 0.55 * chegadas, 'lighter');
    const fl = t < 30 ? 0 : (t < 33 ? (t - 30) / 3 : Math.exp(-(t - 33) / 7));
    C.flare(ctx, L, est.sx, est.sy, p.r * 0.95, fl * (1 - p.v));

    // texto: "Mente" (navy) / "livre" (azul, a única palavra colorida) / "pro que importa." (contexto)
    const sai = L.kf(t, [[52, 0, 'in2'], [60, -620]]), aS = L.kf(t, [[52, 1, 'in2'], [60, 0]]);
    const oG = { size: 212, weight: 800, ls: -0.05, fx: C.est(L, 'titulo-navy') };
    const oA = Object.assign({}, oG, { fx: C.est(L, 'palavra-chave-fria'), cor: C.COR.royal });
    const oP = { size: 84, weight: 500, ls: -0.03, fx: C.est(L, 'pergunta') };
    ctx.save(); ctx.translate(0, sai); ctx.globalAlpha *= aS;
    const linha = (s, o, y, t0) => { if (t < t0) return; const e = L.E.expo(L.clamp((t - t0) / 8)); ctx.save(); ctx.translate(0, (1 - e) * 110); C.texto(ctx, L, s, 96, y, Object.assign({ alpha: L.clamp(e * 1.6), blur: (1 - e) * 12 }, o)); ctx.restore(); };
    linha('Mente', oG, 470, 16);
    C.letras(ctx, L, 'livre', 96, 470 + 196, oA, t, 22, { vel: 2, dur: 3, dy: 26, blur: 8 });
    linha('pro que importa.', oP, 470 + 196 + 118, 30);
    ctx.restore();
    ctx.restore();
  },
};
