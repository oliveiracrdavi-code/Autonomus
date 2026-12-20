# 🌀 Texto Cinético & Legendas

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta
> **Para que serve:** O vocabulário oficial de animação de texto e as regras de legenda da OpenMind — para que toda palavra na tela pareça cara e seja lida no celular em meio segundo.
> **Depende de:** [Tokens de Movimento](01-tokens-de-movimento.md) · [Brand Bible](../02-marca-visual/01-brand-bible.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md) · [OM-01](../06-fabrica-de-prompts/openmind/OM-01-reel-talking-head.md) · [OM-02](../06-fabrica-de-prompts/openmind/OM-02-reel-full-3d.md) · [Checklist QC](../08-qualidade/02-checklist-qc.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)

---

## 1. Regras de ouro

1. **A palavra gigante é lida na hora, no tamanho de celular.** Se não for, corte palavras (P5).
2. **Cada palavra gigante ganha um movimento-assinatura diferente por shot** (P4), e **nunca o mesmo movimento duas vezes seguidas** (P5).
3. **O texto sobe saindo do blur, escalonado:** letra a letra em títulos, palavra a palavra em frases (P3).
4. **Uma ideia por shot. Sem parágrafos** (P2–P5).
5. **Texto atrás da pessoa continua legível:** a cabeça cobre só parte de uma letra (P4). No gancho, a cabeça sobrepõe a base das letras (P5).
6. **Depois que pousa, brilha:** um sheen varre a palavra (P4, P5).
7. **Saídas curtas, no reverso e com blur** (P1, P5).

---

## 2. Vocabulário oficial

| ID | Movimento | Como é | Parâmetros | Quando usar | Fonte |
|---|---|---|---|---|---|
| T01 | Subida mascarada por caractere | Cada letra nasce da linha de base dentro de uma máscara, com skew + blur + scale-Y | stagger 30–90 ms · ease-out-expo ~0,9 s · blur 8–22 px | Palavra gigante "elegante", títulos | P5, P1 |
| T02 | Letter slam / impact slam | As letras batem na tela vindo de grandes: escala 1,7 → 1, com motion blur e um squash de impacto mínimo | `spring.ui`; flash ou shockwave opcional no impacto | Gancho, palavra de impacto | P5, P4 |
| T03 | Odômetro | Os dígitos giram com motion blur e assentam | sugestão 0,6–1,0 s, o último dígito para por último [VALIDAR] | Números, dados, preços, prazos | P4, P5 |
| T04 | Contorno que se desenha → preenche | Um contorno SVG se desenha (stroke draw-on) e depois enche | — | Linha 1 do punch-in; palavras-manifesto | P5, P4 |
| T05 | Wipe com borda brilhante | Um clip-path revela a palavra com uma borda de luz na frente | borda em `om.glow` | Linha 2 do punch-in; palavra-chave | P5, P4 |
| T06 | Flip-up em cascata | As letras viram para cima, uma após a outra | — | Títulos de série ("REGRA 01") | P4 |
| T07 | Kicker serifado | Uma linha pequena em serif itálico sobe com skew e blur | Instrument Serif Italic [VALIDAR] | Acima da palavra gigante | P5 |
| T08 | Label que aperta | Um rótulo pequeno em caixa-alta reduz o letter-spacing enquanto aparece | tracking de +30% → +20% [VALIDAR] | "HÁBITO 01", "03 — BUSCA" | P4 |
| T09 | Sheen | Uma faixa de luz varre a palavra depois que ela pousa | 1× por palavra | Toda palavra gigante | P4, P5 |
| T10 | Glide do blur | O texto sobe 0,4–0,6 em, com blur de 8–22 px → 0 | ease-out-expo ~0,9 s · stagger 30–90 ms | Títulos de cena (launch film, full 3D) | P1, P2, P3 |
| T11 | Saída | O reverso da entrada, com blur | curta: 0,2–0,3 s [VALIDAR] | Toda saída | P1, P5 |

### Rotação sem repetir — *Exemplo* para os 6 shots do [OM-01](../06-fabrica-de-prompts/openmind/OM-01-reel-talking-head.md)

| Shot | Tipo | Texto principal | Secundário |
|---|---|---|---|
| 1 | Gancho falando | T02 slam ou T03 odômetro | T07 kicker |
| 2 | 3D completo | T01 subida mascarada | T09 sheen |
| 3 | Falando + órbita | T08 label | chip com check (ver [Interações](04-interacoes-e-ui-viva.md)) |
| 4 | 3D físico | T06 flip-up | T09 sheen |
| 5 | Punch-in | T04 contorno (linha 1) | T05 wipe (linha 2) |
| 6 | CTA 3D | T02 slam | botão "Seguir" → "Seguindo ✓" |

---

## 3. Hierarquia tipográfica 9:16 (CSS 1080×1920, render 2×) [VALIDAR]

