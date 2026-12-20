# 🛰️ Guia de Preenchimento

> **Módulo:** 00 · Comando · **Status:** 🔵 Base pronta
> **Para que serve:** as regras do jogo: como cada documento é escrito, marcado e preenchido, em que ordem e com quais comandos para o Claude.
> **Depende de:** — · **Alimenta:** todos os documentos da ÓRBITA
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Como a ÓRBITA é preenchida (resumo)

```
Você responde / manda material  →  Claude coloca no documento certo  →  marcadores somem  →  status sobe  →  progresso.py mostra o que falta
```

Você **não precisa editar arquivos**. Responda no chat (ou suba material em [`_entrada/`](../_entrada/README.md)); o Claude escreve, marca e registra.

## 2. Marcadores (o que cada um significa)

| Marcador | Quem resolve | Significado | Exemplo |
|---|---|---|---|
| `[PREENCHER: dica]` | OpenMind | Informação que só vocês têm | `Preço: [PREENCHER: valor e forma de pagamento]` |
| `[VALIDAR]` | OpenMind aprova | Proposta do Claude; vale como padrão até alguém aprovar ou trocar | paleta derivada da logo |
| `[VERIFICAR]` | Claude confere | Fato externo que muda com o tempo (specs e regras do Instagram) | `limite de 5 hashtags [VERIFICAR]` |

Para listar tudo que falta: `python3 -I motion/ferramentas/progresso.py --todo` (ou peça: *"Claude, o que falta preencher?"*).

## 3. Status dos documentos

| Status | Quando usar |
|---|---|
| 🔴 **Vazio** | Só a estrutura, aguardando informação |
| 🟡 **Em preenchimento** | Parte preenchida, ainda há `[PREENCHER]` importantes |
| 🔵 **Base pronta** | Pré-preenchido pelo Claude (prompt base + boas práticas); falta a OpenMind validar |
| 🟢 **Completo** | Sem `[PREENCHER]` críticos, `[VALIDAR]` resolvidos e "Critério de pronto" todo marcado |

## 4. Anatomia de um documento

```markdown
# <emoji do módulo> <Título>

> **Módulo:** NN · Nome · **Status:** 🔴/🟡/🔵/🟢
> **Para que serve:** uma frase
> **Depende de:** links · **Alimenta:** links
> **Dono(a):** nome · **Última revisão:** AAAA-MM-DD

…conteúdo (tabelas, checklists, campos)…

---
### ✅ Critério de pronto
- [ ] checagens objetivas
```

**Regras de escrita:** PT-BR direto; termos técnicos em inglês quando forem padrão do mercado (hook, beat sheet, match cut), com explicação no [Glossário](04-glossario.md). Conteúdo vindo de uma fonte cita a fonte: `(fonte: P4)`, `(fonte: FONTE-003)`. Linhas de exemplo levam *Exemplo* em itálico. Links sempre relativos.

## 5. Ordem recomendada — Sprint 0

| # | Passo | Documento | Como |
|---|---|---|---|
| 1 | Responder o kickoff (no mínimo as 11 essenciais) | [Kickoff](03-kickoff-questionario.md) | no chat, por IDs (K01, K02…) |
| 2 | Empresa & oferta | [01-empresa-e-oferta](../01-fundacao/01-empresa-e-oferta.md) | Claude preenche com K01–K09 |
| 3 | Avatar & público | [02-avatar-e-publico](../01-fundacao/02-avatar-e-publico.md) | K10–K14 |
| 4 | Posicionamento & voz | [03-posicionamento-e-voz](../01-fundacao/03-posicionamento-e-voz.md) | K15–K19 |
| 5 | Validar paleta, tipografia e símbolo | [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Universo 3D](../02-marca-visual/02-universo-3d.md) | K20–K25 + aprovar os `[VALIDAR]` |
| 6 | Enviar a logo com transparência real | [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md) | upload em `_entrada/` |
| 7 | Metas e capacidade | [Norte & Metas](01-norte-e-metas.md) | K29–K32 |
| 8 | Pilares e formatos | [Pilares & Mix](../04-motor-viral/01-pilares-e-mix.md) · [Formatos](../04-motor-viral/02-biblioteca-de-formatos.md) | validar as propostas |
| 9 | Stack e aprovadores | [Stack & Setup](../07-producao/03-stack-e-setup.md) · [Pipeline](../07-producao/01-pipeline-e-aprovacoes.md) | K33–K37 |
| 10 | Funil de vendas | [Funil](../10-vendas/01-funil-reel-para-venda.md) | K38–K41 |
| 11 | **Primeiro piloto** | [Produções](../13-producoes/README.md) | *"Claude, abre o OM-R001"* |

> Dá para produzir o piloto antes de tudo estar 🟢: com as 11 respostas essenciais do kickoff, o Claude já consegue montar o primeiro Reel. O resto refina com dados.

## 6. Comandos prontos para o Claude

| Você quer… | Diga |
|---|---|
| Preencher em lote | *"Claude, respostas do kickoff: K01 … / K02 … / K10 …"* |
| Preencher um documento | *"Claude, preenche o avatar com isto: …"* |
| Aprovar uma proposta | *"Claude, paleta aprovada"* ou *"aprovada, mas troca o acento por #…"* |
| Ver o que falta | *"Claude, o que falta no módulo 01?"* |
| Mandar material novo | *"Claude, nova fonte: [link/arquivo]. Integra no sistema."* |
| Produzir | *"Claude, abre o OM-R001: Reel talking-head sobre [tema], pilar [x], CTA [y]"* |
| Analisar | *"Claude, post-mortem do OM-R001 com estes números: …"* |

## 7. Regras de manutenção

- **Prompts base nunca são editados** (`06-fabrica-de-prompts/base/`). Mudanças viram versão OpenMind em `openmind/`.
- **Decisão tomada vai para o changelog** → [Decisões & Changelog](05-decisoes-e-changelog.md). Decisão registrada só muda com nova aprovação.
- **Documento novo** segue a anatomia acima, entra no mapa do [README](../README.md) e ganha um "Critério de pronto".
- **Material novo** sempre passa pelo [Protocolo de Entrada](06-protocolo-de-entrada.md), com um ID FONTE-###.
- **Fatos `[VERIFICAR]`** são revisados todo mês (as regras do Instagram mudam).

---
### ✅ Critério de pronto
- [ ] Dono(a) da ÓRBITA definido(a)
- [ ] Ordem da Sprint 0 aceita (ou ajustada)
- [ ] Equipe sabe usar os comandos da seção 6
- [ ] `progresso.py` rodado ao menos uma vez com o time
