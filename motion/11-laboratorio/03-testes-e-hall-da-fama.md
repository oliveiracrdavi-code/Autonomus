# 📊 Testes & Hall da Fama

> **Módulo:** 11 · Laboratório · **Status:** 🔵 Base pronta (estrutura) · 🔴 sem dados ainda
> **Para que serve:** o motor de melhoria contínua: testes controlados para descobrir o que funciona e a galeria dos vencedores que viram molde.
> **Depende de:** [Post-mortem](02-post-mortem.md) · [KPIs & Metas](01-kpis-e-metas.md) · **Alimenta:** [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) · [Biblioteca de Formatos](../04-motor-viral/02-biblioteca-de-formatos.md) · [Swipe File](../05-roteiro-e-copy/03-swipe-file.md) · [Calendário Editorial](../09-distribuicao/01-calendario-editorial.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Método de teste

1. **Uma variável por vez:** gancho, capa, duração, CTA, formato, horário, tipografia.
2. **Trial Reels:** o Instagram mostra o Reel primeiro para quem não segue. Serve para testar ganchos sem gastar a audiência [VERIFICAR disponibilidade na conta].
3. **Comparar o comparável:** mesma faixa de alcance, mesmo formato, mesma janela (D+7).
4. **Regra de decisão:** vence a variante com métrica principal ≥ 15% melhor e repetida em ≥ 2 rodadas; o resto é **inconclusivo**, não “perdeu” **[VALIDAR]**.
5. **Registrar sempre**, inclusive o inconclusivo.

**Template de hipótese:**
> **Se** «mudança», **então** «métrica» vai «subir/cair», **porque** «razão».

---

## 2. Backlog de testes

Os testes T-001 a T-007 são propostas iniciais do Claude **[VALIDAR]**.

| ID | Hipótese | Variável | A × B | Métrica | Método | Status | Resultado | Decisão |
|---|---|---|---|---|---|---|---|---|
| T-001 | Se o gancho abre com **número em odômetro**, o skip rate cai, porque o número promete algo concreto | Gancho | odômetro × palavra em slam | Skip rate ↓ | Trial Reels | 💡 ideia | — | — |
| T-002 | Se a palavra gigante fica **atrás da cabeça**, a retenção sobe, porque cria profundidade e estranheza | Composição | com × sem palavra atrás | Skip rate · % assistido | Trial Reels | 💡 ideia | — | — |
| T-003 | Se o Reel tem **~15 s (6 shots)**, o % assistido sobe sem perder tempo médio | Duração | 15 s × 25–30 s | % assistido · tempo médio | Mesmo tema em 2 cortes | 💡 ideia | — | — |
| T-004 | Se o CTA é **“comenta PALAVRA”**, geramos mais leads do que com “link na bio” | CTA | comentário × link | Leads | Alternar semana a semana | 💡 ideia | — | — |
| T-005 | Se a palavra gigante usa o **modo Impacto (Anton)**, o skip rate cai em relação ao modo Premium (Inter Tight) | Tipografia | Anton × Inter Tight Black | Skip rate | Trial Reels | 💡 ideia | — | — |
| T-006 | Se o final faz **loop perfeito** com o 1º frame, o tempo médio sobe por causa dos replays | Final | loop × end card | Tempo médio | 2 Reels pareados | 💡 ideia | — | — |
| T-007 | Se o tema é contado em **Full 3D**, os envios sobem em relação ao talking-head | Formato | F02 × F01 | Envios/alcance | Mesmo roteiro | 💡 ideia | — | — |
|  | [PREENCHER: próximos testes vindos dos post-mortems] |  |  |  |  |  |  |  |

Status: 💡 ideia · ▶️ rodando · ✅ concluído · ⚪ inconclusivo

---

## 3. 🏆 Hall da Fama

**Critério de entrada [VALIDAR]:** top 10% da conta em views **ou** envios/alcance **ou** vendas atribuídas; **ou** score QC ≥ 95 (“Padrão Insano”) com desempenho acima da mediana.

| ID | Link | Data | Formato | Views | % assistido | Envios/alcance | Vendas | Por que funcionou | Elementos reutilizáveis (gancho · objeto · transição · CTA) |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | *aguardando os primeiros vencedores* | — |

---

## 4. Regras de remix [VALIDAR]

| Regra | Como |
|---|---|
| ⏱️ Prazo | Todo vencedor é remixado em **até 14 dias** |
| **Remix A** | Gancho novo, mesmo corpo |
| **Remix B** | Mesmo gancho, formato novo (talking-head → full 3D; Reel → carrossel via [OM-05](../06-fabrica-de-prompts/openmind/OM-05-carrossel-e-stills.md)) |
| **Remix C** | Mesmo tema, próximo nível (“Parte 2”) |
| 🚫 Nunca | Repostar idêntico (o Instagram favorece conteúdo original) |
| 💰 Impulsionar | Vencedor com vendas **e** score ≥ 95 vira candidato a anúncio, com layout já dentro da zona segura de Ads ([Specs](../07-producao/02-specs-instagram-e-render.md)) |

---

## 5. Mural de padrões: o que já sabemos que funciona

Só entra com evidência (IDs). Confiança: 🟥 baixa (1 caso) · 🟨 média (2–3 casos) · 🟩 alta (4+ casos ou teste A/B vencido).

| Padrão | Evidência (IDs) | Confiança | Onde virou regra |
|---|---|---|---|
| [PREENCHER: primeiro padrão confirmado] | — | — | — |

---
### ✅ Critério de pronto
- [ ] Regra de decisão e critério do Hall da Fama validados
- [ ] Primeiros 3 testes rodados e registrados
- [ ] Hall da Fama com ≥ 3 entradas
- [ ] Mural com ≥ 3 padrões de confiança média ou alta
- [ ] Regras de remix aplicadas a pelo menos 1 vencedor
