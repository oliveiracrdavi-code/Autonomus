# 🚀 Arquitetura de Retenção

> **Módulo:** 04 · Motor Viral · **Status:** 🔵 Base pronta
> **Para que serve:** plantas segundo a segundo para Reels de 15, ~22 e ~30 s, as ferramentas que seguram a atenção e o diagnóstico de quedas pelo gráfico de retenção.
> **Depende de:** [Banco de Ganchos](03-banco-de-ganchos.md), [Biblioteca de Formatos](02-biblioteca-de-formatos.md), [Tokens de Movimento](../03-motion-system/01-tokens-de-movimento.md), [Transições](../03-motion-system/03-transicoes.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md), [Scorecard](../08-qualidade/01-scorecard.md), [Post-mortem](../11-laboratorio/02-post-mortem.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

> 🎨 **Retenção medida nas referências:** ritmo de cortes, eventos visuais por segundo e maior trecho parado de 16 vídeos reais estão no [DNA de Movimento](../14-estilo-mestre/02-dna-de-movimento.md). As metas numéricas estão no [Padrão "nada simples"](../14-estilo-mestre/08-padrao-nada-simples.md).

## 1. Princípio
Cada segundo precisa **comprar o próximo**. As regras-base vêm do prompt base:
- 6 shots alternados de **~2,4–2,6 s** (fonte: [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)); shots de **2–3 s** cortados nas batidas das frases (fonte: [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md)).
- "Things land in the first **0.2–0.6 s** of each shot, with secondary details (chips, sparkles, sheen) staggered after. **Nothing waits on an empty frame.**" (P5)
- Cortes com **zoom-blur de ~0,2 s** + streak de luz suave; o próximo shot continua a direção do movimento anterior (P4/P5).

## 2. Linha do tempo de um Reel de 15 s

```text
0s   0,6s        3s                                        12,5s        15s
|████|░░░░░░░░░░░|═══════ batidas: 1 ideia por shot ═══════|── CTA ─────|↺
 IMPACTO PROMESSA   shot 2 ──▶ shot 3 ──▶ shot 4 ──▶ shot 5   end card    loop
 (gancho triplo)    cada corte = pattern interrupt (falando ↔ 3D)         → 1º frame
```

## 3. Planta de 15 s — 6 shots × ~2,5 s (padrão OM-01)

| Shot | Tempo | Tipo (P5) | Trabalho de retenção | O que aterrissa em 0,2–0,6 s |
|---|---|---|---|---|
| 1 | 0,0–2,5 s | Gancho falando — número/palavra gigante atrás da cabeça | Parar o polegar + promessa | Odômetro ou letter slam |
| 2 | 2,5–5,0 s | 3D completo — objeto-herói + título | Troca de mundo = pattern interrupt; contexto | Objeto com física + shockwave |
| 3 | 5,0–7,5 s | Falando + objetos orbitando + chip com check | Batida 1 + micro-recompensa (check) | Anel abre com mola; chip pop |
| 4 | 7,5–10,0 s | 3D físico — cair/empilhar/construir, palavra atravessada | Batida 2 = momento "uau" no meio | Impacto + shockwave |
| 5 | 10,0–12,5 s | Punch-in falando (~1,9×), texto em 2 linhas | Batida 3 / virada | Punch-in com ease expo |
| 6 | 12,5–15,0 s | CTA 3D — objeto sobe pelos anéis, slam, botão Seguir → Seguindo ✓ | Conversão + loop | Slam do título + clique |

## 4. Planta de ~22 s — 8 shots × ~2,75 s

| Shot | Tempo | Função | Tipo sugerido |
|---|---|---|---|
| 1 | 0,0–2,7 s | Gancho triplo | Falando + palavra gigante |
| 2 | 2,7–5,5 s | Promessa / por que importa | 3D completo |
| 3 | 5,5–8,2 s | Batida 1 | Falando + órbita |
| 4 | 8,2–11,0 s | Exemplo ou prova da batida 1 | 3D físico ou demo (F06) |
| 5 | 11,0–13,7 s | Batida 2 + **open loop** ("o 3º muda tudo") | Punch-in |
| 6 | 13,7–16,5 s | Batida 3 = payoff | 3D completo |
| 7 | 16,5–19,2 s | Síntese em 1 frase | Falando |
| 8 | 19,2–22,0 s | CTA + loop | CTA 3D |

## 5. Planta de ~30 s — 10–12 shots de 2,5–3 s

| Bloco | Tempo | Conteúdo |
|---|---|---|
| Abertura | 0–3 s | Gancho triplo |
| Promessa | 3–6 s | O que a pessoa leva + open loop |
| Bloco A | 6–12 s | Batida 1 (falando + 3D) |
| **Re-gancho** | 12–15 s | Segundo gancho para segurar quem ia sair ("e o pior vem agora…") |
| Bloco B | 15–21 s | Batida 2 (falando + 3D) |
| Payoff | 21–26 s | Batida 3 + entrega da promessa |
| CTA | 26–30 s | End card + loop |

> **Regra de duração (D-026, decisão do dono):** ~40 s em média ([RV-70](06-livro-de-regras-virais.md)). O tempo serve para apresentar a OpenMind e mostrar ao empresário o resultado ([D-027](../00-comando/05-decisoes-e-changelog.md)), nunca para encher: cada trecho entrega algo novo. A linha do tempo de 15 s do §2 continua valendo como **anatomia do gancho e das batidas**; um vídeo de 40 s encadeia mais batidas e re-ganchos (estrutura detalhada a definir depois do estudo dos vídeos novos do dono [VALIDAR]).

## 6. Ferramentas de retenção

| Ferramenta | Como aplicar | Exemplo / fonte |
|---|---|---|
| Open loop | Prometer algo que só chega no fim | "o último é o que mais economiza tempo" |
| Alternância de shot | Falando ↔ 3D a cada 2–3 s | Ordem de shots do P5 |
| Progresso numerado | Kicker "01/03", "HÁBITO 02" | Refs P4/P5 |
| Promessa de payoff | Dizer o que vem e entregar | — |
| Acento sonoro | Som no impacto, não em todo elemento; um gesto = um som | [P6](../06-fabrica-de-prompts/base/P6-sound-design.md) |
| Legendas palavra a palavra | Sincronizadas aos timestamps da fala | P4/P5 |
| Câmera viva | Push-in lento, órbita, parallax, punch-in | P4/P5 |
| Continuidade de direção | O próximo shot continua o movimento do anterior | P5 |
| Loop perfeito | Último frame encaixa no primeiro (composição, cor, objeto) | Replays somam tempo assistido |

## 7. Assassinos de retenção (proibidos no roteiro)
- Intro com logo ou vinheta.
- 1º frame lento, escuro ou vazio; objeto esperando para entrar (P5).
- Parágrafos e paredes de texto — "No paragraphs" ([P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md), [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md)).
- Mais de uma ideia por shot (P4).
- CTA antes de entregar valor.
- Gancho que o vídeo não cumpre.
- Música ou efeito cobrindo a fala (P6).
- O mesmo movimento de texto duas vezes seguidas (P5).

## 8. Diagnóstico: gráfico de retenção + skip rate

O Instagram mostra, por Reel, o **skip rate** (% de visualizações que deslizam nos 3 primeiros segundos; quanto menor, melhor) e um **gráfico de retenção**. Leia assim:

| Sintoma | Onde aparece | Causa provável | Correção |
|---|---|---|---|
| Skip rate alto | Queda nos 0–3 s | 1º frame fraco, promessa vaga, palavra ilegível | Refazer shot 1; testar gancho B via Trial Reel ([Banco de Ganchos](03-banco-de-ganchos.md)) |
| Queda gradual | Meio do vídeo | Ritmo lento, shot > 3 s, ideia repetida | Cortar 20%; aumentar alternância |
| Queda brusca pontual | Um segundo específico | Shot confuso, texto ilegível, transição quebrada | Revisar aquele shot no QC |
| Queda antes do CTA | Últimos 3–4 s | Payoff fraco ou CTA longo | Entregar o payoff antes; CTA ≤ 2,5 s |
| Curva sobe no fim / replays | Final | Loop funcionando | Manter a estrutura |
| Bom % assistido, poucos envios | — | Conteúdo bom, mas não "mandável" | Mais identidade e utilidade ([Algoritmo](05-algoritmo-instagram.md)) |

A leitura de cada Reel é registrada no [Post-mortem](../11-laboratorio/02-post-mortem.md).

---
### ✅ Critério de pronto
- [ ] Plantas de 15/22/30 s testadas nos primeiros Reels, com % assistido comparado
- [ ] Duração padrão por formato decidida e registrada em [Decisões & Changelog](../00-comando/05-decisoes-e-changelog.md)
- [ ] Primeira leitura de gráfico de retenção documentada em post-mortem
- [ ] Assassinos de retenção conferidos no [Scorecard](../08-qualidade/01-scorecard.md) e no [Checklist de QC](../08-qualidade/02-checklist-qc.md)
