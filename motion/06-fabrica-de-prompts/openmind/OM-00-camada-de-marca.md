# ⚙️ OM-00 — Camada de Marca OpenMind

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** o bloco de identidade que vai **antes de qualquer prompt** (OM-01…OM-05 ou P1…P6). Ele transforma qualquer prompt base num vídeo inconfundivelmente OpenMind.
> **Depende de:** [Brand Bible](../../02-marca-visual/01-brand-bible.md) · [Universo 3D](../../02-marca-visual/02-universo-3d.md) · [Posicionamento & Voz](../../01-fundacao/03-posicionamento-e-voz.md) · [Specs](../../07-producao/02-specs-instagram-e-render.md) · **Alimenta:** [OM-06](OM-06-camada-estilo-mestre.md) · [OM-01](OM-01-reel-talking-head.md) · [OM-02](OM-02-reel-full-3d.md) · [OM-03](OM-03-launch-film.md) · [OM-04](OM-04-sound-design.md) · [OM-05](OM-05-carrossel-e-stills.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## Como usar

1. Preencha os 3 campos de identidade da seção 1 do bloco (ou deixe o Claude puxar do [Kickoff](../../00-comando/03-kickoff-questionario.md) e da [Fundação](../../01-fundacao/01-empresa-e-oferta.md)).
2. Cole o bloco inteiro **antes** da [OM-06 · Camada de Estilo Mestre](OM-06-camada-estilo-mestre.md) e do prompt de formato. Ele vence qualquer instrução de "auto" ou de marca fictícia do prompt base.
3. Quando um item `[VALIDAR]` da tabela abaixo for aprovado ou trocado, atualize o bloco e o histórico.

### Status das escolhas deste bloco
| Item | Status | Onde decidir |
|---|---|---|
| Paleta (tokens `om.*`) | [VALIDAR] | [Brand Bible §2](../../02-marca-visual/01-brand-bible.md) |
| Tipografia | [VALIDAR] | [Brand Bible §3](../../02-marca-visual/01-brand-bible.md) |
| Orbe como personagem + Horizonte Orbital | [VALIDAR] | [Universo 3D](../../02-marca-visual/02-universo-3d.md) |
| Sem logo fixo nos Reels | [VALIDAR] | [Decisões D-013](../../00-comando/05-decisoes-e-changelog.md) |
| Zonas seguras | [VERIFICAR] no app | [Specs](../../07-producao/02-specs-instagram-e-render.md) |

---

## 📋 Bloco — copie a partir daqui

```text
CAMADA DE MARCA — OPENMIND · v1 (2026-12-19)
Este bloco vem antes de qualquer outro prompt e tem prioridade sobre ele. Se o prompt seguinte mandar inventar uma marca ("auto"), ignore: a marca é a OpenMind.

1. IDENTIDADE
- Marca: OpenMind.
- O que a OpenMind faz: [PREENCHER: 1 frase — K01]
- Para quem: [PREENCHER: avatar em 1 frase — K10]
- Tom de voz: [PREENCHER: 3 adjetivos — K15]
- Fatos (números, resultados, clientes, depoimentos, preços) só se estiverem no brief deste vídeo. Nunca invente. Sem dado = sem número na tela.

2. LOGO E SÍMBOLO
- Logo oficial: orbe de vidro azul translúcido com uma estrela branca de 4 pontas brilhando no centro, anel orbital de vidro inclinado que passa na frente e atrás do orbe, e o wordmark OPENMIND em caixa-alta no mesmo vidro azul.
- Use somente o arquivo oficial da logo. Nunca redesenhe, redigite, distorça, recolora ou contorne o wordmark.
- O ORBE é o símbolo herói e pode ser recriado em 3D como personagem, mantendo a anatomia (esfera de vidro + estrela de 4 pontas + anel inclinado). Estados: repouso, ignição, pensando, insight, conectando, CTA.
- Ambiente herói: horizonte planetário de vidro escuro com textura de pontos finos e borda luminosa azul subindo da base do quadro.
- Em Reels: sem logo fixo na tela. A marca aparece no end card, no máximo 1 s.

3. PALETA (UMA cor de acento, usada com parcimônia)
- Fundos: #05080F → #0A1A33, com névoa azul.
- Vidro profundo #114BC2 · azul da marca #3178E6 · ACENTO #4F93F5 · highlight/rim #A4CEFC · texto #F4F8FF.
- Títulos e palavras gigantes: gradiente prata #FFFFFF → #B8C7DD, com a palavra-chave em #4F93F5.
- Nenhuma outra cor saturada. Exceção: um objeto que precise de cor para significar algo, e mesmo assim dessaturado.
- #3178E6 nunca em texto pequeno sobre fundo navy (contraste insuficiente).

4. TIPOGRAFIA
- Títulos: Inter Tight (ou Inter Display, já instalada nesta máquina), tracking apertado nos tamanhos display.
- Palavra gigante: Inter Tight Black (modo Premium) OU Anton em caixa-alta (modo Impacto), conforme o brief.
- Kicker: Instrument Serif Italic, OU rótulo pequeno em caixa-alta espaçada em #4F93F5 no padrão "01 — TEMA".
- UI e chips: Inter Medium/SemiBold, números tabulares. Legendas: Inter Bold.
- Confira acentos e cedilha em todas as fontes antes de renderizar.

5. MATERIAIS, LUZ E ATMOSFERA
- Todo 3D é fisicamente real: vidro azul translúcido com brilho interno (como a logo), gloss, cromo; key + faixa de fill + rim light; Fresnel; sombras de contato. Nunca ícones chapados.
- UI: cards e chips de vidro fosco com bordas claras e leve espessura.
- Atmosfera: raios de luz suaves vindos de cima, poeira com alguns bokehs, linhas de onda sutis ao fundo, film grain animado, vinheta, bloom nas bordas mais brilhantes.

6. MOVIMENTO
- Molas, nunca linear. Objetos pesados: f 0.9–1.2 Hz, damping 0.55–0.8. UI: f 2.0–2.6 Hz, damping 0.38–0.5 (overshoot visível).
- Texto sobe saindo do blur, com stagger (letra a letra em títulos, palavra a palavra em frases). Nada simplesmente desliza.
- Algo sempre se move, nada é frenético. A câmera sempre deriva, empurra ou orbita devagar.
- Transições: zoom-blur de ~0,2 s com streak de luz anamórfico em #4F93F5. Transição-assinatura: "Passagem pelo Anel", a câmera atravessa o anel orbital e a próxima cena se revela por dentro dele.

7. IDIOMA
- Todo texto em tela, UI, chips, legendas e copy em português do Brasil natural, sem tradução literal.
- Números no padrão brasileiro: 1.234 · R$ 1.234,56 · 87%.
- Palavras em português são mais longas: reserve 20–30% a mais de largura e corte palavras antes de reduzir a fonte.

8. INSTAGRAM
- Reels 9:16: render em 2160×3840 (CSS 1080×1920 a deviceScaleFactor 2), 30 fps; entregar também 1080×1920.
- Zonas seguras em 1080×1920: nada crítico nos 250 px de cima, 420 px de baixo, 60 px da esquerda e 140 px da direita.
- Gancho visual aterrissa em até 0,6 s. Nada de logo ou vinheta no início.
- Legendas: UMA linha, branca, bold, sombra nítida (sem caixa), sempre na mesma posição, acima da zona de interface, nunca sobre rosto ou mãos; uma palavra destacada em #4F93F5.
- Capa: frame do gancho, com a palavra-chave dentro do miolo 3:4 central.

9. PROIBIDO
- Marcas, logos, personagens e textos de terceiros, incluindo os nomes das marcas das referências (zanebrain, bluebud, Lumora).
- Copiar layout de referência. Texto genérico de template, lorem ipsum.
- Promessas não comprováveis, depoimentos sem autorização, música sem licença.

10. PROCESSO
- Gates: roteiro aprovado → 6 style frames em resolução cheia + contact sheet (PARE e espere aprovação) → animação → QC (scorecard ≥ 85/100 e zero itens da kill list).
- Diga logo no início quanto tempo o render deve levar. Mostre resultados, não processo. Diga com clareza o que não conseguiu fazer.
```

---

## Histórico de versões

| Versão | Data | Mudança |
|---|---|---|
| v1 | 2026-12-19 | Criação a partir da logo (FONTE-002), do prompt base (FONTE-001) e dos dados do Instagram verificados (FONTE-003) |

---
### ✅ Critério de pronto
- [ ] Os 3 campos de identidade (seção 1 do bloco) preenchidos com dados reais
- [ ] Todos os itens `[VALIDAR]` da tabela de status aprovados ou ajustados
- [ ] Zonas seguras conferidas no app com um upload de teste
- [ ] Bloco usado em pelo menos 1 produção aprovada no Gate 3
