// Motor ÓRBITA · efeitos.js: os efeitos de After Effects que aparecem nas referências, como funções do motor.
// Cada função tem o nome do efeito do AE no comentário e os parâmetros medidos nos dossiês (seção 11.1 de V01–V16).
// Catálogo completo (efeito → função → onde aparece): motion/14-estilo-mestre/14-efeitos-after-effects.md
//
// Convenções: ctx = contexto 2D do quadro (espaço 1080 × 1920); L = lib.js; p = progresso 0..1 (já com easing, se quiser);
// fn(g) = função que desenha a camada no contexto g. Tudo é determinístico (semente fixa): workers e amostras de motion
// blur desenham exatamente a mesma coisa. Nenhuma função depende de relógio ou Math.random.
'use strict';

// ── utilidades ──────────────────────────────────────────────────────────────────────────────────────────────────────
// PRNG com semente (mulberry32): o mesmo número em todo worker e em toda amostra do obturador
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const hash = (a, b = 0) => rnd((a * 73856093) ^ (b * 19349663))();
const comp = pts => pts.slice(1).reduce((a, p, i) => a + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]), 0);
const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// wiggle(freq, amp) do AE: ruído suave (soma de senos com fases da semente). t em quadros, freq em Hz (30 fps).
function wiggle(t, freq = 1, amp = 1, seed = 1) {
  const R = rnd(seed); let v = 0, n = 0;
  for (const k of [1, 2.13, 3.71]) { const ph = R() * 6.283, w = 6.283 * freq * k / 30; v += Math.sin(t * w + ph) / k; n += 1 / k; }
  return amp * v / n;
}

// ── Trim Paths (Start/End) + Stroke: traço desenhado. pts = [[x,y],...]; p0..p1 = trecho visível (0..1) ──────────────
// o.lw (px), o.cor [r,g,b], o.a, o.cap ('round'), o.brilho = [raio, opacidade] (passe de glow embaixo, como o Glow do AE)
// o.cabeca = raio do ponto brilhante na ponta (o "cometa" do V04/V09)
function trim(ctx, L, pts, p0, p1, o = {}) {
  if (p1 - p0 <= 1e-4) return;
  const C = comp(pts), cor = o.cor || [255, 255, 255];
  const passe = (lw, a, blur) => {
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineCap = o.cap || 'round'; ctx.lineWidth = lw; ctx.strokeStyle = rgba(cor, a);
    if (blur) L.rawFilter(ctx, `blur(${blur * (L.base || 1)}px)`);
    ctx.setLineDash([C * (p1 - p0), C * 2]); ctx.lineDashOffset = -C * p0;
    ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); ctx.restore();
  };
  if (o.brilho) passe((o.lw || 4) + o.brilho[0] * 0.6, o.brilho[1], o.brilho[0]);
  passe(o.lw || 4, o.a ?? 1, 0);
  if (o.cabeca) { const q = ponto(pts, p1); L.halo(ctx, q[0], q[1], o.cabeca * 3, o.cabeca * 3, cor, 0.9, 'lighter'); L.halo(ctx, q[0], q[1], o.cabeca, o.cabeca, [255, 255, 255], 1, 'lighter'); }
}
// ponto a uma fração do comprimento da polilinha (para a cabeça do traço, ou para a câmera seguir a ponta)
function ponto(pts, p) {
  const C = comp(pts) * Math.max(0, Math.min(1, p)); let a = 0;
  for (let i = 1; i < pts.length; i++) {
    const s = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    if (a + s >= C) { const u = s ? (C - a) / s : 0; return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * u, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * u]; }
    a += s;
  }
  return pts[pts.length - 1];
}
// arco/elipse como polilinha (anel do timer do V12, arcos girando do V04, círculo do Venn do V14)
function arco(cx, cy, rx, ry, a0, a1, n = 96) { return Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; }); }
// rabisco à mão ("Turbulent Displace" com boil de 12 fps do V04): círculo irregular que tremula em degraus de 2 quadros
function rabisco(cx, cy, rx, ry, t, seed = 7, amp = 0.06, voltas = 1.12) {
  const q = Math.floor(t / 2), n = 120;
  return Array.from({ length: n + 1 }, (_, i) => {
    const a = -Math.PI / 2 + voltas * 2 * Math.PI * i / n, k = 1 + amp * (hash(seed + q, i >> 3) - 0.5) + 0.04 * Math.sin(a * 3 + seed);
    return [cx + rx * k * Math.cos(a), cy + ry * k * Math.sin(a)];
  });
}

