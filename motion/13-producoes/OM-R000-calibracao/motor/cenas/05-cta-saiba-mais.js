// OM-R000 · S5 (11–13 s): cartão final. A Orbe chega na posição exata da logo horizontal OFICIAL (corte casado com S4),
// a palavra OPENMIND entra por varredura, a pílula "Saiba mais" nasce em mola e a mão clica (pílula afunda + onda de luz).
const C = require('../comum');
const S4 = require('./04-mente-livre');
const { cursor } = require('../../../../ferramentas/motor/cursor');
const INI = 330, FIM = 390;
const LW = 840, LK = LW / C.LOGOH.w, LX = 540 - LW / 2, LY = 905.1 - C.LOGOH.cy * LK;   // logo: orbe cai em S4.P1
const PIL = { cx: 540, cy: 1196, w: 452, h: 134 };

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  mb: f => { const t = f - 0.5; return (t >= 20 && t < 40) ? 12 : 6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img(), t = n - INI;
    // v2 (auditoria v1: 0,27 s e 0,37 s parados no cartão final): empurrão contínuo + respiração, varredura de luz na
    // logo e a mão que relaxa depois do clique. Nada fica parado até o último quadro.
    const cam = { s: L.lerp(1.0, 1.075, L.E.io(t / 60)), x: 4 * Math.sin(t / 11), y: -10 * L.E.io(t / 60) };
    C.mundoClaro(ctx, L, cam, { ly: 980 });
    ctx.save(); C.cam(ctx, L, cam);
    // luz atrás da logo
    const hl = L.kf(t, [[0, 0, 'io'], [14, 1]]);       // começa igual ao fim de S4 (raio 1,75 r, 0,15) e cresce
    L.halo(ctx, S4.P1.x, S4.P1.y, L.lerp(S4.P1.r * 1.75, 230, hl), L.lerp(S4.P1.r * 1.75, 230, hl), C.COR.glow, L.lerp(0.15, 0.32, hl));
    L.halo(ctx, 540, 930, 620, 260, C.COR.ice, 0.22 * hl);
    const logoH = C.LOGOH.h * LK;
    // 1) wordmark por varredura da esquerda para a direita (máscara), com leve deslize
    const v = L.kf(t, [[0, 0, 'expoIO'], [13, 1]]);
    const xOrbeFim = LX + (C.LOGOH.cx + C.LOGOH.r + 20) * LK;
    ctx.save();
    ctx.beginPath(); ctx.rect(xOrbeFim, LY - 40, (LX + LW - xOrbeFim + 30) * v, logoH + 80); ctx.clip();
    C.sprite(ctx, L, I.logoH, 540 + (1 - v) * -60, LY + logoH / 2, LW, { sombras: [['rgba(14,30,90,0.20)', 6, 2, 8], ['rgba(14,30,90,0.10)', 30, 18, 40]] });
    ctx.restore();
    // varredura de luz na logo (CC Light Sweep: faixa inclinada de brilho só onde há logo, em 'screen')
    const sw = L.kf(t, [[15, 0, 'io'], [33, 1]]);
    if (sw > 0.001 && sw < 0.999) {
      const bx = L.lerp(LX - 260, LX + LW + 260, sw);
      L.layer(ctx, { op: 'screen', alpha: 0.85 }, g => {
        C.sprite(g, L, I.logoH, 540, LY + logoH / 2, LW);
        g.globalCompositeOperation = 'source-in';
        const G = g.createLinearGradient(bx - 150, LY - 40, bx + 150, LY + logoH + 40);
        G.addColorStop(0, 'rgba(255,255,255,0)'); G.addColorStop(0.5, 'rgba(235,244,255,0.95)'); G.addColorStop(1, 'rgba(255,255,255,0)');
        g.fillStyle = G; g.fillRect(LX - 40, LY - 60, LW + 80, logoH + 120);
      });
    }
    // 2) orbe: o sprite da Orbe (vindo de S4) troca para a orbe da própria logo por dissolução curta
    const troca = L.kf(t, [[6, 0, 'io'], [12, 1]]);
    ctx.save(); ctx.beginPath(); ctx.rect(LX - 60, LY - 60, xOrbeFim - LX + 60, logoH + 120); ctx.clip();
    if (troca > 0.001) C.sprite(ctx, L, I.logoH, 540, LY + logoH / 2, LW);   // a que entra fica inteira POR BAIXO
    ctx.restore();
    if (troca < 0.999) S4.desenhaOrbe(ctx, L, I, { x: S4.P1.x + 1.5 * Math.sin(t / 7), y: S4.P1.y, r: S4.P1.r }, 1 - troca);

    // 3) pílula "Saiba mais" em mola + rótulo branco com estilo de camada
    if (t >= 12) {
      const e = L.mola((t - 12) / 30, { freq: 2.0, amort: 0.5 });
      const clk = L.kf(t, [[37, 0, 'out'], [39, 1, 'io'], [45, 0]]);
      const k = Math.max(0.001, (0.35 + 0.65 * e) * (1 - 0.04 * clk));
      ctx.save(); ctx.translate(PIL.cx, PIL.cy + 5 * clk); ctx.scale(k, k); ctx.translate(-PIL.cx, -PIL.cy);
      ctx.globalAlpha *= L.clamp(e * 3);
      C.pilula(ctx, L, 'cta', PIL.cx - PIL.w / 2, PIL.cy - PIL.h / 2, PIL.w, PIL.h);
      const oR = { size: 62, weight: 700, ls: -0.02, fx: C.est(L, 'rotulo-botao') };
      const wR = C.larg(ctx, L, 'Saiba mais', oR);
      C.texto(ctx, L, 'Saiba mais', PIL.cx - wR / 2, PIL.cy + 22, oR);
      ctx.restore();
      // onda de luz do clique
      const u = (t - 38) / 16;
      if (u > 0 && u < 1) {
        L.halo(ctx, PIL.cx + 150, PIL.cy + 40, 140 + 260 * u, 140 + 260 * u, C.COR.glow, 0.5 * (1 - u), 'source-over');
        ctx.save(); ctx.strokeStyle = `rgba(49,120,230,${(0.6 * (1 - u)).toFixed(3)})`; ctx.lineWidth = 6 * (1 - u) + 1.5;
        ctx.beginPath(); ctx.arc(PIL.cx + 150, PIL.cy + 40, 50 + 300 * L.E.out(u), 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      }
    }
    // 4) mão: entra de baixo à direita, mira o botão, clica
    if (t >= 20) {
      const u = L.kf(t, [[20, 0, 'io'], [35, 1]]);
      const relaxa = L.kf(t, [[44, 0, 'io'], [60, 1]]);           // depois do clique a mão recua um pouco (gesto humano)
      const px = L.lerp(1010, PIL.cx + 150, u) + (1 - u) * (1 - u) * 60 + 46 * relaxa, py = L.lerp(1700, PIL.cy + 40, u) + 70 * relaxa;
      const clk = L.kf(t, [[36, 0, 'out'], [38, 1, 'io'], [43, 0]]);
      const sz = 150 * (1 - 0.1 * clk);
      cursor(ctx, L, 'point', px + 3.4 * sz / 32 + 4, py + 12.8 * sz / 32, sz, -0.12, 1);
    }
    ctx.restore();
  },
};
