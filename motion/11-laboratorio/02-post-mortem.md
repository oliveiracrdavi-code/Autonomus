# 📊 Post-mortem

> **Módulo:** 11 · Laboratório · **Status:** 🔵 Base pronta (template)
> **Para que serve:** transforma cada vídeo publicado em aprendizado: o que os números dizem, por quê e o que fazer a seguir.
> **Depende de:** [KPIs & Metas](01-kpis-e-metas.md) · [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md) · **Alimenta:** [Testes & Hall da Fama](03-testes-e-hall-da-fama.md) · [Swipe File](../05-roteiro-e-copy/03-swipe-file.md) · [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) · [Aprendizados técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Quando

| Momento | Foco | Decide |
|---|---|---|
| **D+1** | Skip rate, % assistido e envios das primeiras 24 h | Se vale reforçar (story, colab, impulsionar) |
| **D+7** | Retrato completo da distribuição | **Repetir / remixar / arquivar** |
| **D+30** | Vendas atribuídas e cauda longa | Se entra no [Hall da Fama](03-testes-e-hall-da-fama.md) |

---

## 2. Template (cole na seção 9–10 da ficha da produção)

Campos `«…»` são preenchidos a cada post-mortem.

```markdown
### Post-mortem · «OM-R###» · «D+1 / D+7 / D+30»
**Link:** «url» · **Publicado:** «AAAA-MM-DD HH:MM» · **Formato:** «F##» · **Pilar:** «…» · **Duração:** «s»
**Gancho usado:** «texto» · **CTA / palavra-chave:** «…» · **Score QC:** «__/100»

| Métrica | D+1 | D+7 | D+30 | Mediana da conta | Δ vs mediana |
|---|---|---|---|---|---|
| Views | | | | | |
| Alcance · % não seguidores | | | | | |
| Skip rate (↓) | | | | | |
| Tempo médio · % assistido | | | | | |
| Envios/alcance | | | | | |
| Salvamentos/alcance | | | | | |
| Curtidas/alcance · Comentários/alcance | | | | | |
| Seguidores/alcance | | | | | |
| Visitas ao perfil · Cliques no link | | | | | |
| Palavras-chave · Leads · Vendas · Receita | | | | | |

**Gráfico de retenção, leitura shot a shot** (cruzar com os tempos do beat sheet):
| Queda em (s) | Shot | O que estava na tela | Hipótese |
|---|---|---|---|
| «s» | «S#» | «…» | «…» |

**Hipóteses (máx. 3, cada uma com evidência):** 1. «…» 2. «…» 3. «…»
**Aprendizados (escritos como regra):** 1. «Sempre/nunca…» 2. «…»
**Decisão:** «Repetir / Remixar (A gancho novo · B formato novo · C parte 2) / Arquivar» · **Próxima ação:** «…» · **Quem:** «…» · **Até:** «data»
**Registrado em:** [ ] Hall da Fama [ ] Swipe File [ ] Banco de Ganchos (resultado do gancho) [ ] Aprendizados técnicos [ ] Backlog de testes
```

---

## 3. Matriz de diagnóstico

“Alto” e “baixo” = comparado com a **mediana da conta** ([KPIs](01-kpis-e-metas.md)).

| Sintoma | Causa provável | O que testar / consertar |
|---|---|---|
| **Skip rate alto** | Gancho fraco; 1º frame lento, escuro ou vazio; nada aterrissa em 0,2–0,6 s; tema fora do interesse do público | Gancho novo com o mesmo corpo, testado via Trial Reels; abrir já com a palavra gigante na tela; cortar qualquer intro (fonte: [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md): “Nothing waits on an empty frame”) |
| **Skip rate ok, % assistido baixo** | O ritmo cai no meio; shot longo; ideia repetida; promessa entregue cedo demais | Cortar shots acima de 3 s; alternar falando ↔ 3D; abrir um loop (“o 3º é o mais importante”) ([Retenção](../04-motor-viral/04-arquitetura-de-retencao.md)) |
| **Queda brusca num ponto do gráfico** | Shot confuso ou feio, texto ilegível, transição fraca | Refazer **aquele** shot; checar a legibilidade num celular real |
| **Bom % assistido, poucos envios** | O conteúdo não é “mandável”: falta identificação, utilidade ou surpresa | Ângulo “manda pra quem precisa ver”, lista útil, frase de identidade |
| **Muitas views, poucos seguidores** | Sem motivo para seguir: não é série e o perfil não promete continuidade | Virar série (“Parte 2”), CTA de seguir, bio mais clara |
| **Muitos salvamentos, pouco alcance** | Útil, mas o gancho não fisga quem não segue | Reembalar com gancho novo (remix A) |
| **Alcance quase só de seguidores** | Tema genérico demais, poucos envios, pouca originalidade | Tema mais focado (os usuários ajustam os próprios tópicos desde dez/2025); Trial Reels |
| **Muitas visitas ao perfil, poucos cliques** | Bio, destaques ou fixados fracos | Revisar bio, link e posts fixados ([Playbook](../09-distribuicao/02-playbook-de-publicacao.md)) |
| **Muitos comentários, poucas vendas** | CTA e oferta desalinhados; palavra-chave sem resposta rápida; lead frio | Revisar a automação, o script de DM e a oferta ([CTAs, DM & atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md)) |
| **Bons números, zero venda em D+30** | Público errado ou atribuição quebrada | Checar [avatar](../01-fundacao/02-avatar-e-publico.md), UTM e palavra-chave |
| **Score QC alto, desempenho baixo** | Execução ótima numa pauta fraca | Problema de pauta ou gancho, não de motion: volte ao [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) |

---

## 4. Regras do post-mortem
1. Sem culpa: o alvo é o sistema, não a pessoa.
2. Uma causa por hipótese; no máximo 3 hipóteses.
3. Fracasso também se registra. Ele vale tanto quanto um viral.
4. Todo aprendizado vira **regra escrita** em algum documento da divisão.

---

## 5. *Exemplo ilustrativo* (números fictícios)

| Campo | *Exemplo* |
|---|---|
| Vídeo | *OM-R000 · D+7 · F01 talking-head · 16 s* |
| Sinais | *Skip rate 10 p.p. acima da mediana; % assistido na mediana; envios/alcance 2× a mediana* |
| Retenção | *Queda forte em 0–1 s; curva estável depois* |
| Hipótese | *O 1º frame abria com o apresentador sem a palavra gigante; o gancho só aparecia em 0,8 s* |
| Decisão | *Remix A: mesmo corpo, palavra gigante já no frame 0, publicado como Trial Reel* |
| Registro | *Banco de Ganchos: gancho marcado “fraco no frame 0”; regra nova: palavra gigante visível desde o 1º frame* |

---
### ✅ Critério de pronto
- [ ] Primeiro post-mortem D+1 e D+7 feito com o template
- [ ] Mediana da conta calculada para comparação
- [ ] Decisão registrada para cada Reel publicado
- [ ] Matriz revisada com causas reais observadas na conta da OpenMind
