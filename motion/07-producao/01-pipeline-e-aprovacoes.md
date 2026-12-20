# 🎬 Pipeline & Aprovações

> **Módulo:** 07 · Produção · **Status:** 🔵 Base pronta
> **Para que serve:** o caminho único que todo conteúdo percorre, da pauta à análise, com 3 portões de aprovação que ninguém pula.
> **Depende de:** [Template de Brief](04-template-de-brief.md) · [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md) · [Fábrica de Prompts](../06-fabrica-de-prompts/README.md) · **Alimenta:** [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md) · [Scorecard](../08-qualidade/01-scorecard.md) · [Post-mortem](../11-laboratorio/02-post-mortem.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. O mapa do pipeline

```mermaid
flowchart LR
  A["Pauta"] --> B["Brief"]
  B --> C["Roteiro"]
  C --> G1{"Gate 1<br/>Roteiro aprovado?"}
  G1 -- "ajustes" --> C
  G1 -- "sim" --> D["6 style frames 4K<br/>+ contact sheet"]
  D --> G2{"Gate 2 · STOP<br/>Visual aprovado?"}
  G2 -- "ajustes" --> D
  G2 -- "sim" --> E["Beat sheet"]
  E --> F["Animação + render"]
  F --> S["Sound design · OM-04"]
  S --> Q["QC"]
  Q --> G3{"Gate 3<br/>Score ≥ 85 e<br/>zero kill list?"}
  G3 -- "não" --> F
  G3 -- "sim" --> X["Export"]
  X --> P["Publicação"]
  P --> H["Primeira hora"]
  H --> AN["Análise D+1 · D+7 · D+30"]
  AN --> HF["Hall da Fama / Swipe File"]
  HF -. "novas pautas" .-> A
```

**Montagem do prompt de toda produção:** [OM-00 · Marca](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) + [OM-06 · Estilo Mestre](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) + prompt de formato (OM-01…OM-05) + brief. Sem OM-06, o vídeo sai "simples" e é reprovado.

**Regra-mãe:** nada é animado antes do Gate 2. Os 5 prompts de vídeo da base exigem parar nos style frames e esperar aprovação (fonte: [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md), [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md), [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md), [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md), [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)).

---

## 2. Etapas, entregáveis e “pronto quando”

Os tempos são estimativas iniciais **[VALIDAR]**. Revise depois das 3 primeiras produções.

| # | Etapa | Entrada | Saída (entregável) | Responsável | Tempo estimado | Pronto quando… |
|---|---|---|---|---|---|---|
| 0 | **Pauta** | Backlog, dados do [Laboratório](../11-laboratorio/01-kpis-e-metas.md) | Pauta priorizada | Diretor(a) criativo(a) + Claude | 15 min | Tem pilar, formato `F##` e objetivo de funil |
| 1 | **Brief** | Pauta | [Brief](04-template-de-brief.md) preenchido | Claude | 20–30 min | Mensagem única em 1 frase, 3 ganchos, CTA e palavra-chave |
| 2 | **Roteiro** | Brief | Roteiro de 6 shots ([template](../05-roteiro-e-copy/01-template-de-roteiro.md)) | Claude | 30–60 min | Cabe na duração alvo; 1 ideia por shot; objetos 3D com significado |
| G1 | **Gate 1** | Roteiro | Aprovado / ajustes | Diretor(a) criativo(a) | ≤ 24 h | Aprovação com nome e data na ficha |
| 2b | **Gravação** *(só talking-head)* | Roteiro aprovado | Footage + SRT, se houver | Talento | 30–60 min | Seguiu o [guia de gravação](03-stack-e-setup.md#5-guia-de-gravação-talking-head) |
| 3 | **Style frames** | Roteiro + footage | 6 stills 4K + contact sheet rotulada (1 linha por cena) | Claude | 2–6 h | Cada frame foi revisado em tamanho cheio e em crops, sem nenhum defeito da lista do Gate 2 |
| G2 | **Gate 2 · STOP** | Style frames | Aprovado / ajustes por frame | Diretor(a) criativo(a) | ≤ 24 h | Liberação registrada; só então começa a animação |
| 4 | **Beat sheet** | Frames aprovados | Tabela de tempos por cena | Claude | 30 min | Todo evento tem segundo exato (fonte: P1: “write a beat sheet with timings for every scene before coding it”) |
| 5 | **Animação + render** | Beat sheet | Prévia a 1/4 de resolução, depois o master | Claude | 4–12 h de máquina | Contact sheets de timing aprovadas antes do render cheio |
| 6 | **Sound design** | Master sem SFX | Mix + WAV só de efeitos ([OM-04](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md)) | Claude | 1–2 h | True peak ≤ −1 dBTP e nenhum efeito mascarando fala (fonte: [P6](../06-fabrica-de-prompts/base/P6-sound-design.md)) |
| 7 | **QC** | Mix final | [Scorecard](../08-qualidade/01-scorecard.md) + [Checklist](../08-qualidade/02-checklist-qc.md) | Claude + Diretor(a) | 30–45 min | Os dois avaliadores pontuaram |
| G3 | **Gate 3** | QC | Liberado / volta | Diretor(a) criativo(a) | — | Score ≥ 85/100 e zero itens da kill list (≥ 95 = “Padrão Insano”, candidato a impulsionamento) |
| 8 | **Export** | Master aprovado | IG 1080×1920 + capa + legenda | Claude | 15 min | ffprobe ok e nomes no padrão ([Specs](02-specs-instagram-e-render.md)) |
| 9 | **Publicação** | Pacote final | Post no ar | Social media | 10 min | [Playbook de publicação](../09-distribuicao/02-playbook-de-publicacao.md) cumprido |
| 10 | **Primeira hora** | Post no ar | Comentários respondidos, comentário fixado, story de reforço | Social media | 60 min | Nenhum comentário sem resposta |
| 11 | **Análise** | Insights | [Post-mortem](../11-laboratorio/02-post-mortem.md) em D+1, D+7 e D+30 | Claude + Diretor(a) | 20 min cada | Decisão registrada: repetir, remixar ou arquivar |
| 12 | **Hall da Fama / Swipe** | Post-mortem | Aprendizado catalogado | Claude | 10 min | [Hall da Fama](../11-laboratorio/03-testes-e-hall-da-fama.md), [Swipe File](../05-roteiro-e-copy/03-swipe-file.md) e [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) atualizados |

---

## 3. Os 3 portões

### 🚦 Gate 1: roteiro
- [ ] Gancho visual aterrissa em 0,2–0,6 s e a promessa fica clara em até 3 s (fonte: P5, “things land in the first 0.2–0.6 s of each shot”)
- [ ] Uma ideia por shot; nenhum parágrafo na tela
- [ ] Cada objeto 3D **significa** algo para o tema (fonte: P5)
- [ ] Um único CTA, com palavra-chave de DM definida
- [ ] Nenhum fato da OpenMind inventado: número, cliente, preço e resultado conferidos com a [Fundação](../01-fundacao/01-empresa-e-oferta.md)

### 🛑 Gate 2: style frames (STOP obrigatório)
Entrega: 6 frames em resolução cheia (Reel 2160×3840; launch film 3840×2160), um por shot e no momento com mais elementos na tela, além de uma contact sheet rotulada com uma linha por shot (fonte: P1, P5).

- [ ] Sem clipping, highlights estourados, cor lavada, texto sobreposto, objetos grandes ou pequenos demais, nem texto de template perdido (fonte: P1)
- [ ] Palavras não ficam bloqueadas pelo apresentador, legendas legíveis e nada colidindo (fonte: P4)
- [ ] A palavra gigante é lida de imediato numa tela de celular; se não for, corte palavras (fonte: P5)
- [ ] Elementos críticos dentro da [zona segura](02-specs-instagram-e-render.md#2-zonas-seguras-reels-10801920)
- [ ] Se a qualidade não puder ser atingida, o Claude informa quais assets externos ajudariam (fonte: P1)

### ✅ Gate 3: QC
- [ ] **Primeiro, eliminatório:** passou no [Padrão "nada simples"](../14-estilo-mestre/08-padrao-nada-simples.md) (densidade, ritmo e camadas no nível das referências do [Estilo Mestre](../14-estilo-mestre/README.md))
- [ ] [Scorecard](../08-qualidade/01-scorecard.md) ≥ 85/100, com a nota do Claude e a nota humana registradas
- [ ] Zero itens da kill list do [Checklist QC](../08-qualidade/02-checklist-qc.md)
- [ ] Arquivo final conferido (resolução, fps, contagem de frames, áudio), conforme as [Specs](02-specs-instagram-e-render.md#4-comandos-prontos)

---

## 4. RACI

**R** = executa · **A** = aprova/responde · **C** = consultado · **I** = informado

| Atividade | Diretor(a) criativo(a) [PREENCHER: nome] | Claude (Motion Lab) | Talento/apresentador [PREENCHER: nome] | Social media [PREENCHER: nome] | Vendas [PREENCHER: nome] |
|---|:-:|:-:|:-:|:-:|:-:|
| Priorizar pautas | A | R | I | C | C |
| Brief | A | R | I | C | C |
| Roteiro | A | R | C | I | I |
| Gate 1 | **A/R** | C | I | I | I |
| Gravação | C | C | **R** | I | — |
| Style frames | C | **R** | I | I | — |
| Gate 2 | **A/R** | C | I | I | — |
| Beat sheet + animação + render | I | **R** | — | — | — |
| Sound design | C | **R** | — | — | — |
| QC técnico + scorecard | A | **R** | — | I | — |
| Gate 3 | **A/R** | C | I | I | I |
| Publicação + primeira hora | I | C | I | **R/A** | I |
| Palavra-chave → DM → lead → venda | I | C | — | R | **A** |
| Post-mortem + hall da fama | A | **R** | I | C | C |

---

## 5. Tempo de render: avisar ANTES de começar

O P1 exige dizer de antemão quanto o render vai levar. Esta máquina renderiza WebGL **por software** (SwiftShader, 4 núcleos, verificado em 2026-12-19), então o tempo vem de uma medição, não de um chute:

```text
tempo ≈ nº de frames × segundos por frame × média de amostras de motion blur
        (frames = duração × 30 fps; amostras = 1 em trecho lento, até 6–7 em trecho rápido — fonte: P1)
```

1. Renderize 10 frames em resolução cheia de um trecho típico e cronometre.
2. Multiplique pela fórmula e some 20% de margem para montagem e encode.
3. Escreva a estimativa na [ficha](../13-producoes/_TEMPLATE/ficha-de-producao.md) antes de disparar o render cheio. Renders longos rodam em segundo plano, com checagens periódicas (fonte: P5).

---

## 6. Como dar feedback nos style frames

Um ajuste por linha, sempre com **frame + o quê + onde + direção**:

| ✅ Assim | ❌ Não assim |
|---|---|
| *Exemplo:* `F3 · legenda encostando no queixo → subir 40 px` | “a legenda tá estranha” |
| *Exemplo:* `F1 · palavra gigante cortada à direita → reduzir 10% ou trocar por palavra mais curta` | “o começo não ficou bom” |
| *Exemplo:* `F5 · azul do anel muito saturado → usar om.glow com menos bloom` | “muda as cores” |

- Marque cada item como **Obrigatório** ou **Sugestão**.
- O Gate 2 serve para ajuste. Se a **ideia** estiver errada, volte ao Gate 1.
- Limite de **2 rodadas** de ajuste por gate. Na 3ª, a conversa é sobre o brief **[VALIDAR]**.

---

## 7. Regras de ouro

1. Nada é animado sem o Gate 2 (fonte: P1–P5).
2. Escreva o beat sheet antes de qualquer código de animação (fonte: P1).
3. Antes do render cheio, renderize a 1/4 da resolução com uma amostra a cada ~0,4 s, monte as contact sheets e revise timing, enquadramento e transições (fonte: P1).
4. Revise frames em tamanho cheio nos momentos mais cheios e em cada corte (fonte: P2, P3).
5. Mensagens curtas: mostre resultados, não processo (fonte: P1).
6. Diga com clareza o que não foi possível fazer (fonte: P4).
7. Cada produção vive em `13-producoes/OM-R###-slug/` com a sua [ficha](../13-producoes/_TEMPLATE/ficha-de-producao.md) (ver [Produções](../13-producoes/README.md)).

---
### ✅ Critério de pronto
- [ ] Nomes preenchidos na RACI
- [ ] Prazo máximo de cada gate acordado
- [ ] Tempos estimados revisados depois das 3 primeiras produções
- [ ] Regra de rodadas de ajuste aprovada
- [ ] Primeira produção percorreu o pipeline inteiro com a ficha completa
