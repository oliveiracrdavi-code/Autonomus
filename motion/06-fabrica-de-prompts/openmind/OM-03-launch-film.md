# ⚙️ OM-03 · Launch Film OpenMind (16:9 + cortes 9:16 e 4:5)

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** produzir o filme de lançamento "de um milhão" da OpenMind — 4K 16:9 para site, YouTube e apresentações — e derivar dele os cortes verticais para Reels, Stories e anúncios.
> **Depende de:** [OM-00 · Camada de Marca](OM-00-camada-de-marca.md), [OM-06 · Estilo Mestre](OM-06-camada-estilo-mestre.md), [P3](../base/P3-saas-launch-preencher.md), [P1](../base/P1-launch-film-1m.md), [Empresa & Oferta](../../01-fundacao/01-empresa-e-oferta.md) · **Alimenta:** [OM-04 · Sound Design](OM-04-sound-design.md), [OM-05 · Carrossel & Stills](OM-05-carrossel-e-stills.md), [Funil Reel → Venda](../../10-vendas/01-funil-reel-para-venda.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

## 🎯 Quando usar / quando não usar

| ✅ Use quando | ❌ Não use quando |
|---|---|
| Lançamento da OpenMind, de um produto ou de uma feature grande | Conteúdo do dia a dia → [OM-01](OM-01-reel-talking-head.md) / [OM-02](OM-02-reel-full-3d.md) |
| Precisa de uma peça-âncora para site, página de vendas, YouTube, evento ou anúncio | Ainda não existem 3 features/benefícios claros e comprováveis (preencha antes a [Empresa & Oferta](../../01-fundacao/01-empresa-e-oferta.md)) |
| Vale investir mais tempo de render (filme de ~30–43 s em 4K) | O prazo é de horas, não de dias |

## 🚀 Como usar em 3 passos

1. **Preencha a ficha "FILL THIS IN — versão OpenMind"** abaixo (os campos de marca já vêm pré-preenchidos).
2. **No Claude Code deste repositório**, diga: *"Leia OM-00 + OM-06 + base P3 e P1 + OM-03 e execute para a produção OM-L00X"*.
3. **Aprove os portões:** Gate 1 (style bible + história de 6 cenas) e **Gate 2 (6 key frames 4K + contact sheet — parada obrigatória)**. Os cortes 9:16 e 4:5 só começam depois do master aprovado.

## 📝 Ficha de entrada — "FILL THIS IN" versão OpenMind (fonte: [P3](../base/P3-saas-launch-preencher.md))

```text
=== FILL THIS IN — OPENMIND ===
PRODUCT NAME: OpenMind [PREENCHER: ou o nome do produto específico que será lançado]
ONE-LINE DESCRIPTION: [PREENCHER: o que faz, em uma linha]
BRAND COLOUR: azul OpenMind om.glow #4F93F5 como acento luminoso; quase todo o resto neutro [VALIDAR]
BACKGROUND: dark — navy profundo / quase preto (om.void #05080F → om.navy #0A1A33)
HERO SYMBOL: orbe OpenMind — esfera de vidro azul com estrela de 4 pontas brilhante dentro e anel orbital de vidro inclinado (logo oficial como referência de forma; nunca re-letrar o wordmark)
HERO ENVIRONMENT: horizonte planetário de vidro escuro, textura fina e regular de pontos, borda azul luminosa [VALIDAR]
THREE FEATURES, cada uma com um objeto 3D:
  1. [PREENCHER: feature] → [PREENCHER: objeto, ou "você escolhe" no Universo 3D]
  2. [PREENCHER: feature] → [PREENCHER: objeto]
  3. [PREENCHER: feature] → [PREENCHER: objeto]
TAGLINE: [PREENCHER]
CALL TO ACTION + WEBSITE: [PREENCHER: ex. "Comece agora" + site]
UI ICONS: combinar com as features
DURAÇÃO: [PREENCHER: ~30 s (P1) ou ~43 s (P3)]
===================
```

| Campo | Quem responde |
|---|---|
| Produto, descrição, features, provas | [Empresa & Oferta](../../01-fundacao/01-empresa-e-oferta.md) |
| Objetos 3D das features | [Universo 3D](../../02-marca-visual/02-universo-3d.md) |
| Tagline e tom | [Posicionamento & Voz](../../01-fundacao/03-posicionamento-e-voz.md) |
| Cor, fundo, tipografia, logo | [Brand Bible](../../02-marca-visual/01-brand-bible.md) |
| CTA e site | [CTAs, DM & Atribuição](../../10-vendas/02-ctas-dm-e-atribuicao.md) |

### Entregas e cortes

| Entrega | Resolução | Como | Uso |
|---|---|---|---|
| Master 16:9 | 3840×2160 · 30 fps | Render nativo (CSS 1920×1080 × deviceScaleFactor 2) | Site, YouTube, apresentações, eventos |
| Preview | 1920×1080 | Downscale do master | Revisão e aprovação |
| Corte 9:16 | 2160×3840 (+ 1080×1920) | Recompor cada cena na vertical e **re-renderizar** (CSS 1080×1920 × 2) — nunca crop cego do 16:9 | Reels, Stories |
| Teaser 4:5 | 1080×1350 | 8–15 s com a melhor cena + CTA [VALIDAR] | Feed, anúncios |
| Stills | 4K | Os 6 key frames aprovados | [OM-05](OM-05-carrossel-e-stills.md), página de vendas |

## 📋 PROMPT — copie

```text
Aplique a CAMADA DE MARCA OpenMind (motion/06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) e a CAMADA DE ESTILO MESTRE (motion/06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md: densidade, ritmo, tipografia cinética e o Padrão "nada simples") e siga o prompt base P3 (motion/06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) com a ficha abaixo, usando a linguagem de movimento, a abordagem técnica e o controle de qualidade do P1 (motion/06-fabrica-de-prompts/base/P1-launch-film-1m.md), com estas adaptações:

[cole a ficha "FILL THIS IN — OPENMIND" preenchida]

1. MARCA REAL. A marca é a OpenMind: ignore o "auto"/marca fictícia do P1. A marca 3D recorrente em todas as cenas É o orbe OpenMind (orbe de vidro + estrela de 4 pontas + anel orbital); não crie outra logo. No outro, use o arquivo oficial da logo — nunca redesenhe nem re-letre o wordmark OPENMIND.
2. REFERÊNCIAS. Estude as 10 imagens de motion/assets/referencias-prompt-base/ (as mais próximas da paleta são P3-ref-a e P3-ref-b) e a logo oficial. Escreva a style bible curta (paletas em hex, luz, materiais, câmera, tipografia, composição, o que faz cada referência parecer cara). Invente toda a UI e o conteúdo; nunca copie texto, logos ou personagens das referências.
3. FORMATO. 16:9, 3840×2160, 30 fps (CSS 1920×1080 com deviceScaleFactor 2), duração da ficha, 6 cenas de 5–6,5 s.
4. HISTÓRIA. Despertar (partículas correm para dentro → o orbe monta peça por peça, cada peça com pop de mola → flash com shockwave → linha neon se desenha → anéis orbitais encaixam com mola → alguns números contam → a câmera entra no orbe) → Hero (o ambiente sobe e segue em movimento suave; o nome monta letra a letra saindo do blur; arcos de luz entre pontos do ambiente; chips de features entram e flutuam; o cursor clica o botão principal) → 3 features (cada objeto entra com física real e mantém idle; uma interação de cursor ou toque prova a feature; 1 detalhe-assinatura inventado por cena) → Outro (o ambiente sobe como horizonte, o orbe nasce acima dele como um sol, a logo oficial se revela por máscara com borda brilhante e a estrela de 4 pontas acende por último no lugar do "ponto que quica", os botões entram, o cursor clica o CTA, tudo vai para o preto).
5. LINGUAGEM DE MOVIMENTO DO P1, com os números exatos: molas pela fórmula fechada x(t) = 1 - e^(-z*w*t) * (cos(wd*t) + (z*w/wd) * sin(wd*t)); objetos pesados f 0.9-1.2 Hz, damping 0.55-0.8; pops de UI f 2.0-2.6 Hz, damping 0.38-0.5 (overshoot visível); pop-in com escala de 0.3-0.6, opacidade em 0.2 s, blur de 10 px a 0 e uma pequena rotação/offset de assentamento; texto dividido em palavras ou caracteres, cada um subindo 0.4-0.6 em, saindo do blur de 8-22 px, ease-out-expo ~0.9 s, stagger 30-90 ms, saídas reversas com blur; notificações caem com mola, ícone pula uma batida depois, linhas em cascata, aparelho com micro-vibração; pelo menos um toque simulado por cena (círculo translúcido, pressão com squish, anel de ondulação, UI responde); UI viva (contadores, barras com brilho correndo, waveforms, timers); nada morto (idle drift por soma de senos lentos, push/órbita de câmera, tipo de fundo em marquee, glows respirando, grain animado deslocado a cada frame); motion blur real com obturador de 180°, de 1 passe (lento) até 6-7 (rápido).
6. TRANSIÇÕES. Match cuts desenhados, nunca crossfade entre planos sem relação. Prioridade OpenMind: iris reveal pelo furo do anel orbital voando através da câmera ("Passagem pelo Anel", ver motion/03-motion-system/03-transicoes.md); push para dentro de uma tela cujo painel casa com o fundo da cena seguinte; whip pan com blur direcional horizontal no pico do corte; toque cuja ondulação inunda para o preto; bloom para o branco no final. Streak de luz em om.glow feito de gradientes elípticos; nada de filtro CSS brightness.
7. UI E TEXTO EM PT-BR. Toda micro-copy de UI em português do Brasil, crível, sem lorem ipsum; números no padrão brasileiro. Números de UI são ilustrativos: nunca prometa resultados como fato da OpenMind (nada de "aumenta suas vendas em 300%") sem prova registrada na Empresa & Oferta.
8. TÉCNICA DO P1. Cada cena é uma página HTML com window.SCENE.frame(t), servida por HTTP local (file:// quebra texturas WebGL); rasterizador WebGL2 de triângulos (não raymarcher) para animar; ambiente de estúdio analítico (gradiente céu/chão + 2-3 softboxes: key, strip fill, rim), Fresnel, clear-coat, iridescência por paleta cosseno, vidro com refração para o fundo analítico + bordas brilhantes, 4x MSAA; um programa por material; sombras de contato com gradiente radial.
9. QC E MONTAGEM DO P1. Antes do render cheio: cada cena a 1/4 da resolução a cada ~0,4 s em contact sheets; crops em resolução cheia; frames JPEG (PNG com alpha só onde a transição precisa); montagem em uma passada (transições compostas em numpy/OpenCV, frames crus por pipe para ffmpeg libx264, -preset medium, -crf 15, yuv420p, +faststart, 30 fps); nome temporário + rename; ffprobe e frames em volta de cada transição.
10. CORTES PARA INSTAGRAM (depois do master aprovado). 9:16: recomponha cada cena para 1080×1920 CSS × 2 e re-renderize (nunca crop cego), respeitando as zonas seguras do Reel (topo 250 px, base 420 px, esquerda 60 px, direita 140 px) e com o gancho visível em ≤ 0,6 s. 4:5: teaser de 8-15 s em 1080×1350 com a melhor cena + CTA. [VALIDAR]

ENTREGAS:
- Gate 1: style bible + história de 6 cenas → aguarde aprovação.
- Gate 2: 6 key frames 3840×2160 (um por cena, no momento com mais coisa na tela) + contact sheet rotulado com uma linha por cena → PARE e aguarde aprovação. Se não der para atingir a qualidade, diga quais assets externos ajudariam.
- Final: master 3840×2160 30 fps + preview 1080p + resumo batida a batida do movimento e das transições; depois, corte 9:16 (2160×3840 + 1080×1920) e teaser 4:5.
- Diga logo no início quanto tempo o render deve levar. Mensagens curtas: mostre resultados, não processo.
```

## 🧳 Versão autocontida (fora do repositório)

1. Cole o bloco de prompt do [OM-00 · Camada de Marca](OM-00-camada-de-marca.md).
   - Logo depois, o bloco da [OM-06 · Camada de Estilo Mestre](OM-06-camada-estilo-mestre.md).
2. Cole o texto original do [P3](../base/P3-saas-launch-preencher.md) **com a ficha OpenMind preenchida no lugar do bloco "FILL THIS IN"**.
3. Cole o texto original do [P1](../base/P1-launch-film-1m.md) a partir de "=== PHASE 3: ANIMATE" (linguagem de movimento, técnica e QC).
4. Cole o bloco acima, trocando caminhos `motion/...` por "as regras coladas acima"; anexe a logo oficial e as referências P3-ref-a/b da [Galeria](../../12-referencias/01-galeria-prompt-base.md).

## 🔎 Checklist pós-render

Rode o [Checklist de QC](../../08-qualidade/02-checklist-qc.md) e o [Scorecard](../../08-qualidade/01-scorecard.md). Pontos específicos:

- [ ] Nenhum elemento "simplesmente desliza": tudo entra com mola, física ou match cut
- [ ] Pelo menos um toque simulado por cena e a UI responde de forma visível
- [ ] Logo oficial intacta no outro (sem re-letramento, sem distorção)
- [ ] Nenhuma transição é crossfade entre planos sem relação
- [ ] Corte 9:16 recomposto (não cortado) e com o gancho em ≤ 0,6 s
- [ ] ffprobe do master: 3840×2160, 30 fps, duração e contagem de frames corretas

## 🗂️ Histórico de versões

| Versão | Data | Mudança | Autor |
|---|---|---|---|
| v1 | 2026-12-19 | Criação: ficha do P3 pré-preenchida para a OpenMind + linguagem e técnica do P1 + cortes 9:16/4:5 | Claude |

---
### ✅ Critério de pronto
- [ ] Ficha "FILL THIS IN — OPENMIND" preenchida com produto, 3 features e provas reais
- [ ] Cor de acento e ambiente-herói validados ([Brand Bible](../../02-marca-visual/01-brand-bible.md), [Universo 3D](../../02-marca-visual/02-universo-3d.md))
- [ ] Gate 2 aprovado com os 6 key frames 4K
- [ ] Master + corte 9:16 + teaser 4:5 entregues e registrados na ficha da produção OM-L___