| Nível | Fonte | Tamanho (px CSS) | Estilo | Tracking | Cor |
|---|---|---|---|---|---|
| Palavra gigante — modo Premium | Inter Tight | 170–280 | Black / ExtraBold | −2% a −4% | gradiente prata #FFFFFF → #B8C7DD |
| Palavra gigante — modo Impacto | Anton | 220–360 | caixa-alta condensada | 0 a −1% | gradiente vertical branco → `om.ice` |
| Título de cena | Inter Tight | 72–110 | Bold | −2% | prata + palavra-chave em `om.glow` |
| Kicker serif | Instrument Serif | 44–60 | Italic | 0 | branco; palavra-chave em `om.glow` |
| Label caixa-alta | Inter | 26–32 | SemiBold, CAIXA-ALTA | +20% a +30% | `om.glow` |
| Legenda | Inter | 44–52 | Bold | 0 | `om.white` + sombra |
| Chip | Inter | 28–34 | SemiBold | 0 | `om.white` sobre vidro |

**Regras de espaço**
- A largura útil para texto crítico é de **880 px** (x de 60 a 940, fora das zonas de interface do app). Ver [Specs](../07-producao/02-specs-instagram-e-render.md).
- A palavra gigante ideal tem até 10–12 caracteres por linha [VALIDAR].
- Sangrar a borda do quadro só como efeito, e só se a leitura não depender da parte cortada.

---

## 4. Legendas (captions)

Regras do P4 e do P5. Toda legenda tem que passar em tudo:

- [ ] **UMA linha**, branca, bold, com sombra projetada **nítida e curta** — sem caixa cinza, sem mancha borrada.
- [ ] **Mesma posição em todos os shots**, acima da zona de interface do app (base de 420 px livre). Sugestão: linha de base em y ≈ 1440–1480 px [VALIDAR].
- [ ] Sempre sobre área escura e baixa; **nunca sobre rosto ou mãos**.
- [ ] Revelação **palavra a palavra**, sincronizada com os timestamps por palavra da transcrição: blur → nítido, sobe 16 px, mini pop.
- [ ] **1 palavra destacada** por legenda (`om.glow` ou peso maior).
- [ ] Bate 100% com o áudio.
- [ ] No máximo ~32–38 caracteres por legenda [VALIDAR]. Quebrar em pausas e frases, nunca no meio de uma expressão.

```css
.caption {
  font: 700 48px/1.1 "Inter", sans-serif;
  color: #F4F8FF;                                 /* om.white */
  text-shadow: 0 2px 2px rgba(5, 8, 15, 0.65);    /* sombra nítida e curta [VALIDAR] */
  white-space: nowrap;                            /* UMA linha, sempre */
}
.caption .hl { color: #4F93F5; }                  /* palavra destacada (om.glow) */
```

---

## 5. Português do Brasil na tela

- **Palavras em PT são ~20–30% mais longas que em inglês.** Reserve largura e escolha a palavra mais curta que diz o mesmo (*Exemplo:* "VENDA" em vez de "COMERCIALIZAÇÃO").
- **Acentos e cedilha** (á à â ã é ê í ó ô õ ú ç, e em caixa-alta Á Ã Ç É Ê Ó Õ Ú): confira a cobertura de glifos de cada fonte [VERIFICAR por fonte]. Acento em caixa-alta aumenta a altura e a cedilha desce: deixe margem extra em cima e embaixo.
- **Números no formato brasileiro:** 1.234 · R$ 1.234,56 · 87% · 2,5×. Nunca 1,234 ou $1,234.56.
- **No odômetro, só os dígitos giram.** "R$", a vírgula e o "%" ficam fixos.
- **Sem hifenização automática.** Nunca quebrar palavra.
- **Revisão ortográfica obrigatória.** Erro de português está na [kill list](../08-qualidade/02-checklist-qc.md).

---

## 6. Armadilhas técnicas

| Problema | Causa | Solução | Fonte |
|---|---|---|---|
| Texto com gradiente vira uma caixa sólida | Ao dividir em letras, o `background-clip: text` se perde | Aplicar o gradiente em cada letra (ou desenhar a palavra em canvas) e conferir frame a frame | P5 |
| Elemento some no meio da animação | O helper de split destruiu filhos que ainda eram referenciados | Usar um split que preserva os nós filhos | P1 |
| A cor do destaque muda na transição | Filtro CSS `brightness` | Nunca usar `brightness` em transições | P3 |
| Palavra ilegível no celular | Longa ou fina demais | Cortar palavras e aumentar o peso | P5 |

```css
/* Gradiente por letra: cada <span> tem o próprio gradiente vertical e não vira caixa sólida */
.giant span {
  display: inline-block;                         /* necessário para transform por letra */
  background: linear-gradient(180deg, #FFFFFF 0%, #B8C7DD 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
```

---
### ✅ Critério de pronto
- [ ] Tamanhos da hierarquia validados num style frame real, visto no celular
- [ ] Fontes com cobertura PT-BR conferida (acentos, cedilha, caixa-alta)
- [ ] Posição oficial da legenda definida (y em px) e testada no app
- [ ] Um exemplo renderizado de cada movimento T01–T11
- [ ] Limite de caracteres por legenda validado
