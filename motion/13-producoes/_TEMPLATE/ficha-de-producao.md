# 🎞️ Ficha de Produção · «OM-R###» · «título de trabalho»

> **Módulo:** 13 · Produções · **Status:** 🔴 Vazio (template)
> **Para que serve:** a ficha única de cada vídeo, do brief ao aprendizado. Copie a pasta `_TEMPLATE` para `13-producoes/OM-R###-slug/`.
> **Depende de:** [Template de Brief](../../07-producao/04-template-de-brief.md) · [Template de Roteiro](../../05-roteiro-e-copy/01-template-de-roteiro.md) · [Pipeline](../../07-producao/01-pipeline-e-aprovacoes.md) · **Alimenta:** [Post-mortem](../../11-laboratorio/02-post-mortem.md) · [Índice de Produções](../README.md) · [Hall da Fama](../../11-laboratorio/03-testes-e-hall-da-fama.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

Campos `«…»` = preenchimento desta produção.

---

## 0. Painel

| Campo | Valor |
|---|---|
| ID · Remix de | «OM-R###» · «— ou OM-R00X» |
| Status | «📝 Pauta» (fluxo em [Produções](../README.md#4-fluxo-de-status-campo-status-da-ficha)) |
| Formato · Prompt | «F##» · OM-00 + «OM-0#» |
| Versão atual | «v01» |
| Responsáveis | Direção: «nome» · Talento: «nome» · Social: «nome» |
| Datas | Pedido «…» · Gate 1 «…» · Gate 2 «…» · Gate 3 «…» · Publicação «…» |
| Masters (armazenamento externo) | «link da pasta» |

---

## 1. Brief
Cole aqui o bloco do [Template de Brief](../../07-producao/04-template-de-brief.md). Resumo obrigatório:

| Mensagem única | Gancho escolhido | CTA | Palavra-chave | Métrica principal |
|---|---|---|---|---|
| «…» | «…» | «…» | «…» | «…» |

---

## 2. Roteiro (6 shots)
Estrutura base do [P5](../../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md); ajuste ao formato. Nunca repita o mesmo movimento de texto em dois shots seguidos (P5).

| # | Tempo | Tipo | Fala exata | Palavra gigante | Objeto 3D (metáfora) | Movimento de texto | Transição | Legenda (1 linha, palavra destacada) | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | «0,0–2,5» | Gancho falando | «…» | «…» | — | «ex.: odômetro / slam» | «zoom-blur + streak» | «…» | «…» |
| S2 | «…» | 3D completo | «…» | «…» | «…» | «…» | «…» | «…» | «…» |
| S3 | «…» | Falando + órbita | «…» | — | «…» | «…» | «…» | «…» | «…» |
| S4 | «…» | 3D físico | «…» | «…» | «…» | «…» | «…» | «…» | «…» |
| S5 | «…» | Punch-in falando | «…» | «2 linhas» | — | «outline + wipe» | «…» | «…» | «…» |
| S6 | «…» | CTA 3D | «…» | «…» | «…» | «slam» | — | «…» | «clique no botão» |

- [ ] **Gate 1 aprovado** por «nome» em «data». Ajustes: «…»

---

## 3. Style frames (Gate 2 · STOP)
Entrega: 6 frames em resolução cheia (`OM-R###_v01_F1-4k.jpg` … `F6`) + contact sheet rotulada com uma linha por shot.

- [ ] Cada frame no momento com mais elementos na tela, revisado em tamanho cheio e em crops
- [ ] Sem clipping, highlights estourados, cor lavada, texto sobreposto, objetos grandes ou pequenos demais, nem texto de template perdido ([P1](../../06-fabrica-de-prompts/base/P1-launch-film-1m.md))
- [ ] Palavras não bloqueadas pelo apresentador, legendas legíveis, nada colidindo ([P4](../../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md))
- [ ] Palavra gigante lida de imediato numa tela de celular (P5)
- [ ] Elementos críticos dentro da [zona segura](../../07-producao/02-specs-instagram-e-render.md#2-zonas-seguras-reels-10801920)

| Frame | Ajuste pedido | Obrigatório / Sugestão | Status |
|---|---|---|---|
| «F#» | «o quê + onde + direção» | «…» | «⏳ / ✅» |

- [ ] **Gate 2 · STOP liberado** por «nome» em «data» (só agora começa a animação)

---

## 4. Beat sheet
Escrito **antes** de codar a animação ([P1](../../06-fabrica-de-prompts/base/P1-launch-film-1m.md)). Tokens em [Tokens de Movimento](../../03-motion-system/01-tokens-de-movimento.md).

| Tempo (s) | Shot | Evento | Movimento / token | SFX |
|---|---|---|---|---|
| «0,00» | S1 | «palavra gigante entra» | «slam · spring UI» | «impacto» |

---

## 5. Log de render

**Estimativa antes de começar:** «nº de frames» × «s/frame» × «amostras médias» ≈ «tempo» ([como calcular](../../07-producao/01-pipeline-e-aprovacoes.md#5-tempo-de-render-avisar-antes-de-começar))

| Versão | Data | O que mudou | Resolução | Tempo (estimado → real) | Arquivo | Observações |
|---|---|---|---|---|---|---|
| «v01» | «…» | «prévia 1/4 + contact sheets» | «540×960» | «…» | «…» | «…» |

```bash
# comandos usados nesta produção (para poder repetir)
«…»
```

---

## 6. Sound design ([OM-04](../../06-fabrica-de-prompts/openmind/OM-04-sound-design.md))

| Tempo | Momento na tela | Efeito (arquivo) | Observação |
|---|---|---|---|
| «s» | «…» | «…» | «…» |

- [ ] True peak ≤ −1 dBTP · nenhuma palavra mascarada · sem batida dupla, cauda abrupta ou drift ([P6](../../06-fabrica-de-prompts/base/P6-sound-design.md))
- [ ] Entregues: mix final + `«ID»_v##_sfx-only.wav` alinhado a 00:00

---

## 7. QC (Gate 3)

| Avaliador | Nota ([Scorecard](../../08-qualidade/01-scorecard.md)) | Itens da kill list ([Checklist](../../08-qualidade/02-checklist-qc.md)) |
|---|---|---|
| Claude | «__/100» | «0» |
| Humano: «nome» | «__/100» | «0» |

- [ ] ffprobe ok: resolução, fps, contagem de frames, áudio ([Specs](../../07-producao/02-specs-instagram-e-render.md#4-comandos-prontos))
- [ ] **Gate 3 liberado** por «nome» em «data» (≥ 85 e zero kill list · ≥ 95 = Padrão Insano)

---

## 8. Publicação

| Campo | Valor |
|---|---|
| Data e hora · link | «…» · «url» |
| Capa | «arquivo» (frame «s»; conferida no recorte 3:4) |
| Palavra-chave · UTM | «PALAVRA» · «utm_campaign=OM-R###» |
| Hashtags (até 5) · alt text | «…» · «…» |
| Trial Reel? · Colab? | «sim/não» · «@…» |

```text
«legenda final do post, exatamente como foi publicada»
```

---

## 9. Resultados

| Métrica | D+1 | D+7 | D+30 |
|---|---|---|---|
| Views · alcance · % não seguidores | | | |
| Skip rate · tempo médio · % assistido | | | |
| Envios · salvamentos · curtidas · comentários (/alcance) | | | |
| Seguidores · visitas ao perfil · cliques no link | | | |
| Palavras-chave · leads · vendas · receita | | | |

Leitura completa: [Post-mortem](../../11-laboratorio/02-post-mortem.md).

---

## 10. Aprendizados → destino

- Decisão: «Repetir / Remixar A·B·C / Arquivar» · Próxima ação: «…»
- [ ] [Hall da Fama](../../11-laboratorio/03-testes-e-hall-da-fama.md) (se entrou)
- [ ] [Swipe File](../../05-roteiro-e-copy/03-swipe-file.md) (gancho, roteiro ou legenda que funcionou)
- [ ] [Banco de Ganchos](../../04-motor-viral/03-banco-de-ganchos.md) (resultado do gancho registrado)
- [ ] [Aprendizados técnicos](../../06-fabrica-de-prompts/99-aprendizados-tecnicos.md) (bug ou solução de render nova)
- [ ] [Índice de Produções](../README.md) atualizado

---
### ✅ Critério de pronto
- [ ] Todas as seções preenchidas até Resultados D+7
- [ ] Os 3 gates registrados com nome e data
- [ ] Post-mortem D+7 feito e decisão registrada
- [ ] Índice de Produções atualizado com status e resultado-chave
