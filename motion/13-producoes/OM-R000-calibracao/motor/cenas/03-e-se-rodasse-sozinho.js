// OM-R000 · S3 (5,3–8,7 s): volta ao mundo claro em chicote. Pergunta em 3 linhas (contexto pequeno + sentido grande,
// 1 palavra colorida) → câmera desce até a pílula de busca azul, que digita a 20 caracteres/s (medido no V11) e cresce
// pelos DOIS lados (a linha "desliza para recentrar", técnica do V03); as teclas Ctrl/C/V (o trabalho manual) flutuam em
// profundidade em volta e o Enter as empurra para longe com uma onda de luz; sai em chicote para cima.
// v2 (auditoria v1): chicote já começa com a cena na tela (o quadro 160 saía vazio), câmera viva em toda a cena (1,03 s
// parado na digitação), frase inteira sempre legível (a v1 cortava o começo da frase ao seguir o cursor).
const C = require('../comum');
const INI = 160, FIM = 262;
const FRASE = 'automatize o que se repete';
const T_DIG = 44, CPS = 20 / 30, T_ENTER = 88;
const PY = 2330, PH = 164, PCY = PY + PH / 2;          // pílula no mundo (a câmera desce até ela)
// teclas flutuando em volta da pílula (no mundo): longe = menor, mais clara e borrada; perto = grande e fora de foco
// par = paralaxe (fração do movimento vertical da câmera que a tecla acompanha): fundo < 1 < frente. Com par 0,62 a Ctrl
// já aparece embaixo durante a pergunta e "sobe devagar" na descida; a V da frente passa rápido (câmera 3D do AE).
// y = posição na tela DEPOIS da descida (o que se vê em volta da pílula); o código converte para o mundo.
const DESCE = -1456;
const FLUT = [
  { k: 'ctrl', x: 790, y: 664, par: 0.62, w: 300, blur: 2.5, filtro: 'contrast(0.86) brightness(1.06)', fase: 0.0, giro: -0.32 },
  { k: 'teclaC', x: 250, y: 1212, par: 0.72, w: 250, blur: 3.5, filtro: 'contrast(0.82) brightness(1.08)', fase: 2.1, giro: 0.26 },
  { k: 'teclaV', x: 905, y: 1349, par: 1.35, w: 470, blur: 11, filtro: 'none', fase: 4.0, giro: 0.42, frente: true },
];

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  mb: f => { const t = f - 0.5; return (t < 9 || (t >= 29 && t < 42) || (t >= 88 && t < 100) || t >= 95) ? 22 : 8; },
  shutter: f => { const t = f - 0.5; return (t < 9 || t >= 95) ? 1.0 : 0.6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const I = C.img(), t = n - INI;
    // ── tipografia da pergunta ──────────────────────────────────────────────────────────────────────────────
    const oP = { size: 86, weight: 500, ls: -0.03, fx: C.est(L, 'pergunta') };
    const navy = C.est(L, 'titulo-navy');
    const azul = C.est(L, 'palavra-chave-fria');
    let oG = { size: 200, weight: 800, ls: -0.05, fx: navy };
    const wMax = Math.max(C.larg(ctx, L, 'rodasse', oG), C.larg(ctx, L, 'sozinho?', oG));
    if (wMax > 900) oG.size = Math.floor(200 * 900 / wMax);
    const oA = Object.assign({}, oG, { fx: azul, cor: C.COR.royal });

    // ── digitação: largura contínua; a pílula cresce pelos dois lados, centrada ──────────────────────────────
    const oD = { size: 62, weight: 500, ls: -0.02, italic: true, color: '#ffffff' };
    const wFrase = C.larg(ctx, L, FRASE, oD);
    if (wFrase > 760) oD.size = Math.floor(62 * 760 / wFrase);
    const nc = L.clamp((t - T_DIG) * CPS, 0, FRASE.length);
    const ni = Math.floor(nc), digitado = FRASE.slice(0, ni);
    const wDig = C.larg(ctx, L, digitado, oD) + (ni < FRASE.length ? (nc - ni) * C.larg(ctx, L, FRASE[ni], oD) : 0);
    const PAD_E = 132, PAD_D = 74;                      // lupa + respiro à esquerda; respiro à direita
    const PW = Math.round(Math.max(520, PAD_E + wDig + 14 + PAD_D) / 6) * 6;   // degraus de 6 px: o estilo de camada é reaproveitado
    const PX = 540 - PW / 2, X_TXT = PX + PAD_E;

    // ── câmera ──────────────────────────────────────────────────────────────────────────────────────────────
    const entra = L.kf(t, [[0, 560, 'expo'], [8, 0]]);          // o chicote já começa com a cena na tela (corte em movimento)
    const desce = L.kf(t, [[29, 0, 'expoIO'], [41, DESCE]]);
    const sobe = L.kf(t, [[95, 0, 'expoIn'], [102, 1700]]);
    const push = L.lerp(1.0, 1.075, L.E.io(t / 102));
    const soco = 0.035 * C.soco(t - (T_ENTER + 1));
    const deriva = 16 * Math.sin(t / 17);                       // a câmera "respira" (operador humano, nunca parada)
    const cam = { s: push + soco, x: entra + deriva * 0.5, y: desce + sobe + deriva, rot: 0.004 * Math.sin(t / 23) };
    C.mundoClaro(ctx, L, cam);
    ctx.save(); C.cam(ctx, L, cam);

    // pergunta: linhas entram em sequência (a 1ª já está lá durante o chicote)
    const X = 96;
    C.texto(ctx, L, 'E se isso', X, 760, oP);
    if (t >= 3) { const e = L.E.expo(L.clamp((t - 3) / 7)); ctx.save(); ctx.translate(0, (1 - e) * 60); C.texto(ctx, L, 'rodasse', X, 760 + oG.size * 0.98, Object.assign({ alpha: e, blur: (1 - e) * 10 }, oG)); ctx.restore(); }
    C.letras(ctx, L, 'sozinho?', X, 760 + oG.size * 1.96, oA, t, 8, { vel: 2.4, dur: 3, dy: 24, blur: 8 });

    ctx.restore();

    // teclas flutuantes com paralaxe própria (atrás e na frente da pílula); o Enter manda todas para longe girando
    const onda = L.E.out(L.clamp((t - T_ENTER) / 16));
    const PCY_TELA = PCY + DESCE;                                   // centro da pílula na tela depois da descida
    const tecla = tc => {
      ctx.save(); C.cam(ctx, L, { s: cam.s, x: cam.x, y: (desce + sobe) * tc.par + deriva, rot: cam.rot });
      const yw = tc.y - DESCE * tc.par;                             // posição no "mundo" desta tecla
      const fl = Math.sin(t / 13 + tc.fase), dxo = tc.x - 540, dyo = tc.y - PCY_TELA, d = Math.hypot(dxo, dyo);
      const x = tc.x + 10 * Math.cos(t / 19 + tc.fase) + dxo / d * 520 * onda, y = yw + 18 * fl + dyo / d * 520 * onda;
      C.sprite(ctx, L, I[tc.k], x, y, tc.w * (1 + 0.12 * onda), { rot: tc.giro + 0.05 * fl + 1.4 * onda * Math.sign(dxo), blur: tc.blur + 6 * onda,
        filtro: tc.filtro, sombras: tc.frente ? null : [['rgba(14,18,40,0.16)', 22, 18, 36]] });
      ctx.restore();
    };
    for (const tc of FLUT) if (!tc.frente) tecla(tc);
    ctx.save(); C.cam(ctx, L, cam);

    // pílula de busca
    if (t >= 24) {
      const e = L.kf(t, [[24, 0, 'expo'], [40, 1]]);
      const press = L.kf(t, [[T_ENTER, 0, 'out'], [T_ENTER + 2, 1, 'io'], [T_ENTER + 7, 0]]);
      ctx.save();
      ctx.translate(540, PCY); const k = (0.86 + 0.14 * e) * (1 - 0.025 * press); ctx.scale(k, k); ctx.translate(-540, -PCY - 6 * press);
      ctx.globalAlpha *= L.clamp(e * 2.2);
      C.pilula(ctx, L, 'busca' + PW, PX, PY, PW, PH);
      C.lupa(ctx, PX + 78, PCY - 9, 24);
      if (digitado.length) C.texto(ctx, L, digitado, X_TXT, PCY + 22, Object.assign({ shadow: ['rgba(8,24,90,0.45)', 6, 0, 3] }, oD));
      // cursor de texto: sólido enquanto digita, pisca (8 on / 8 off) parado
      const digitando = t >= T_DIG - 2 && t < T_DIG + FRASE.length / CPS + 3;
      if (digitando || Math.floor(t / 8) % 2 === 0) { ctx.fillStyle = 'rgba(255,255,255,0.95)'; ctx.fillRect(X_TXT + wDig + 7, PY + 42, 5, PH - 84); }
      ctx.restore();
      // pulso do Enter: flash de luz azul + anel
      const fl = L.clamp(1 - (t - T_ENTER) / 12);
      if (t >= T_ENTER && fl > 0) {
        L.halo(ctx, 540, PCY, PW * 0.8, PH * 2.1, C.COR.glow, 0.55 * fl, 'screen');
        const r = 60 + (1 - fl) * 560;
        ctx.save(); ctx.strokeStyle = `rgba(79,147,245,${(0.55 * fl).toFixed(3)})`; ctx.lineWidth = 8 * fl + 1;
        ctx.beginPath(); ctx.ellipse(540, PCY, r, r * 0.42, 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      }
    }
    ctx.restore();
    for (const tc of FLUT) if (tc.frente) tecla(tc);
  },
};
