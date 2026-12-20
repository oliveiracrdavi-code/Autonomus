// OM-R000 · S1 (0–3,2 s): "Copiar." / "Colar." / "Repetir…": uma palavra por batida (técnica do V04B) com objeto 3D
// físico (teclas renderizadas no Blender), mundo claro do V11, socos de câmera nas batidas e mergulho final na tecla.
const C = require('../comum');
const FIM = 96;
const PAL = { x: 96, y: 800, size: 236, weight: 800, ls: -0.05 };
// batidas: entrada de cada palavra (slot vertical) e o aperto de cada tecla
const B = { colar: 30, repetir: 60, mergulho: 86 };
const APERTOS_V = [66, 72, 78, 84];

module.exports = {
  from: 0, to: FIM - 0.5,
  // amostras do obturador: muitas só onde há movimento rápido (queda/troca/mergulho); poucas amostras = cópias em degrau
  mb: f => ((f < 9) || (f >= 29 && f < 40) || (f >= 59 && f < 68) || f >= 84) ? 22 : 6,
  shutter: f => (f >= 84 ? 0.9 : 0.5),
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img();
    // mergulho: a escala muda muito entre as amostras do obturador; com passo de 3 % o estilo de camada é reaproveitado
    // (reescalado) em vez de reconstruído a cada amostra. Fora do mergulho, exato.
    L.fxPasso(n >= B.mergulho ? 0.03 : 0);
    // ── câmera: empurrão lento + socos nas batidas + mergulho na tecla V no fim ──────────────────────────────
    const push = L.lerp(1.0, 1.05, n / FIM);
    const soco = 0.024 * (C.soco(n - 12) + C.soco(n - 42)) + 0.012 * APERTOS_V.reduce((a, t) => a + C.soco(n - t), 0);
    const mg = L.kf(n, [[B.mergulho, 0, 'expoIn'], [FIM, 1]]);
    const alvo = [830, 1205];
    let tx = 0, ty = 0;
    for (const t of APERTOS_V) { const d = n - t; if (d > 0 && d < 8) { const a = 3.2 * Math.exp(-d / 2.5); tx += a * Math.sin(d * 2.9); ty += a * Math.cos(d * 3.7); } }
    const cam = { s: push + soco + mg * 2.4, cx: L.lerp(540, alvo[0], mg), cy: L.lerp(960, alvo[1], mg), x: tx, y: ty };
    C.mundoClaro(ctx, L, cam);
    ctx.save(); C.cam(ctx, L, cam);

    // ── teclas ─────────────────────────────────────────────────────────────────────────────────────────────
    // Ctrl azul: cai (aceleração da gravidade) e fica segurada; C cai, aperta, sai voando; V cai e é apertada em ritmo
    // já em cena no quadro 0 (meio da queda curta): o primeiro quadro precisa ter objeto, não vazio
    const yCtrl = L.kf(n, [[0, -330, 'in2'], [6, 0]]);
    const pCtrl = n < 6 ? 0 : Math.min(1, (n - 6) / 2);
    C.tecla(ctx, L, I.ctrl, 330, 1265 + yCtrl, 860, pCtrl);
    // C
    if (n < B.colar + 8) {
      const yC = L.kf(n, [[0, -520, 'in2'], [9, 0]]);
      const xC = L.kf(n, [[B.colar, 0, 'in2'], [B.colar + 7, 760]]);
      const rC = L.kf(n, [[B.colar, 0, 'in2'], [B.colar + 7, 0.55]]);
      C.tecla(ctx, L, I.teclaC, 830 + xC, 1215 + yC, 720, C.aperto(n - 12, 6), { rot: rC });
    }
    // V
    if (n >= B.colar + 1) {
      const yV = L.kf(n, [[B.colar + 1, -1250, 'in2'], [B.colar + 8, 0]]);
      let pV = C.aperto(n - 42, 6);
      for (const t of APERTOS_V) pV = Math.max(pV, C.aperto(n - t, 1));
      C.tecla(ctx, L, I.teclaV, 830, 1215 + yV, 720, pV);
    }

    // ── palavras (slot vertical: a que sai sobe acelerando, a que entra sobe de baixo e freia) ──────────────────
    const navy = C.est(L, 'titulo-navy'), verm = C.est(L, 'palavra-chave-quente');
    const palavra = (s, P, yOff, a, blur, esc) => {
      const o = { size: PAL.size, weight: PAL.weight, ls: PAL.ls, fx: P, alpha: a, blur };
      ctx.save(); ctx.translate(PAL.x, PAL.y + yOff);
      if (esc !== 1) { const cx = C.larg(ctx, L, s, o) / 2, cy = -PAL.size * 0.36; ctx.translate(cx, cy); ctx.scale(esc, esc); ctx.translate(-cx, -cy); }
      C.texto(ctx, L, s, 0, 0, o);
      ctx.restore();
    };
    // "Copiar.": já está na tela no quadro 0 (regra: a primeira palavra existe no primeiro quadro), entra com zoom-blur
    if (n < B.colar + 6) {
      const esc = L.kf(n, [[0, 1.34, 'expo'], [9, 1]]), bl = L.kf(n, [[0, 18, 'expo'], [8, 0]]);
      const sai = L.kf(n, [[B.colar, 0, 'in2'], [B.colar + 5, -420]]);
      palavra('Copiar.', navy, sai, L.kf(n, [[0, 0.35, 'out'], [5, 1]]), bl, esc);
    }
    if (n >= B.colar && n < B.repetir + 6) {
      const ent = L.kf(n, [[B.colar, 460, 'expo'], [B.colar + 8, 0]]);
      const sai = L.kf(n, [[B.repetir, 0, 'in2'], [B.repetir + 5, -420]]);
      palavra('Colar.', navy, ent + sai, 1, 0, 1);
    }
    if (n >= B.repetir) {
      const ent = L.kf(n, [[B.repetir, 460, 'expo'], [B.repetir + 8, 0]]);
      palavra('Repetir', verm, ent, 1, 0, 1);
      // reticências letra a letra (como o "demora…" do V11), cada ponto chega com o aperto da tecla
      const wR = C.larg(ctx, L, 'Repetir', { size: PAL.size, weight: PAL.weight, ls: PAL.ls });
      ctx.save(); ctx.translate(PAL.x + wR - 6, PAL.y + ent);
      C.letras(ctx, L, '...', 0, 0, { size: PAL.size, weight: PAL.weight, ls: -0.02, fx: verm }, n, APERTOS_V[0], { vel: 1 / 6, dur: 3, dy: 18, blur: 6 });
      ctx.restore();
    }
    ctx.restore();
    L.fxPasso(0);
  },
};
