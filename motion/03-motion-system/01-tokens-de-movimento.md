# 🌀 Tokens de Movimento

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta
> **Para que serve:** Traduzir as regras de movimento do prompt base em valores exatos (tokens) que todo Reel, carrossel animado e launch film da OpenMind usa — sem achismo.
> **Depende de:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · **Alimenta:** [Texto Cinético](02-texto-cinetico-e-legendas.md) · [Transições](03-transicoes.md) · [Interações](04-interacoes-e-ui-viva.md) · [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [Scorecard](../08-qualidade/01-scorecard.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)

---

## 1. As 6 leis do movimento ÓRBITA

| # | Lei | Na prática | Fonte |
|---|---|---|---|
| 1 | **Mola, nunca linear** | Tudo que começa e termina usa mola amortecida ou ease-out-expo. | P1, P4 |
| 2 | **Nada simplesmente desliza** | Proibido o "sobe e aparece" genérico: toda entrada tem física (overshoot, blur, giro, queda). | P1, P4, P5 |
| 3 | **Nada está morto** | Depois de pousar, todo objeto deriva; a câmera sempre empurra ou orbita; glows respiram; o grain é animado. | P1 |
| 4 | **Sempre algo se movendo, nada frenético** | Movimento contínuo e calmo. Agitação gratuita é proibida. | P2, P3 |
| 5 | **Tudo aterrissa cedo** | Nos Reels, o elemento principal pousa nos primeiros 0,2–0,6 s do shot; os detalhes vêm escalonados depois. | P5 |
| 6 | **Determinístico** | Cada frame é função pura do tempo `t` (`window.SCENE.frame(t)`), a 30 fps. Qualquer frame renderiza sozinho, sempre igual. | P1, P5 |

---

## 2. A mola oficial (fórmula exata do P1)

```text
x(t) = 1 - e^(-z*w*t) * (cos(wd*t) + (z*w/wd) * sin(wd*t))

w  = 2π·f          (f = frequência em Hz)
wd = w·√(1 − z²)   (z = amortecimento ζ, sempre < 1)
```

```js
// Mola amortecida em forma fechada (P1): vai de 0 a 1 com overshoot.
export function spring(t, f = 2.3, z = 0.45) {
  if (t <= 0) return 0;
  const w = 2 * Math.PI * f;
  const wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t));
}
// Leva qualquer propriedade de a até b, começando em t0
export const springTo = (t, t0, a, b, f, z) => a + (b - a) * spring(t - t0, f, z);
```

### Como cada preset se comporta (calculado pela fórmula)

| Preset | f · ζ | Overshoot | Pico em | Assenta (±2%) em ≈ |
|---|---|---|---|---|
| `spring.ui` padrão | 2,3 Hz · 0,45 | 20,5% | 0,24 s | 0,62 s |
| `spring.ui` mais elástico | 2,0 Hz · 0,38 | 27,5% | 0,27 s | 0,84 s |
| `spring.ui` mais seco | 2,6 Hz · 0,50 | 16,3% | 0,22 s | 0,49 s |
| `spring.heavy` padrão | 1,0 Hz · 0,65 | 6,8% | 0,66 s | 0,98 s |
| `spring.heavy` mais solto | 0,9 Hz · 0,55 | 12,6% | 0,67 s | 1,29 s |
| `spring.heavy` mais firme | 1,2 Hz · 0,80 | 1,5% | 0,69 s | 0,66 s |

> **Leitura rápida:** a UI "pula" (16–28% de overshoot e assenta em ~0,5–0,8 s). Objetos pesados "pousam" (1,5–13% e assentam em ~0,7–1,3 s).
> Fórmulas: overshoot = e^(−ζπ/√(1−ζ²)) · pico = π/wd · assentamento ≈ 4/(ζ·w).

---

## 3. Tabela de tokens

| Grupo | Token | Valor | Uso | Fonte |
|---|---|---|---|---|
| Mola | `spring.heavy` | f 0,9–1,2 Hz · ζ 0,55–0,8 · **padrão 1,0 Hz / 0,65** [VALIDAR] | Objetos pesados: orbe, devices, moedas, objetos-metáfora pousando | P1 |
| Mola | `spring.ui` | f 2,0–2,6 Hz · ζ 0,38–0,5 (overshoot visível) · **padrão 2,3 Hz / 0,45** [VALIDAR] | Chips, botões, toasts, ícones, check | P1 |
| Pop-in | `pop.scaleFrom` | 0,3–0,6 → 1, com o overshoot da mola | Entrada de widget, chip ou objeto | P1 |
| Pop-in | `pop.opacityIn` | 0 → 1 em 0,2 s | idem | P1 |
| Pop-in | `pop.blurFrom` | 10 px → 0 | idem | P1 |
| Pop-in | `pop.settle` | pequena rotação ou deslocamento que assenta. Sugestão: 2–4° ou 6–12 px [VALIDAR] | idem | P1 (valor ÓRBITA) |
| Texto | `text.split` | por palavra ou por caractere; títulos letra a letra, frases palavra a palavra | Todo texto animado | P1, P3 |
| Texto | `text.rise` | 0,4–0,6 em | Entrada de texto | P1 |
| Texto | `text.blurFrom` | 8–22 px → 0 | Entrada de texto | P1 |
| Texto | `text.ease` | ease-out-expo, ~0,9 s | Entrada de texto | P1 |
| Texto | `text.stagger` | 30–90 ms. Sugestão: 30–50 ms por letra, 60–90 ms por palavra [VALIDAR] | Escalonamento | P1 |
| Texto | `text.exit` | o reverso da entrada, com blur | Saída de texto | P1 |
| Legenda | `caption.word` | blur → nítido, sobe 16 px, mini pop | Legendas palavra a palavra | P5 |
| Ritmo | `entrance.dur` | 0,3–0,9 s | Toda entrada | P4 |
| Ritmo | `shot.landing` | o principal pousa em 0,2–0,6 s; os secundários (chips, brilhos, sheen) vêm escalonados depois | Reels | P5 |
| Ritmo | `shot.reel` | 2–3 s (P4) · ~2,4–2,6 s (P5) | Duração de shot de Reel | P4, P5 |
| Ritmo | `scene.launch` | 5–6,5 s | Duração de cena de launch film | P1 |
| Ritmo | `cut.zoomBlur` | ~0,2 s + streak anamórfico na cor da marca | Corte padrão de Reel | P4, P5 |
| Ritmo | `fps` | 30 | Tudo | P1–P5 |
| UI | `ui.countUp` | contadores sobem quando algo acontece. Sugestão: 0,6–1,2 s em ease-out-expo [VALIDAR] | Números, métricas, chips | P1, P3 |
| 3D | `mblur.shutter` | obturador de 180°; várias amostras por frame, tirando a média | Motion blur real | P1 |
| 3D | `mblur.samples` | 1 passada quando lento, até 6–7 quando rápido (escolhido pela velocidade na tela) | idem | P1 |
| Vida | `idle.drift` | soma de senos lentos. Sugestão: 3 senos de 0,08–0,4 Hz, 4–12 px e 1–3° [VALIDAR] | Todo objeto depois de pousar | P1 (valor ÓRBITA) |
| Vida | `idle.glow` | glow que "respira". Sugestão: ciclo de 3–5 s, ±10–15% de intensidade [VALIDAR] | Orbe, estrela, chips ativos | P1 (valor ÓRBITA) |
| Vida | `idle.grain` | grain animado: deslocar a textura a cada frame | Tudo | P1 |
| Vida | `idle.marquee` | tipografia gigante de fundo rolando em marquee lento | Launch film, fundos | P1 |
| Câmera | `camera.drift` | push-in ou órbita lenta, sempre. Sugestão: +2–4% de escala por shot [VALIDAR] | Todo shot | P1–P5 |

---

## 4. Snippets prontos

```js
// ===== Helpers ÓRBITA (cole no topo de cada cena) =====
export const clamp01 = x => Math.min(1, Math.max(0, x));
export const prog = (t, t0, dur) => clamp01((t - t0) / dur);          // 0→1 dentro do intervalo
export const easeOutExpo = x => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x));
export const easeInOutCubic = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);

// Idle drift: soma de senos lentos com frequências "quebradas" (sem loop perceptível)
export const drift = (t, seed = 0, amp = 8) => amp * (
  0.6 * Math.sin(2 * Math.PI * 0.11 * t + seed) +
  0.3 * Math.sin(2 * Math.PI * 0.23 * t + seed * 1.7) +
  0.1 * Math.sin(2 * Math.PI * 0.37 * t + seed * 2.3));

// PRNG com semente: partículas e poeira idênticas a cada render (nunca Math.random puro)
export function mulberry32(a) {
  return function () {
    let t = (a += 0x6D2B79F5);
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
```

```js
// Pop-in de chip (P1): escala 0,45→1 com spring.ui, opacidade em 0,2 s, blur 10→0, rotação que assenta
function popIn(t, t0) {
  const s = springTo(t, t0, 0.45, 1, 2.3, 0.45);
  const o = prog(t, t0, 0.2);
  const b = 10 * (1 - easeOutExpo(prog(t, t0, 0.35)));   // duração do blur: [VALIDAR]
  const r = 3 * (1 - spring(t - t0, 2.3, 0.45));          // 3° → 0 com a mesma mola
  return { transform: `scale(${s}) rotate(${r}deg)`, opacity: o, filter: `blur(${b}px)` };
}

// Palavra i de um título (P1): sobe 0,5 em, blur 14 px→0, ease-out-expo 0,9 s, stagger 60 ms
function wordIn(t, t0, i, emPx) {
  const p = easeOutExpo(prog(t, t0 + i * 0.06, 0.9));
  return {
    transform: `translateY(${(1 - p) * 0.5 * emPx}px)`,
    filter: `blur(${(1 - p) * 14}px)`,
    opacity: clamp01(p * 1.6),
  };
}
```

```js
// Contrato de cena (P1/P5): o renderizador chama frame(t) para cada t = n / 30
window.SCENE = {
  duration: 2.5,
  frame(t) { /* define TODOS os estilos e transforms 3D só a partir de t */ },
};
// Footage: frame de origem = Math.round(t * source_fps)   (P5)
```

---

## 5. Proibido

- ❌ Tween linear em qualquer movimento com começo e fim. *Exceção:* movimentos contínuos sem começo nem fim visível (marquee, deslocamento do grain, rotação idle) podem ter velocidade constante.
- ❌ "Sobe e aparece" genérico (P4: *never a generic "slide up and fade"*).
- ❌ Crossfade simples entre shots sem relação (P1) → ver [Transições](03-transicoes.md).
- ❌ Frame vazio esperando algo entrar (P5: *nothing waits on an empty frame*).
- ❌ Objeto parado depois de pousar, sem idle.
- ❌ O mesmo movimento de texto duas vezes seguidas (P5) → ver [Texto Cinético](02-texto-cinetico-e-legendas.md).
- ❌ Movimento frenético ou "ocupado" (P2, P3).
- ❌ Tempo de relógio real no render (`setTimeout`, `requestAnimationFrame`, `Date.now()`) ou `Math.random()` sem semente.

---

## 6. Calibração (antes do primeiro Reel)

Claude renderiza um **quadro de tokens** de ~3 s: o orbe pousando com `spring.heavy`, 3 chips entrando com as três variações de `spring.ui` (2,0/0,38 · 2,3/0,45 · 2,6/0,50) e um título com os tokens `text.*`. Você escolhe a sensação; os padrões aprovados passam a 🟢 aqui e no [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md). [VALIDAR]

| Token | Valor aprovado | Data | Quem aprovou |
|---|---|---|---|
| `spring.heavy` | [PREENCHER: após o teste] | | |
| `spring.ui` | [PREENCHER: após o teste] | | |
| `idle.drift` | [PREENCHER: após o teste] | | |
| `camera.drift` | [PREENCHER: após o teste] | | |

Registre a decisão em [Decisões & Changelog](../00-comando/05-decisoes-e-changelog.md).

---
### ✅ Critério de pronto
- [ ] Padrões de `spring.heavy` e `spring.ui` aprovados depois do quadro de tokens renderizado
- [ ] Valores sugeridos (`pop.settle`, `idle.*`, `camera.drift`, `ui.countUp`) validados ou ajustados
- [ ] Snippets testados num render real em [Produções](../13-producoes/README.md)
- [ ] [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) referencia estes tokens
- [ ] Nenhum valor contradiz o prompt base
