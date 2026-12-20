# 💰 CTAs, DM & Atribuição

> **Módulo:** 10 · Vendas · **Status:** 🔵 Base pronta
> **Para que serve:** padronizar o pedido de ação no fim de cada vídeo, automatizar a conversa que ele gera e provar qual Reel trouxe qual venda.
> **Depende de:** [Funil Reel → Venda](01-funil-reel-para-venda.md), [Posicionamento & Voz](../01-fundacao/03-posicionamento-e-voz.md), [Interações & UI Viva](../03-motion-system/04-interacoes-e-ui-viva.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md), [Template de Brief](../07-producao/04-template-de-brief.md), [Playbook de Publicação](../09-distribuicao/02-playbook-de-publicacao.md), [KPIs & Metas](../11-laboratorio/01-kpis-e-metas.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

## 1. Regras de CTA

1. **Um CTA por vídeo.** Dois pedidos valem zero.
2. **CTA coerente com o estágio** do vídeo ([Funil](01-funil-reel-para-venda.md) §3).
3. **Três camadas iguais:** falado + texto em tela + legenda (última linha) e comentário fixado.
4. **CTA só depois do valor.** Pedir antes de entregar derruba a retenção.
5. **End card animado:** um objeto 3D aterrissa e o cursor clica num botão que muda de estado: *"a cursor clicks a button that changes state (for example Follow → Following ✓)"* (fonte: [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md)). No Reel de 6 shots, o último shot é o CTA, com *"PART 2"-style title slam* e botão de vidro clicado pelo cursor (fonte: [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)). Em PT-BR: **"Seguir" → "Seguindo ✓"**.

## 2. Biblioteca de CTAs

| Estágio | CTA falado | Texto em tela (≤ 3 palavras) | Tratamento em motion | Métrica que mede |
|---|---|---|---|---|
| Descoberta | "Segue pra ver a parte 2." | PARTE 2 → | Title slam "PARTE 2" + botão "Seguir" → "Seguindo ✓" ([P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)) | Seguidores por alcance |
| Descoberta | "Salva pra não esquecer." | SALVA ISSO | Ícone de salvar em vidro que se preenche com mola, variação do *"heart fills with a particle burst"* ([P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md)) | Salvamentos por alcance |
| Descoberta | "Manda pra quem precisa ver isso." | MANDA PRA ALGUÉM | Ícone de envio de vidro voando para fora do quadro | Envios por alcance |
| Descoberta | "Comenta qual você faria primeiro: 1, 2 ou 3." | 1, 2 OU 3? | Chips numerados que pulsam em sequência | Comentários por alcance |
| Consideração | "Comenta GUIA que eu te mando no direct." | COMENTA "GUIA" | Barra de comentário de vidro digitando a palavra sozinha; o cursor clica em enviar | Comentários com palavra-chave |
| Consideração | "O link tá na bio." | LINK NA BIO | Cursor em curva clica no avatar do perfil | Cliques no link |
| Decisão | "Chama no direct com a palavra QUERO." | DIRECT: QUERO | Notificação de DM caindo com mola e ícone estourando um tempo depois: *"Notifications and toasts drop in on a bouncy spring, the icon pops a beat later"* ([P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md)) | DMs com palavra-chave |
| Decisão | "As vagas fecham dia [data]." **Só se for verdade.** | FECHA [DATA] | Timer correndo: *"timers tick"* ([P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md)) | Cliques, vendas |
| Decisão | "Fala com a gente no WhatsApp." | FALA COM A GENTE | Balão de conversa genérico de vidro (sem logo de terceiros) | Leads no WhatsApp |
| Pós-venda | "Marca a gente no seu resultado." | MARCA A @[PREENCHER] | Chip com @ pousando no anel orbital | Menções, depoimentos |

Palavras-chave oficiais da OpenMind: [PREENCHER: lista, ex. GUIA, QUERO, …]. Regras de texto em tela: [Posicionamento & Voz](../01-fundacao/03-posicionamento-e-voz.md) §9.

## 3. Automação de DM (comentário → DM)

Ferramenta: [PREENCHER: plataforma de automação que use a API oficial da Meta, ex. ManyChat ou equivalente]. Respeitar as regras de mensagens da Meta (janela de resposta, proibição de spam) [VERIFICAR política atual].

| Passo | Gatilho | Mensagem (modelo) |
|---|---|---|
| 0 | Comentário com a palavra-chave exata no Reel `OM-R###` | Resposta pública, com variações para não parecer robô: "Te mandei no direct!" |
| 1: entrega + permissão | Imediato | "Oi, [nome]! Aqui está o [material] que você pediu: [link com UTM]. Posso te mandar mais 2 dicas sobre [tema] por aqui?" |
| 2: valor + qualificação | Se respondeu "sim" | "[Dica curta]. Me conta: hoje, qual é seu maior desafio com [tema]? A) [opção] B) [opção] C) outro" |
| 3: oferta | Se a resposta indica fit | "[Oferta em 1 linha] + [prova real] + [link ou WhatsApp]" |
| Follow-up | Sem resposta em 24–48 h [VALIDAR] | **Um** lembrete curto. Nunca mais de um. |
| Saída | A qualquer momento | "Se não quiser mais receber mensagens, é só responder SAIR." |

Textos finais: [PREENCHER]. Tom: [Posicionamento & Voz](../01-fundacao/03-posicionamento-e-voz.md).

## 4. Scripts de WhatsApp

| Etapa | Objetivo | Modelo |
|---|---|---|
| Abertura | Contexto da origem | "Oi, [nome]! Vi que você veio pelo vídeo sobre [tema]. Posso te fazer 3 perguntas rápidas pra te indicar o melhor caminho?" |
| Qualificação | Verificar fit | [PREENCHER: 3 perguntas] |
| Oferta | Proposta | [PREENCHER] |
| Objeções | Responder com prova | Usar [Empresa & Oferta](../01-fundacao/01-empresa-e-oferta.md) §8 |
| Fechamento | Pagamento | [PREENCHER] |
| Pós-venda | Depoimento | "Que bom que deu certo! Topa gravar 30 s contando o resultado? Só publicamos com sua autorização por escrito." |

**Truque de atribuição:** um link `wa.me` com mensagem pré-preenchida por Reel identifica a origem sem precisar perguntar:

```text
https://wa.me/55[DDD][NÚMERO]?text=Oi!%20Vim%20do%20v%C3%ADdeo%20OM-R001
```

Número: [PREENCHER].

## 5. Atribuição: qual Reel vendeu

**Regra 1: uma palavra-chave por Reel** (ou por campanha), registrada na [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md).

**Regra 2: UTM em todo link.**

| Origem | utm_source | utm_medium | utm_campaign | utm_content |
|---|---|---|---|---|
| Link enviado pela DM de um Reel | instagram | reel | OM-R001 | gancho-a / gancho-b |
| Stories | instagram | stories | OM-S001 | sticker-link |
| Link da bio | instagram | bio | bio-[mês-ano] | — |
| Carrossel | instagram | carrossel | OM-C001 | — |

```text
https://[PREENCHER-dominio]/oferta?utm_source=instagram&utm_medium=reel&utm_campaign=OM-R001&utm_content=gancho-a
```

> O link da bio é o mesmo para todos os Reels. Por isso a atribuição por Reel depende da palavra-chave de DM e do link `wa.me` pré-preenchido.

**Regra 3: atribuição declarada.** Perguntar "Como você conheceu a OpenMind?" no checkout ou no WhatsApp, com a opção "Vídeo no Instagram: qual?".

**Planilha de rastreamento**

| ID | Data | Palavra-chave | Comentários c/ palavra | DMs | Leads | Vendas | Receita (R$) | Receita por mil views | Observação |
|---|---|---|---|---|---|---|---|---|---|
| OM-R001 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | — |

Consolidação semanal em [KPIs & Metas](../11-laboratorio/01-kpis-e-metas.md).

## 6. Compliance

> Não é aconselhamento jurídico. Validar com advogado(a) [VERIFICAR].

| Regra | O que significa na prática |
|---|---|
| **LGPD** (Lei 13.709/2018) | Pedir permissão antes de continuar a conversa de marketing; dizer para que o dado será usado; oferecer saída ("responda SAIR"); não pedir dado sensível por DM; guardar a lista de leads com acesso restrito. |
| **CONAR** | Parceria paga, permuta ou publi de influenciador identificada como publicidade (#publi ou o rótulo de parceria paga do Instagram) [VERIFICAR guia atual do CONAR]. |
| **CDC** (Lei 8.078/1990) | Nada de promessa enganosa (art. 37); "últimas vagas", prazo e escassez só se forem reais; preço e condições claros; "resultado garantido" só com garantia formal. |
| **Depoimentos** | Só com autorização por escrito; resultado fora da média sinalizado como individual. |

---

### ✅ Critério de pronto
- [ ] Lista oficial de palavras-chave definida.
- [ ] Automação de DM configurada e testada ponta a ponta com conta secundária.
- [ ] Scripts de WhatsApp finalizados e link `wa.me` pronto com o número real.
- [ ] Convenção de UTM aplicada no primeiro Reel publicado.
- [ ] Planilha de rastreamento com o primeiro Reel registrado.
- [ ] Revisão de compliance feita por quem aprova claims.