// ── Typewriter (Text Animator Opacity por caractere / expressão substr) ───────────────────────────────────────────
// cps = caracteres por segundo (V03: 28 e 56 no autocompletar; V11: 20). Devolve { txt, n, parcial } para medir largura contínua.
function digitar(s, t, t0, cps = 20, fps = 30) {
  const nc = Math.max(0, Math.min(s.length, (t - t0) * cps / fps)), n = Math.floor(nc);
  return { txt: s.slice(0, n), n, parcial: nc - n, fim: n >= s.length };
}
// cursor de texto: sólido enquanto digita, pisca a ~2 Hz parado (8 quadros aceso / 8 apagado, medido no V03/V11)
function cursorTexto(ctx, x, y, h, t, digitando, cor = 'rgba(255,255,255,0.95)', lw = 5) {
  if (!digitando && Math.floor(t / 8) % 2) return;
  ctx.save(); ctx.fillStyle = cor; ctx.fillRect(x, y, lw, h); ctx.restore();
}

// ── Character Offset aleatório (scramble do V04/V10): cada letra sorteia caracteres até pousar ────────────────────
// stagger = quadros entre letras; sorteios trocam a cada `passo` quadros (V10: 4–6 sorteios por letra, 33 ms)
function embaralhar(s, t, t0, o = {}) {
  const st = o.stagger ?? 1, dur = o.dur ?? 5, passo = o.passo ?? 1, set = o.conjunto || 'abcdefghijklmnopqrstuvwxyz', seed = o.seed ?? 11;
  let r = '';
  for (let i = 0; i < s.length; i++) {
    const pouso = t0 + i * st + dur;
    if (s[i] === ' ' || t >= pouso) { r += s[i]; continue; }
    if (t < t0 + i * st) { r += o.vazio ?? ' '; continue; }
    r += set[Math.floor(hash(seed + i, Math.floor(t / passo)) * set.length)];
  }
  return r;
}

// ── Slider Control + Math.round() (contadores do V11/V15) ────────────────────────────────────────────────────────────
// número em pt-BR com separador de milhar; e = easing do lib (padrão 'out' = desacelera no fim, como o AE)
function contador(L, t, t0, t1, de, ate, o = {}) {
  const p = L.E[o.e || 'out'](L.clamp((t - t0) / (t1 - t0))), v = de + (ate - de) * p, c = o.casas ?? 0;
  return (o.prefixo || '') + v.toLocaleString('pt-BR', { minimumFractionDigits: c, maximumFractionDigits: c }) + (o.sufixo || '');
}

// ── Echo (Echo Time −1 quadro, N ecos, decaimento): rastro de cópias (V04 "rastro amarelo", V10 "fantasma colorido") ──
// fn(g, tk) desenha a camada no tempo tk; os ecos são desenhados ANTES (atrás), do mais velho ao mais novo
function eco(ctx, L, t, o, fn) {
  const n = o.n ?? 6, dt = o.dt ?? 1, dec = o.decai ?? 0.7;
  for (let i = n; i >= 1; i--) L.layer(ctx, { alpha: (o.a ?? 1) * Math.pow(dec, i), op: o.op }, g => fn(g, t - i * dt, i));
  fn(ctx, t, 0);
}

