# 🔬 Scorecard — Padrão de Qualidade ÓRBITA

> **Módulo:** 08 · Qualidade · **Status:** 🔵 Base pronta
> **Para que serve:** Dar uma nota objetiva de 0 a 100 a cada vídeo antes de publicar, e só deixar sair o que está no padrão insano.
> **Depende de:** [Checklist QC & Kill List](02-checklist-qc.md) · [Tokens de Movimento](../03-motion-system/01-tokens-de-movimento.md) · [Arquitetura de Retenção](../04-motor-viral/04-arquitetura-de-retencao.md) · **Alimenta:** [Pipeline (Gate 3)](../07-producao/01-pipeline-e-aprovacoes.md) · [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md) · [Testes & Hall da Fama](../11-laboratorio/03-testes-e-hall-da-fama.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · [P6](../06-fabrica-de-prompts/base/P6-sound-design.md)

---

> 🎨 **Antes de pontuar:** o vídeo precisa passar no [Padrão "nada simples"](../14-estilo-mestre/08-padrao-nada-simples.md), que é eliminatório (D-015). Se reprovar lá, volta para a produção sem nota.

## 1. Como funciona

1. **Claude avalia** com frames, contact sheets e o [checklist](02-checklist-qc.md), e escreve uma justificativa por critério.
2. **Um humano avalia** sem ver a nota do Claude.
3. **Diferença maior que 10 pontos no total** → discutir critério a critério antes de decidir.
4. **Enquanto não houver consenso, vale a menor nota.**
5. **Qualquer item da kill list bloqueia a publicação**, seja qual for a nota (seção "Kill List" do [checklist](02-checklist-qc.md)).

---

## 2. Faixas de decisão

| Nota | Decisão |
|---|---|
| < 70 | 🔁 **Refazer** — volta para o roteiro ou para os style frames |
| 70–84 | 🛠️ **Ajustar e reavaliar** |
| ≥ 85 | ✅ **Publicar** (Gate 3), com zero itens da kill list |
| ≥ 95 | 💎 **Padrão Insano** — candidato a impulsionamento e ao [Hall da Fama](../11-laboratorio/03-testes-e-hall-da-fama.md) |

---

## 3. Os 9 critérios

| # | Critério | Peso | Pergunta-chave |
|---|---|---|---|
| 1 | Gancho (0–3 s) | **20** | Alguém que não conhece a OpenMind para de rolar? |
| 2 | Retenção & ritmo | **15** | Existe algum segundo em que dá vontade de sair? |
| 3 | Clareza (uma ideia por shot) | **10** | Dá para entender sem som e em uma frase? |
| 4 | Qualidade visual (3D, materiais, luz) | **15** | Parece feito por um estúdio caro? |
| 5 | Motion | **10** | Tudo tem física, nada está morto, nada é genérico? |
| 6 | Tipografia & legibilidade no celular | **10** | Lê na hora, numa tela pequena? |
| 7 | Som | **5** | O som dá peso ao movimento sem roubar a cena? |
| 8 | Consistência de marca | **5** | É inconfundivelmente OpenMind? |
| 9 | CTA & conversão | **10** | Está claro o que fazer depois, e isso leva a uma venda? |
| | **Total** | **100** | |

### Descritores (0 · metade · cheio)

| Critério | 0 pts | Metade | Cheio |
|---|---|---|---|
| **1. Gancho (20)** | Primeiro frame vazio, logo ou intro lenta; nada aterrissa em 0,6 s | Gancho claro, mas visual genérico ou promessa vaga | Algo aterrissa em 0,2–0,6 s (P5); palavra ou número gigante legível na hora; visual + texto + fala alinhados; promessa clara até 3 s |
| **2. Retenção & ritmo (15)** | Shots longos sem mudança, frames vazios, CTA antes do valor | Ritmo ok, com 1–2 trechos mortos | Troca de shot a cada 2–3 s (P4); nada espera em frame vazio (P5); loop aberto até o payoff; o final volta para o começo |
| **3. Clareza (10)** | Parágrafos, várias ideias, texto demais | Compreensível, mas com excesso | 1 ideia por shot; entende-se sem som; a mensagem única do brief cabe em 1 frase |
| **4. Qualidade visual (15)** | Ícones chapados, 3D "plástico" sem luz, halos retangulares, banding | 3D correto, mas sem rim light, sombra de contato ou atmosfera | Vidro/gloss com reflexos de estúdio, rim light, brilho interno, sombra de contato e atmosfera (raios, poeira, grain, vinheta) (P3, P5) |
| **5. Motion (10)** | Movimento linear, "sobe e aparece" genérico, coisas paradas | Molas certas, mas repetitivas | Molas com overshoot, física em toda entrada, nada morto, vocabulário de texto sem repetição consecutiva, transições desenhadas (P1, P5) |
| **6. Tipografia (10)** | Texto cortado, legenda sobre o rosto, fora da zona segura | Legível, mas com hierarquia confusa | Palavra gigante lida na hora no celular; legenda de 1 linha sempre na mesma posição; zonas seguras respeitadas; PT-BR impecável (P4, P5) |
| **7. Som (5)** | Clipping, efeito mascarando a fala, áudio fora de sincronia | Mix ok, mas efeitos genéricos ou em excesso | P6 completo: sync no frame certo, clareza, ≤ −1 dBTP; sem os efeitos, o movimento perde peso |
| **8. Marca (5)** | Cor fora da paleta, logo distorcida, cara de outra marca | Paleta certa, mas sem os códigos da marca | Tokens de cor e tipo, códigos da marca (anel, estrela, glow), assinatura no end card |
| **9. CTA & conversão (10)** | Sem CTA, ou CTA confuso ou múltiplo | CTA presente, mas genérico ou desligado do funil | 1 CTA claro, ligado ao estágio do funil (palavra-chave, DM, link); end card com interação ("Seguir" → "Seguindo ✓"); legenda do post alinhada |

---

## 4. Ficha de avaliação (copiar para a ficha de produção)

**Produção:** [PREENCHER: ID, ex. OM-R001] · **Versão avaliada:** [PREENCHER: v01] · **Data:** [PREENCHER]

| Critério | Peso | Claude | Humano | Consenso | Observação |
|---|---|---|---|---|---|
| 1. Gancho (0–3 s) | 20 | | | | |
| 2. Retenção & ritmo | 15 | | | | |
| 3. Clareza | 10 | | | | |
| 4. Qualidade visual | 15 | | | | |
| 5. Motion | 10 | | | | |
| 6. Tipografia & legibilidade | 10 | | | | |
| 7. Som | 5 | | | | |
| 8. Consistência de marca | 5 | | | | |
| 9. CTA & conversão | 10 | | | | |
| **Total** | **100** | | | | |

- [ ] Zero itens da kill list ([checklist](02-checklist-qc.md))
- **Decisão:** ☐ Refazer · ☐ Ajustar · ☐ Publicar · ☐ Padrão Insano
- **O que não deu para fazer** (dito com clareza, regra do P4): [PREENCHER]

---

## 5. Calibração

- A cada **10 vídeos publicados**, compare nota × resultado (skip rate, % assistido, envios por alcance, vendas) no [Laboratório](../11-laboratorio/01-kpis-e-metas.md).
- Se vídeos com nota alta performam mal (ou o contrário), ajuste os pesos [VALIDAR] e registre a mudança em [Decisões & Changelog](../00-comando/05-decisoes-e-changelog.md).

| Calibração | Vídeos | Correlação nota × resultado | Ajuste feito |
|---|---|---|---|
| #1 | [PREENCHER: OM-R001 a OM-R010] | [PREENCHER] | [PREENCHER] |

---
### ✅ Critério de pronto
- [ ] Pesos aprovados pela direção criativa
- [ ] Primeiro vídeo avaliado por Claude + humano, com a ficha preenchida
- [ ] Faixas de decisão incorporadas ao Gate 3 do [pipeline](../07-producao/01-pipeline-e-aprovacoes.md)
- [ ] Primeira calibração (após 10 vídeos) registrada
