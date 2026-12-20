# 📊 KPIs & Metas

> **Módulo:** 11 · Laboratório · **Status:** 🔴 Vazio (dados) · 🔵 estrutura pronta
> **Para que serve:** define o que medimos, como calculamos e quais números contam como vitória, do alcance à venda.
> **Depende de:** [Algoritmo do Instagram](../04-motor-viral/05-algoritmo-instagram.md) · [Funil Reel → Venda](../10-vendas/01-funil-reel-para-venda.md) · [CTAs, DM & atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md) · **Alimenta:** [Post-mortem](02-post-mortem.md) · [Testes & Hall da Fama](03-testes-e-hall-da-fama.md) · [Norte & Metas](../00-comando/01-norte-e-metas.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Árvore de KPIs

```mermaid
flowchart TB
  NS["⭐ NORTH STAR<br/>Vendas atribuídas a conteúdo de motion / mês"]
  L["Leads qualificados"] --> NS
  D["Comentários com palavra-chave · DMs · cliques no link"] --> L
  V["Visitas ao perfil · novos seguidores"] --> D
  R["Alcance · % de não seguidores"] --> V
  T["Retenção: skip rate ↓ · tempo médio · % assistido"] --> R
  S["Sinais: envios/alcance · curtidas/alcance · salvamentos/alcance"] --> R
```

**North Star proposta:** vendas atribuídas a conteúdo de motion por mês **[VALIDAR]**. Views é vaidade quando não vira conversa; a árvore existe para achar onde o funil vaza.

---

## 2. Dicionário de métricas

Todas as taxas usam **alcance** como denominador (dá para comparar Reels grandes e pequenos).

| Métrica | Definição / fórmula | Direção | Diz o quê |
|---|---|---|---|
| **Views** | Exibições do conteúdo; é a métrica principal do Instagram em todos os formatos [VERIFICAR] | ↑ | Tamanho da distribuição |
| **Alcance** | Contas únicas que viram | ↑ | Tamanho real da audiência |
| **% não seguidores** | alcance de não seguidores ÷ alcance total | ↑ | Força de descoberta |
| **Skip rate** | % das views que saíram nos **primeiros 3 s** (só Reels) | **↓** | Força do gancho e do 1º frame |
| **Tempo médio assistido** | tempo total assistido ÷ views | ↑ | Um dos 3 sinais mais citados por Mosseri (jan/2025) |
| **% assistido** | tempo médio assistido ÷ duração do Reel | ↑ | Retenção comparável entre durações |
| **Envios/alcance** | envios por DM ÷ alcance | ↑ | Pesa um pouco mais para quem **não** segue |
| **Curtidas/alcance** | curtidas ÷ alcance | ↑ | Pesa um pouco mais para quem **já** segue |
| **Salvamentos/alcance** | salvamentos ÷ alcance | ↑ | Utilidade e valor de consulta |
| **Comentários/alcance** | comentários ÷ alcance | ↑ | Conversa e engajamento do CTA |
| **Seguidores/alcance** | novos seguidores vindos do post ÷ alcance | ↑ | Motivo para voltar (série, promessa) |
| **Visitas ao perfil** | toques no perfil vindos do post | ↑ | Curiosidade pela marca |
| **Cliques no link** | toques no link da bio ou no sticker | ↑ | Intenção |
| **Comentários com palavra-chave** | comentários com a palavra do CTA | ↑ | Intenção declarada (gatilho de DM) |
| **Leads** | contatos qualificados (DM, WhatsApp, formulário) em [PREENCHER: onde registramos leads: planilha/CRM] | ↑ | Topo do comercial |
| **Vendas** | vendas atribuídas ao conteúdo (palavra-chave, UTM, pergunta “como nos conheceu”) | ↑ | Resultado |
| **Receita** | soma em R$ das vendas atribuídas | ↑ | Resultado |
| **Receita por Reel** | receita atribuída ÷ nº de Reels do período (ou por Reel individual) | ↑ | Eficiência da divisão |

**Taxas de conversão do funil** (onde vaza?):
`visitas ao perfil ÷ alcance` → `(cliques + palavras-chave) ÷ visitas` → `leads ÷ (cliques + palavras-chave)` → `vendas ÷ leads`

> Fontes dos sinais: declarações de Adam Mosseri (jan/2025): tempo assistido, curtidas por alcance e envios por alcance. Skip rate e gráfico de retenção chegaram aos Insights no fim de 2025. **Não existe multiplicador oficial** de envios × curtidas. Detalhes em [Algoritmo do Instagram](../04-motor-viral/05-algoritmo-instagram.md).

---

## 3. Baseline (30 dias) e metas

Regra: **primeiro medir, depois prometer.** A meta nasce da baseline.

| Métrica | Baseline (média dos últimos 30 dias) | Meta 30 dias | Meta 90 dias |
|---|---|---|---|
| Seguidores totais | [PREENCHER: nº atual] | [PREENCHER] | [PREENCHER] |
| Views médias por Reel | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| % não seguidores | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Skip rate médio | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| % assistido médio | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Envios/alcance | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Seguidores/alcance | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Leads/mês vindos de conteúdo | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Vendas/mês atribuídas | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| Receita/mês atribuída | [PREENCHER: R$] | [PREENCHER] | [PREENCHER] |

Fórmula sugerida para metas de 30 dias: baseline × 1,2 nas taxas e × 1,5 em leads, revisadas no fechamento do mês **[VALIDAR]**.

---

## 4. Placar semanal (copie uma linha por semana)

| Semana | Reels | Views | Skip rate médio | % assistido médio | Envios/alcance | Seguidores ganhos | Visitas ao perfil | Palavras-chave | Leads | Vendas | Receita | 🏆 Melhor Reel | 🪫 Pior Reel | Aprendizado da semana |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| *Exemplo: 2027-S02* | *4* | — | — | — | — | — | — | — | — | — | — | *OM-R00X* | *OM-R00Y* | *“gancho com número segurou mais”* |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

## 5. Rituais

| Ritual | Quando | Duração | Quem | Saída |
|---|---|---|---|---|
| **Primeira hora** | 0–60 min depois de cada post | 60 min | Social media | Comentários respondidos, comentário fixado, story de reforço ([Playbook](../09-distribuicao/02-playbook-de-publicacao.md)) |
| **Checagem D+1** | Dia seguinte | 10 min | Claude | [Post-mortem](02-post-mortem.md) D+1 (sinais iniciais) |
| **Revisão semanal** | [PREENCHER: dia e hora] | 30 min | Diretor(a) + Claude | Placar da semana + 3 decisões: repetir, remixar, parar |
| **Revisão mensal** | 1º dia útil do mês | 60 min | Todos | Metas revistas, [Hall da Fama](03-testes-e-hall-da-fama.md) atualizado, próximos testes |

---

## 6. Regras de leitura
1. Compare Reel com Reel, e carrossel com carrossel.
2. Use taxas por alcance, não números absolutos.
3. Nada de conclusão antes de D+7 (a não ser o skip rate, que já fala em D+1).
4. Uma variável por vez nos testes ([Testes](03-testes-e-hall-da-fama.md)).
5. Comparar com a **mediana da conta**, não com o melhor post da história.

---
### ✅ Critério de pronto
- [ ] North Star validada
- [ ] Baseline de 30 dias preenchida
- [ ] Metas de 30 e 90 dias definidas
- [ ] Local de registro de leads e vendas definido (planilha/CRM)
- [ ] Dia e hora da revisão semanal fixados
