// OM-R000 · S3 (5,3–8,7 s): volta ao mundo claro em chicote. Pergunta em 3 linhas (contexto pequeno + sentido grande,
// 1 palavra colorida) → câmera desce até a pílula de busca azul, que digita a ~20 caracteres/s (medido no V11) com a
// câmera seguindo o cursor; "Enter" com pulso de luz; sai em chicote para cima.
const C = require('../comum');
const INI = 160, FIM = 262;
const FRASE = 'automatize o que se repete';
const T_DIG = 44, CPS = 20 / 30, T_ENTER = 88;

module.exports = {
  from: INI - 0.5, to: FIM - 0.5,
  mb: f => { const t = f - 0.5; return (t < 8 || (t >= 29 && t < 42) || t >= 95) ? 22 : 6; },
  shutter: f => { const t = f - 0.5; return (t < 8 || t >= 95) ? 1.0 : 0.6; },
  async preload(L) { await C.carregar(L); },
  draw(ctx, f, n, L) {
    const t = n - INI;
    // ── tipografia da pergunta ──────────────────────────────────────────────────────────────────────────────
    const oP = { size: 86, weight: 500, ls: -0.03, fx: C.est(L, 'pergunta') };
    const navy = C.est(L, 'titulo-navy');
    const azul = C.est(L, 'palavra-chave-fria');
    let oG = { size: 200, weight: 800, ls: -0.05, fx: navy };
    const wMax = Math.max(C.larg(ctx, L, 'rodasse', oG), C.larg(ctx, L, 'sozinho?', oG));
    if (wMax > 900) oG.size = Math.floor(200 * 900 / wMax);
    const oA = Object.assign({}, oG, { fx: azul, cor: C.COR.royal });

    // ── digitação: largura contínua (a câmera segue o cursor sem trancos) ────────────────────────────────────
    const oD = { size: 76, weight: 500, ls: -0.02, italic: true, color: '#ffffff' };
    const nc = L.clamp((t - T_DIG) * CPS, 0, FRASE.length);
    const ni = Math.floor(nc), digitado = FRASE.slice(0, ni);
    const wDig = C.larg(ctx, L, digitado, oD) + (ni < FRASE.length ? (nc - ni) * C.larg(ctx, L, FRASE[ni], oD) : 0);
    const PX = 64, PY = 2330, PH = 172, X_TXT = PX + 168;
    const PW = Math.max(948, X_TXT - PX + wDig + 110);

    // ── câmera ──────────────────────────────────────────────────────────────────────────────────────────────
    const entra = L.kf(t, [[0, 1500, 'expo'], [8, 0]]);
    const desce = L.kf(t, [[29, 0, 'expoIO'], [41, -1376]]);
    const segue = -Math.max(0, X_TXT + wDig + 26 - 900);
    const sobe = L.kf(t, [[95, 0, 'expoIn'], [102, 1700]]);
    const push = L.lerp(1.0, 1.04, t / 102);
    const soco = 0.03 * C.soco(t - (T_ENTER + 1));
    const cam = { s: push + soco, x: entra + segue, y: desce + sobe };
    C.mundoClaro(ctx, L, cam);
    ctx.save(); C.cam(ctx, L, cam);

    // pergunta: linhas entram em sequência (a 1ª já está lá durante o chicote)
    const X = 96;
    C.texto(ctx, L, 'E se isso', X, 760, oP);
    if (t >= 3) { const e = L.E.expo(L.clamp((t - 3) / 7)); ctx.save(); ctx.translate(0, (1 - e) * 60); C.texto(ctx, L, 'rodasse', X, 760 + oG.size * 0.98, Object.assign({ alpha: e, blur: (1 - e) * 10 }, oG)); ctx.restore(); }
    C.letras(ctx, L, 'sozinho?', X, 760 + oG.size * 1.96, oA, t, 8, { vel: 2.4, dur: 3, dy: 24, blur: 8 });

    // pílula de busca
    if (t >= 24) {
      const e = L.kf(t, [[24, 0, "expo"], [40, 1]]);
      const press = L.kf(t, [[T_ENTER, 0, 'out'], [T_ENTER + 2, 1, 'io'], [T_ENTER + 7, 0]]);
      ctx.save();
      ctx.translate(PX + 470, PY + PH / 2); const k = (0.86 + 0.14 * e) * (1 - 0.025 * press); ctx.scale(k, k); ctx.translate(-(PX + 470), -(PY + PH / 2) - 6 * press);
      ctx.globalAlpha *= L.clamp(e * 2.2);
      C.pilula(ctx, L, 'busca' + Math.round(PW), PX, PY, PW, PH);
      C.lupa(ctx, PX + 92, PY + PH / 2 - 10, 26);
      if (digitado.length) C.texto(ctx, L, digitado, X_TXT, PY + PH / 2 + 27, Object.assign({ shadow: ['rgba(8,24,90,0.45)', 6, 0, 3] }, oD));
      // cursor de texto: sólido enquanto digita, pisca (8 on / 8 off) parado
      const digitando = t >= T_DIG - 2 && t < T_DIG + FRASE.length / CPS + 3;
      if (digitando || Math.floor(t / 8) % 2 === 0) { ctx.fillStyle = 'rgba(255,255,255,0.95)'; ctx.fillRect(X_TXT + wDig + 8, PY + 44, 5, PH - 88); }
      ctx.restore();
      // pulso do Enter: flash de luz azul + anel
      const fl = L.clamp(1 - (t - T_ENTER) / 12);
      if (t >= T_ENTER && fl > 0) {
        L.halo(ctx, PX + PW / 2, PY + PH / 2, PW * 0.75, PH * 1.9, C.COR.glow, 0.55 * fl, 'screen');
        const r = 60 + (1 - fl) * 520;
        ctx.save(); ctx.strokeStyle = `rgba(79,147,245,${(0.55 * fl).toFixed(3)})`; ctx.lineWidth = 8 * fl + 1;
        ctx.beginPath(); ctx.ellipse(X_TXT + wDig + 10, PY + PH / 2, r, r * 0.42, 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
      }
    }
    ctx.restore();
  },
};
