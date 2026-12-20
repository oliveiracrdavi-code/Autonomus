# 🎬 Template de Brief

> **Módulo:** 07 · Produção · **Status:** 🔴 Vazio (template)
> **Para que serve:** o pedido de produção. É 1 página que transforma uma pauta em instruções sem ambiguidade para o roteiro e para os prompts.
> **Depende de:** [Pilares & Mix](../04-motor-viral/01-pilares-e-mix.md) · [Biblioteca de Formatos](../04-motor-viral/02-biblioteca-de-formatos.md) · [Avatar & Público](../01-fundacao/02-avatar-e-publico.md) · [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md) · [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md) · [Pipeline](01-pipeline-e-aprovacoes.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## Como usar
1. Copie o bloco da seção 1 para a seção **1 · Brief** da [ficha](../13-producoes/_TEMPLATE/ficha-de-producao.md) da produção.
2. Troque cada `«…»` (campo de **cada** produção; não conta como pendência da divisão).
3. Brief pronto = os 6 itens do checklist da seção 2 marcados. Só então o roteiro começa.

> 💬 Atalho: diga ao Claude *“abre brief para um Reel do pilar «X» sobre «tema»”*. Ele propõe o brief completo e você só aprova ou ajusta.

---

## 1. O brief (copie daqui)

```markdown
## Brief · «OM-R###» · «título de trabalho»

| Campo | Preenchimento |
|---|---|
| ID | «OM-R###» (ver 13-producoes/README.md) |
| Data do pedido → publicação | «AAAA-MM-DD» → «AAAA-MM-DD» |
| Pilar | «pilar» |
| Formato | «F##: nome do formato» |
| Prompt | OM-00 + «OM-01 / OM-02 / OM-03 / OM-05» |
| Objetivo no funil | «Descoberta / Consideração / Conversão» (um só) |
| Métrica principal | «ex.: envios por alcance / skip rate / palavras-chave» |
| Público | «qual perfil do avatar» |
| Mensagem única | «1 frase, ≤ 15 palavras» |
| Ganchos candidatos | 1. «…» · 2. «…» · 3. «…» |
| Palavra gigante / número do gancho | «≤ 2 palavras» |
| Objeto 3D herói (metáfora) | «objeto → o que significa» |
| CTA | «um único CTA» |
| Palavra-chave de DM | «PALAVRA» |
| Duração alvo | «15–30 s» |
| Tem fala? | «sim: footage «arquivo» / não: roteiro novo ajustado aos gestos» |
| Footage e assets | «links» |
| Referências | «IDs da galeria, do swipe file ou links» |
| Restrições | «o que evitar, claims proibidos, compliance» |
| Prazo | «AAAA-MM-DD» |
| Aprovadores | Gate 1: «nome» · Gate 2: «nome» · Gate 3: «nome» |
```

---

## 2. Brief pronto para roteiro?
- [ ] **Mensagem única** cabe em 1 frase. Se precisar de “e”, são 2 vídeos.
- [ ] **3 ganchos** diferentes entre si (categorias distintas do [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md))
- [ ] **Formato e prompt** definidos ([Biblioteca de Formatos](../04-motor-viral/02-biblioteca-de-formatos.md) e [Fábrica de Prompts](../06-fabrica-de-prompts/README.md))
- [ ] **Um CTA + palavra-chave** ([CTAs, DM & atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md))
- [ ] **Métrica principal** escolhida pelo objetivo de funil ([KPIs](../11-laboratorio/01-kpis-e-metas.md))
- [ ] **Nada sem fonte:** todo número, resultado ou nome de cliente vem da [Fundação](../01-fundacao/01-empresa-e-oferta.md) ou fica fora

---

## 3. Guia rápido dos campos

| Campo | Regra de ouro | Fonte |
|---|---|---|
| Palavra gigante | Precisa ser lida de imediato numa tela de celular; se não for, corte palavras | [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) |
| Objeto 3D | Tem que **significar** o tema (dinheiro → moedas/seta; IA → chip/grafo de nós; tempo → ampulheta) | P5, [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) |
| Tem fala? | Se tem, transcrever com timestamps e usar as palavras **exatas**. Se não tem, escrever um roteiro de 15–30 s no arco gancho → 3 batidas → CTA | P5 |
| Duração | 6 shots de ~2,4–2,6 s ≈ 15 s; com fala, segue o footage | P5, P4 |
| Objetivo no funil | 1 vídeo = 1 trabalho; não peça alcance e venda no mesmo CTA | [Funil](../10-vendas/01-funil-reel-para-venda.md) |

---

## 4. *Exemplo ilustrativo* (tema neutro: não é dado nem oferta da OpenMind)

| Campo | *Exemplo* |
|---|---|
| ID | *OM-R000 (exemplo)* |
| Data do pedido → publicação | *2027-01-04 → 2027-01-08* |
| Pilar | *Educação / autoridade* |
| Formato | *F01 · Talking-head com palavra atrás + 3D orbitando* |
| Prompt | *OM-00 + OM-01* |
| Objetivo no funil | *Descoberta* |
| Métrica principal | *Envios por alcance* |
| Público | *Perfil principal do avatar* |
| Mensagem única | *“Planejar a semana no domingo poupa a segunda-feira.”* |
| Ganchos candidatos | *1. “Sua segunda-feira começa no domingo.” · 2. “3 hábitos de quem nunca esquece nada.” · 3. “Pare de usar lista de tarefas assim.”* |
| Palavra gigante | *DOMINGO* |
| Objeto 3D herói | *Cards de tarefa de vidro que se reordenam sozinhos → organização* |
| CTA | *“Comenta SEMANA que eu te mando o checklist.”* |
| Palavra-chave de DM | *SEMANA* |
| Duração alvo | *~15 s (6 shots)* |
| Tem fala? | *Sim: footage gravado seguindo o guia de gravação* |
| Restrições | *Sem números de produtividade sem fonte* |
| Aprovadores | *Gate 1/2/3: diretor(a) criativo(a)* |

---
### ✅ Critério de pronto
- [ ] Template usado em 3 produções sem campo faltando
- [ ] Campos revistos depois do primeiro post-mortem
- [ ] Aprovadores padrão definidos
- [ ] Dono(a) do documento preenchido