// ── Directional Blur (chicote, slam, subida do print): média de N cópias deslocadas ao longo do ângulo ─────────────────
// dist em px (comprimento total do rastro), ang em radianos (0 = horizontal). Média exata pela média móvel com alfa 1/(k+1).
function blurDirecional(ctx, L, ang, dist, fn, n = 12) {
  if (dist < 0.5) { ctx.save(); fn(ctx); ctx.restore(); return; }
  L.layer(ctx, { force: true }, g => {
    for (let k = 0; k < n; k++) {
      const u = n === 1 ? 0 : k / (n - 1) - 0.5;
      g.save(); g.globalAlpha = 1 / (k + 1); g.translate(Math.cos(ang) * dist * u, Math.sin(ang) * dist * u);
      L.layer(g, { force: true }, fn); g.restore();
    }
  });
}
// ── CC Radial Blur / Fast Blur "Fading Zoom" (punch-in, o ícone engole a tela): cópias escaladas em volta de (cx,cy) ──
function blurRadial(ctx, L, cx, cy, forca, fn, n = 14) {
  if (forca < 0.002) { ctx.save(); fn(ctx); ctx.restore(); return; }
  L.layer(ctx, { force: true }, g => {
    for (let k = 0; k < n; k++) {
      const s = 1 + forca * (n === 1 ? 0 : k / (n - 1));
      g.save(); g.globalAlpha = 1 / (k + 1); g.translate(cx, cy); g.scale(s, s); g.translate(-cx, -cy);
      L.layer(g, { force: true }, fn); g.restore();
    }
  });
}

// ── Glow / Deep Glow: a camada borrada somada por baixo (dois raios: núcleo + halo largo), depois a nítida ─────────────
function brilho(ctx, L, raio, intensidade, fn, o = {}) {
  L.layer(ctx, { blur: raio * 3, alpha: intensidade * 0.6, op: o.op || 'lighter' }, fn);
  L.layer(ctx, { blur: raio, alpha: intensidade, op: o.op || 'lighter' }, fn);
  if (!o.soBrilho) { ctx.save(); fn(ctx); ctx.restore(); }
}

// ── Channel Shift / RGB Split (franjas de aberração do V03/V09): cópias vermelha e ciano deslocadas ─────────────────
// fundo 'escuro' soma luz ('screen'); 'claro' tira luz ('multiply'). dx em px. Desenha a camada nítida por cima.
function franjas(ctx, L, dx, fn, fundo = 'escuro', a = 0.7) {
  const op = fundo === 'claro' ? 'multiply' : 'screen';
  const cores = fundo === 'claro' ? [[0, 255, 255], [255, 40, 60]] : [[255, 40, 60], [0, 190, 255]];
  [-dx, dx].forEach((d, i) => L.layer(ctx, { alpha: a, op }, g => {
    g.save(); g.translate(d, 0); fn(g); g.restore();
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = rgba(cores[i], 1); g.fillRect(0, 0, g.canvas.width, g.canvas.height); g.restore();
  }));
  ctx.save(); fn(ctx); ctx.restore();
}

// ── CC Light Sweep: faixa de brilho inclinada que atravessa a camada (só onde ela existe), em 'screen' ───────────────
// caixa = [x0,y0,x1,y1] da camada; p = 0..1 (a faixa entra pela esquerda e sai pela direita); larg = meia largura da faixa
function varredura(ctx, L, caixa, p, fn, o = {}) {
  if (p <= 0 || p >= 1) return;
  const [x0, y0, x1, y1] = caixa, larg = o.larg ?? 150, inc = o.inclinacao ?? 0.35, bx = x0 - larg * 2 + (x1 - x0 + larg * 4) * p;
  L.layer(ctx, { op: 'screen', alpha: o.a ?? 0.85 }, g => {
    fn(g);
    g.globalCompositeOperation = 'source-in';
    const G = g.createLinearGradient(bx - larg, y0 - (y1 - y0) * inc, bx + larg, y1 + (y1 - y0) * inc);
    G.addColorStop(0, 'rgba(255,255,255,0)'); G.addColorStop(0.5, rgba(o.cor || [236, 244, 255], 0.95)); G.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = G; g.fillRect(x0 - 50, y0 - 50, x1 - x0 + 100, y1 - y0 + 100);
  });
}

