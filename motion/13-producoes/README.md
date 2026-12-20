# 🎞️ Produções

> **Módulo:** 13 · Produções · **Status:** 🔵 Base pronta
> **Para que serve:** a biblioteca de projetos. Cada vídeo da ÓRBITA tem uma pasta com ficha, código das cenas, versões e aprendizados.
> **Depende de:** [Pipeline & Aprovações](../07-producao/01-pipeline-e-aprovacoes.md) · [Template de Brief](../07-producao/04-template-de-brief.md) · **Alimenta:** [Post-mortem](../11-laboratorio/02-post-mortem.md) · [Testes & Hall da Fama](../11-laboratorio/03-testes-e-hall-da-fama.md) · [Calendário Editorial](../09-distribuicao/01-calendario-editorial.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. IDs

| Prefixo | Tipo | Exemplo de pasta |
|---|---|---|
| `OM-R###` | Reel (9:16) | `OM-R001-domingo-planeja-a-semana` *(exemplo)* |
| `OM-C###` | Carrossel (4:5 / 3:4) | `OM-C001-…` |
| `OM-L###` | Launch film (16:9 + cortes) | `OM-L001-…` |
| `OM-S###` | Sequência de stories | `OM-S001-…` |

- Numeração **sequencial por tipo**, nunca reutilizada (vídeo arquivado guarda o número).
- Slug em kebab-case, sem acento, com até 5 palavras.
- Um remix ganha **ID novo** e aponta para o original na ficha (`Remix de: OM-R00X`).

---

## 2. Abrir uma produção

```bash
cd motion/13-producoes
cp -r _TEMPLATE OM-R001-slug
mkdir -p OM-R001-slug/cenas OM-R001-slug/frames OM-R001-slug/render
```
Depois: preencher a seção 1 da ficha com o [brief](../07-producao/04-template-de-brief.md) e adicionar uma linha ao índice abaixo.

> 💬 Atalho: *“Claude, abre a produção OM-R001 sobre «tema»”*. O Claude cria a pasta, a ficha e a linha do índice.

---

## 3. Estrutura de uma pasta

```text
OM-R001-slug/
├── ficha-de-producao.md   ← fonte única da verdade da produção (vai para o git)
├── cenas/                 ← HTML/CSS/JS das cenas e scripts de render (vai para o git) [VALIDAR]
├── frames/                ← frames JPEG/PNG renderizados (fica fora do git)
└── render/                ← MP4, WAV, contact sheets, capas (fica fora do git)
```

- Masters, footage e WAV vão para o armazenamento externo ([Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md)), e o link fica na ficha.
- Versões: `v01`, `v02`… a cada render entregue para revisão. Uma versão aprovada nunca é sobrescrita ([Specs](../07-producao/02-specs-instagram-e-render.md#5-nomes-de-arquivo)).

---

## 4. Fluxo de status (campo **Status** da ficha)

```text
📝 Pauta → 📄 Brief → ✍️ Roteiro → ✅ Gate 1 → 🎥 Gravação* → 🖼️ Style frames → 🛑 Gate 2
→ 🎞️ Animação → 🔊 Som → 🔬 QC → ✅ Gate 3 → 🚀 Publicado → 📊 Analisado (D+7)
→ 🏆 Hall da Fama  |  ♻️ Remix  |  🗄️ Arquivado                      (*só talking-head)
```

---

## 5. Índice de produções

Atualize a cada mudança de status (o Claude faz isso quando opera a produção).

| ID | Título | Formato | Pilar | Status | Score QC | Publicado em | Link | Resultado-chave (D+7) |
|---|---|---|---|---|---|---|---|---|
| — | *nenhuma produção ainda* | — | — | — | — | — | — | — |

---

## 6. Regras
1. Uma pasta por peça; a ficha é obrigatória desde a pauta.
2. Nada é animado sem Gate 2 registrado na ficha ([Pipeline](../07-producao/01-pipeline-e-aprovacoes.md)).
3. Toda produção publicada recebe post-mortem D+1 e D+7.
4. Uma produção cancelada é **arquivada** com o motivo, nunca apagada.

---
### ✅ Critério de pronto
- [ ] Primeira produção aberta a partir do `_TEMPLATE`
- [ ] Índice atualizado a cada mudança de status
- [ ] Local externo para masters definido e linkado
- [ ] `.gitignore` conferido: `frames/` e `render/` fora do git
