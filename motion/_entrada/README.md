# 🛰️ Caixa de Entrada: mande tudo por aqui

> **Módulo:** 00 · Comando · **Status:** 🔵 Base pronta
> **Para que serve:** porta de entrada de todo conteúdo novo (vídeos de referência, prompts, imagens, dados, aprendizados) que vai enriquecer a arquitetura.
> **Depende de:** [Protocolo de Entrada](../00-comando/06-protocolo-de-entrada.md) · **Alimenta:** [Registro de Fontes](../12-referencias/00-registro-de-fontes.md) · todos os módulos
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

---

## Como mandar

| Você tem… | Faça assim | O que o Claude faz |
|---|---|---|
| **Vídeos de referência** (Reels, anúncios, gravações de tela) | Anexe na conversa **ou** coloque aqui em `_entrada/videos/`. Ficam fora do git: guarde os originais no Drive | Roda o [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md): frames a cada 50 ms, transcrição, métricas. Escreve um **dossiê** no molde do [Estilo Mestre](../14-estilo-mestre/README.md) e atualiza o DNA |
| **Prompt novo** (Google Doc, texto) | Cole o link público ou o texto na conversa | Registra como P7, P8…, cria a versão OpenMind se fizer sentido e atualiza a [Fábrica](../06-fabrica-de-prompts/README.md) |
| **Imagens** (referências, prints, logos) | Anexe ou coloque em `_entrada/imagens/` | Mede a paleta, cataloga e analisa na galeria |
| **Dados** (métricas de posts, vendas) | Print, CSV ou texto | Alimenta o [Laboratório](../11-laboratorio/01-kpis-e-metas.md) |
| **Respostas do Kickoff** | Responda as perguntas K01–K45 | Preenche a [Fundação](../01-fundacao/01-empresa-e-oferta.md) e troca os `[PREENCHER]` |

**Comando pronto:** *"Claude, integra o que mandei na caixa de entrada seguindo o protocolo."*

## Regras de ouro
- ❌ **Nunca** mande dados pessoais de clientes (CPF, telefone, e-mail, conversas): LGPD.
- ❌ **Nunca** mande senhas, tokens ou chaves de API.
- ⚠️ Arquivos acima de ~50 MB ficam **fora do git**: o Claude processa e guarda só o que interessa (frames-chave, medidas, dossiê).
- ✅ Diga **de onde veio** (link, @ do criador, data) e **por que importa**: isso vai para o [Registro de Fontes](../12-referencias/00-registro-de-fontes.md).

## Estado atual
| Lote | Recebido em | O que era | Status | Resultado |
|---|---|---|---|---|
| FONTE-001 | 2026-12-19 | Google Doc de prompts base (6 prompts + 10 imagens) | ✅ Integrado | [Fábrica de Prompts](../06-fabrica-de-prompts/README.md) · [Galeria](../12-referencias/01-galeria-prompt-base.md) |
| FONTE-002 | 2026-12-19 | Logo OpenMind | ✅ Integrado (⚠️ falta o PNG com alpha) | [Brand Bible](../02-marca-visual/01-brand-bible.md) |
| FONTE-004 | 2026-12-19 | 16 gravações de tela de Reels (viralização + motion) | ✅ Integrado | [Estilo Mestre](../14-estilo-mestre/README.md) |
| FONTE-005 | — | [PREENCHER: próximo lote] | ⏳ | — |

---
### ✅ Critério de pronto
- [ ] Todo lote recebido aparece na tabela "Estado atual" e no Registro de Fontes