// ── Linear Wipe com Feather (revelação L→R com borda suave do V10) ────────────────────────────────────────────────────
// ang 0 = da esquerda para a direita; pena = largura da borda suave (px); caixa = região da camada
function wipe(ctx, L, caixa, p, fn, o = {}) {
  if (p <= 0) return;
  if (p >= 1) { ctx.save(); fn(ctx); ctx.restore(); return; }
  const [x0, y0, x1, y1] = caixa, pena = o.pena ?? 60, ang = o.ang ?? 0;
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, ux = Math.cos(ang), uy = Math.sin(ang);
  const meia = Math.abs((x1 - x0) / 2 * ux) + Math.abs((y1 - y0) / 2 * uy), pos = -meia - pena + (2 * meia + 2 * pena) * p;
  L.layer(ctx, { force: true }, g => {
    fn(g);
    g.globalCompositeOperation = 'destination-in';
    const G = g.createLinearGradient(cx + ux * (pos - pena), cy + uy * (pos - pena), cx + ux * pos, cy + uy * pos);
    G.addColorStop(0, 'rgba(0,0,0,1)'); G.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = G; g.fillRect(x0 - pena * 3 - 10, y0 - pena * 3 - 10, x1 - x0 + pena * 6 + 20, y1 - y0 + pena * 6 + 20);
  });
}

// ── Track Matte (Alpha / Alpha Inverted): conteúdo só onde a máscara existe (ou só onde NÃO existe) ──────────────────
// usos: palavra que muda de cor na borda do painel (V11), wordmark que nasce atrás do ícone (V10), texto atrás do objeto
function matte(ctx, L, fnMascara, fnConteudo, inverter = false) {
  L.layer(ctx, { force: true }, g => {
    fnConteudo(g);
    g.globalCompositeOperation = inverter ? 'destination-out' : 'destination-in';
    fnMascara(g);
  });
}

// ── Displacement em blocos / glitch (V04 "You're not" se fatia): faixas horizontais deslocadas por 2–3 quadros ───────
function fatias(ctx, L, t, caixa, fn, o = {}) {
  const [x0, y0, x1, y1] = caixa, n = o.n ?? 6, amp = o.amp ?? 30, seed = o.seed ?? 5, q = Math.floor(t / (o.passo ?? 1));
  const h = (y1 - y0) / n;
  for (let i = 0; i < n; i++) {
    const dx = (hash(seed + q, i) - 0.5) * 2 * amp * (hash(seed, i + 99) > 0.35 ? 1 : 0.15);
    ctx.save(); ctx.beginPath(); ctx.rect(x0 - amp * 2, y0 + i * h, x1 - x0 + amp * 4, h + 0.5); ctx.clip();
    ctx.translate(dx, 0); fn(ctx); ctx.restore();
  }
}

// ── Rectangle Size + Roundness (linha → pílula do V03/V10; chip que vira tela do V03) ────────────────────────────────
// a e b = { x, y, w, h, r } (r = null → pílula: h/2). Devolve o retângulo interpolado.
function morfRet(L, a, b, p) {
  const r = q => q.r ?? q.h / 2;
  return { x: L.lerp(a.x, b.x, p), y: L.lerp(a.y, b.y, p), w: L.lerp(a.w, b.w, p), h: L.lerp(a.h, b.h, p), r: L.lerp(r(a), r(b), p) };
}

