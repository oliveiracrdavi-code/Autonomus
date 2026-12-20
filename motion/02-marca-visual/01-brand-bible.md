# 💎 Brand Bible Visual — OpenMind

> **Módulo:** 02 · Marca Visual · **Status:** 🔵 Base pronta
> **Para que serve:** a lei visual da OpenMind em motion: logo, paleta, tipografia, materiais, luz e composição. Nenhum frame sai daqui sem obedecer este documento.
> **Depende de:** [Logo oficial](../../Logotipo%20OpenMind%20em%20Vidro%20Azul.png) · [Galeria do Prompt Base](../12-referencias/01-galeria-prompt-base.md) · **Alimenta:** [OM-00 Camada de Marca](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [Universo 3D](02-universo-3d.md) · [Motion System](../03-motion-system/01-tokens-de-movimento.md) · [Scorecard](../08-qualidade/01-scorecard.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

> 🎨 **A marca diz QUEM somos; o [Estilo Mestre](../14-estilo-mestre/README.md) diz COMO nos movemos e criamos.** Os dois valem sempre juntos: tokens e símbolos daqui, densidade, ritmo e criativo de lá.

## 1. Logo

![Logo OpenMind](../../Logotipo%20OpenMind%20em%20Vidro%20Azul.png)

| Parte | Descrição | Leitura simbólica [VALIDAR] |
|---|---|---|
| **Orbe** | esfera de vidro azul translúcido, reflexos de estúdio e brilho interno | a mente: profunda, clara, viva |
| **Estrela** | estrela branca de 4 pontas brilhando no centro do orbe | o *insight*, o momento em que algo se acende |
| **Anel orbital** | anel de vidro inclinado que passa **na frente e atrás** do orbe | movimento, ecossistema, alcance |
| **Wordmark** | `OPENMIND` em caixa-alta, geométrica, com o mesmo material de vidro azul | marca de tecnologia premium |

> 💡 **O anel da logo já é um *depth-split*:** passa na frente e atrás do orbe, exatamente a técnica dos objetos que orbitam o apresentador nos Reels premium ([P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md), [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)). A marca nasceu pronta para motion.

### ⚠️ Diagnóstico do arquivo atual (verificado em 2026-12-19)
- `Logotipo OpenMind em Vidro Azul.png`: **RGB, 1695×928 px, sem canal alpha.**
- O xadrez branco/cinza de "transparência" está **desenhado no fundo**. Se for usado em vídeo, o xadrez aparece.
- **Ação:** enviar o original (PNG com alpha real ≥ 4K de largura, SVG/vetor, versão só-símbolo, versão branca/monocromática) → [Inventário de Assets](03-inventario-de-assets.md) · pergunta K20 do [Kickoff](../00-comando/03-kickoff-questionario.md).

### Regras de uso
| ✅ Faça | ❌ Não faça |
|---|---|
| Usar sempre o arquivo oficial | Redigitar, redesenhar ou "recriar parecido" o wordmark |
| Aplicar sobre fundo escuro (`om.void`/`om.navy`): o vidro azul brilha | Aplicar sobre fundo azul médio (o vidro desaparece) |
| Respeitar a área de proteção: altura do "O" do wordmark em volta [VALIDAR] | Encostar texto, chips ou bordas na logo |
| Tamanho mínimo: 240 px de largura num quadro de 1080 px [VALIDAR] | Distorcer, recolorir, sombra externa pesada, contorno |
| Reels: logo só no end card (≤ 1 s) [VALIDAR] | Logo fixo/marca d'água durante o Reel |

## 2. Paleta

### 2.1 Cores medidas na logo (pixels saturados, por quantização)
| Hex | Presença | Papel natural |
|---|---|---|
| `#4F93F5` | 13,5% | azul-brilho do vidro |
| `#4C7EDF` | 13,1% | corpo do vidro |
| `#A4CEFC` | 12,7% | reflexos / highlights |
| `#2364D5` | 12,5% | meio-tom |
| `#88B6F7` | 12,4% | reflexo suave |
| `#3178E6` | 12,3% | azul de marca |
| `#719DEC` | 12,1% | transição |
| `#114BC2` | 11,4% | sombra do vidro |

### 2.2 Tokens oficiais propostos [VALIDAR]

![Paleta OpenMind](../assets/marca/paleta-openmind.png)

| Token | Hex | Papel | Uso |
|---|---|---|---|
| `om.void` | `#05080F` | fundo profundo | cantos, vinheta, cenas noturnas |
| `om.navy` | `#0A1A33` | fundo principal / névoa | base de quase todas as cenas |
| `om.royal` | `#114BC2` | vidro profundo | sombras e espessura do vidro |
| `om.blue` | `#3178E6` | azul da marca | corpo dos objetos de marca (não usar em texto pequeno) |
| `om.glow` | `#4F93F5` | **acento** | glows, aros, anéis, palavra-chave, checks — com parcimônia |
| `om.ice` | `#A4CEFC` | highlight / rim | rim light, reflexos, rótulos pequenos |
| `om.white` | `#F4F8FF` | texto | legendas, UI, títulos |
| Gradiente título | `#FFFFFF → #B8C7DD` | prata | títulos e palavras gigantes |

**Proporção de uso [VALIDAR]:** ~70% fundos (`void`/`navy`) · ~20% vidro e profundidade (`royal`/`blue`) · ~5–8% acento (`glow`) · ~2–5% highlights (`ice`/`white`).
**Regra-mãe dos prompts base:** fundo quase preto tingido por UMA cor de marca, um tom pálido de highlight, cor usada com parcimônia; todo o resto, neutro (fonte: [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md), [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md)).

### 2.3 Contraste (WCAG, calculado)
| Texto | sobre `om.void` | sobre `om.navy` | Veredito |
|---|---|---|---|
| `om.white` #F4F8FF | 18,8:1 | 16,3:1 | ✅ qualquer tamanho |
| `om.ice` #A4CEFC | 12,2:1 | 10,6:1 | ✅ qualquer tamanho |
| Prata #B8C7DD | 11,7:1 | 10,1:1 | ✅ qualquer tamanho |
| `om.glow` #4F93F5 | 6,5:1 | 5,6:1 | ✅ texto normal (AA) |
| `om.blue` #3178E6 | 4,7:1 | 4,1:1 | ⚠️ só texto grande/3D sobre `navy` |

## 3. Tipografia [VALIDAR]

| Papel | Fonte | Peso / estilo | Regra | Origem |
|---|---|---|---|---|
| Títulos / headlines | **Inter Tight** | SemiBold–Bold | tracking apertado nos tamanhos display; gradiente prata; palavra-chave em `om.glow` | [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md), [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) |
| Palavra gigante — modo **Premium** | **Inter Tight** | Black / ExtraBold | 1–2 palavras, prata → branco | refs [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) |
| Palavra gigante — modo **Impacto** | **Anton** | Regular (caixa-alta condensada) | gradiente branco → tingido de azul | [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) |
| Kicker | **Instrument Serif** | Italic | linha pequena acima da palavra gigante, palavra-chave em `om.glow` | [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) |
| Rótulo / série | **Inter** | SemiBold, caixa-alta, tracking +0,2–0,3 em | ex.: `01 — AUTOMAÇÃO` em `om.glow` | refs P2/P3 |
| UI e chips | **Inter** | Medium–SemiBold | nítida, números tabulares (`tnum`) | [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) |
| Legendas | **Inter** | Bold | 1 linha, branca, sombra nítida | [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) |
| Wordmark | — | — | **somente o arquivo oficial** | — |

- Todas são **gratuitas (OFL)**, cobrem acentos e cedilha do PT-BR e existem no Google Fonts (portanto também no Canva e no Figma) [VERIFICAR].
- **Nesta máquina já estão instaladas:** `Inter` e `Inter Display` (verificado). Em renders locais, `Inter Display` substitui Inter Tight sem setup; Anton, Instrument Serif e Inter Tight precisam ser baixadas → [Stack & Setup](../07-producao/03-stack-e-setup.md).
- Fontes oficiais da marca, se existirem: [PREENCHER: K22].

## 4. Materiais

| Material | Onde | Regra |
|---|---|---|
| **Vidro azul translúcido** (o material da logo) | símbolo herói, objetos de marca | brilho interno, reflexos de softbox, bordas claras (Fresnel) |
| **Vidro fosco** | cards, chips, barras de busca, botões | bordas claras, leve espessura, desfoque do fundo |
| **Cromo líquido / titânio fosco** | detalhes, devices, pedestais | reflexo de estúdio suave |
| **Cerâmica brilhante / pérola iridescente** | uso raro, objetos especiais | iridescência guiada pelo ângulo de visão |

Lei dos prompts base: todo 3D é **fisicamente real**: vidro iluminado, gloss ou cromo, reflexos de estúdio, rim light, um pouco de brilho interno e sombra de contato nos vincos. **Nunca ícones chapados** (fonte: [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md)). Detalhes de shading em [Câmera, 3D & Atmosfera](../03-motion-system/05-camera-3d-e-atmosfera.md).

## 5. Luz & atmosfera (resumo)

Softbox principal + faixa de preenchimento + rim light · raios de luz suaves vindos de cima · poeira com alguns bokehs · linhas de onda sutis ao fundo · film grain animado · vinheta · bloom nas bordas mais brilhantes (fonte: [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md), [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md)).

## 6. Composição

1. **O herói é o centro.** Um objeto 3D por cena, centralizado, com no máximo **uma headline** e **dois chips** (fonte: [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md)).
2. **Hierarquia fixa:** rótulo numerado (`01 — TEMA`) → headline prata com 1 palavra em `om.glow` → herói → UI/chips. É o padrão das referências P2/P3 e vira código visual da OpenMind [VALIDAR].
3. **Profundidade em camadas:** texto atrás do objeto/pessoa, objetos atravessando palavras, tipografia gigante de baixo contraste como textura de fundo (ref P1-A).
4. **Espaço negativo é luxo.** Nada de parágrafos, nada de poluição.
5. **Reels:** respeitar as zonas seguras (nada crítico nos 250 px de cima, 420 px de baixo, 60 px à esquerda e 140 px à direita, em 1080×1920) → [Specs](../07-producao/02-specs-instagram-e-render.md).

## 7. Faça × Não faça (resumo de bolso)

| ✅ Faça | ❌ Não faça |
|---|---|
| Uma cor de acento (`om.glow`) | Arco-íris de cores "para chamar atenção" |
| 3D real iluminado | Ícones chapados, clip-art, emoji como objeto |
| Headline de 2–5 palavras | Parágrafos na tela |
| Microcopy crível em PT-BR | Lorem ipsum, texto de template |
| Referência como estrutura | Copiar layout, nome ou marca das referências |

---
### ✅ Critério de pronto
- [ ] Logo original com alpha real recebida e registrada no inventário
- [ ] Tokens de cor aprovados (ou ajustados) pela OpenMind
- [ ] Sistema tipográfico aprovado e fontes instaladas no ambiente de render
- [ ] Regras de uso da logo (área de proteção, tamanho mínimo, logo no end card) aprovadas
- [ ] Um style frame de teste aprovado aplicando este documento