// ── Ellipse Scale + Opacity + Stroke Width (anel de toque / onda do clique do V10/V11) ───────────────────────────────
function anel(ctx, L, cx, cy, p, o = {}) {
  if (p <= 0 || p >= 1) return;
  const e = L.E.out(p), r = (o.r0 ?? 20) + ((o.r1 ?? 300) - (o.r0 ?? 20)) * e;
  ctx.save(); ctx.strokeStyle = rgba(o.cor || [79, 147, 245], (o.a ?? 0.7) * (1 - p)); ctx.lineWidth = (o.lw ?? 8) * (1 - p) + 1;
  ctx.beginPath(); ctx.ellipse(cx, cy, r, r * (o.achata ?? 1), 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
}

// ── Wave Warp / borda líquida (V11: onda subindo, amplitude 40 px) ────────────────────────────────────────────────────
// preenche abaixo de uma borda senoidal que sobe; fase em radianos (anime com t)
function onda(ctx, yBorda, amp, compr, fase, cor, x0 = -20, x1 = 1100, yFundo = 1940) {
  ctx.save(); ctx.fillStyle = typeof cor === 'string' ? cor : rgba(cor, 1); ctx.beginPath(); ctx.moveTo(x0, yFundo);
  for (let x = x0; x <= x1; x += 8) ctx.lineTo(x, yBorda + amp * Math.sin(x / compr * 6.283 + fase));
  ctx.lineTo(x1, yFundo); ctx.closePath(); ctx.fill(); ctx.restore();
}

// ── Particular / CC Particle World simplificado (números e notas caindo com gravidade do V11; chuva do OM-R000) ───────
// devolve o estado das n partículas no quadro t: { x, y, rot, s, vida }. Tudo da semente: igual em todo worker.
function particulas(seed, n, t, o = {}) {
  const R = rnd(seed), g = o.g ?? 0.9, out = [];
  for (let i = 0; i < n; i++) {
    const t0 = (o.t0 ?? 0) + R() * (o.janela ?? 20), x0 = (o.x0 ?? 0) + R() * (o.larg ?? 1080), y0 = (o.y0 ?? -200) - R() * (o.alt ?? 300);
    const vx = (R() - 0.5) * (o.vx ?? 6), vy = (o.vy ?? 18) + R() * (o.vyVar ?? 10), r0 = (R() - 0.5) * 2, vr = (R() - 0.5) * (o.vr ?? 0.12), s = (o.s0 ?? 0.6) + R() * (o.sVar ?? 0.6);
    const u = t - t0; if (u < 0) continue;
    out.push({ i, x: x0 + vx * u, y: y0 + vy * u + 0.5 * g * u * u, rot: r0 + vr * u, s, vida: u });
  }
  return out;
}

// ── Null + Parent com rotação (ícones orbitando do V11, ≈ 30°/s) ──────────────────────────────────────────────────────
function orbita(cx, cy, rx, ry, n, t, grausPorSeg = 30, fase = 0, fps = 30) {
  return Array.from({ length: n }, (_, i) => { const a = fase + i * 2 * Math.PI / n + t * grausPorSeg / fps * Math.PI / 180; return { x: cx + rx * Math.cos(a), y: cy + ry * Math.sin(a), a, frente: Math.sin(a) > 0 }; });
}

// ── Solid de 1–2 quadros (flash branco do V11 a 14,60 s; "dip to paper" do V14) ───────────────────────────────────────
function flash(ctx, a, cor = [255, 255, 255]) {
  if (a <= 0.002) return;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = Math.min(1, a); ctx.fillStyle = rgba(cor, 1); ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore();
}

// ── Exposure / Levels animado (mergulho de luminância do V09: branco → preto passando por cinzas) ─────────────────────
// mistura em luz linear (o AE em 32 bits linear): evita o "cinza sujo" do meio do caminho em sRGB
function misturaLinear(c0, c1, p) {
  const lin = v => Math.pow(v / 255, 2.2), srgb = v => Math.round(255 * Math.pow(Math.max(0, v), 1 / 2.2));
  return c0.map((v, i) => srgb(lin(v) + (lin(c1[i]) - lin(v)) * p));
}

module.exports = {
  rnd, hash, wiggle, trim, ponto, arco, rabisco, digitar, cursorTexto, embaralhar, contador, eco, blurDirecional, blurRadial,
  brilho, franjas, varredura, wipe, matte, fatias, morfRet, anel, onda, particulas, orbita, flash, misturaLinear,
};
