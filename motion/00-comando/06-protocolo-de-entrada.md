# 🛰️ Protocolo de Entrada de Conteúdo

> **Módulo:** 00 · Comando · **Status:** 🔵 Base pronta
> **Para que serve:** garantir que todo material novo (prompts, imagens, manuais, métricas, vídeos de referência) seja registrado, lido por inteiro e integrado no lugar certo, sem perder nada e sem bagunçar o que já foi decidido.
> **Depende de:** [Registro de Fontes](../12-referencias/00-registro-de-fontes.md) · **Alimenta:** todos os módulos · [Decisões & Changelog](05-decisoes-e-changelog.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Como mandar material

| Canal | Como | Bom para |
|---|---|---|
| **Chat** | cole o texto ou o link (Google Docs/Drive compartilhado como "qualquer pessoa com o link") | prompts, textos, links |
| **Anexo no chat** | anexe imagens, PDFs, prints | referências, prints de Insights |
| **GitHub `_entrada/`** | abra [`motion/_entrada/`](../_entrada/README.md) → *Add file → Upload files* → *Commit* → avise no chat | lotes de arquivos, assets de marca |
| **Pasta na nuvem** | link de pasta com acesso liberado | footage, SFX, trilhas (arquivos grandes) |

**Mensagem-modelo:**
```
Claude, nova fonte: [link / arquivo / "subi na _entrada"]
Tipo (opcional): [prompt | referência visual | marca | negócio | métricas | vendas | outro]
Prioridade: [alta | normal]
Observações: [o que vocês querem que eu tire disso]
```

## 2. O que o Claude faz com cada material (6 passos)

| # | Passo | Detalhe |
|---|---|---|
| 1 | **Registrar** | cria `FONTE-###` no [Registro de Fontes](../12-referencias/00-registro-de-fontes.md): data, tipo, origem, conteúdo |
| 2 | **Ler tudo** | texto inteiro, **cada imagem** analisada (paleta, materiais, luz, composição, o que faz parecer caro), vídeos quadro a quadro quando possível |
| 3 | **Classificar** | usa a tabela de roteamento abaixo |
| 4 | **Distribuir** | escreve nos documentos de destino, citando `(fonte: FONTE-###)`; prompts entram **palavra por palavra** em `06-fabrica-de-prompts/base/` (P7, P8…) |
| 5 | **Reconciliar** | resolve `[PREENCHER]` que a fonte responde; **conflito com decisão ativa vira `[VALIDAR]`**, nunca sobrescreve sozinho |
| 6 | **Reportar** | resumo no chat + entrada no [changelog](05-decisoes-e-changelog.md) (veja o modelo na seção 5) |

## 3. Tabela de roteamento

| Tipo de material | Vai para |
|---|---|
| Prompt / técnica de motion | `06-fabrica-de-prompts/base/P#` (original) → resumo, notas e, se for o caso, nova versão `openmind/OM-##` · técnicas para o [Motion System](../03-motion-system/01-tokens-de-movimento.md) · armadilhas para [Aprendizados Técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md) |
| Imagem de referência / moodboard | `assets/referencias-<fonte>/` + análise na [Galeria](../12-referencias/01-galeria-prompt-base.md) (ou galeria nova) |
| Asset de marca (logo, fonte, manual, paleta) | [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md) |
| Informação do negócio (oferta, preço, cliente, provas) | [Fundação](../01-fundacao/01-empresa-e-oferta.md) (01 a 04) |
| Estratégia de conteúdo, ganchos, formatos | [Motor Viral](../04-motor-viral/01-pilares-e-mix.md) · [Roteiro & Copy](../05-roteiro-e-copy/01-template-de-roteiro.md) |
| **Vídeos de referência (arquivos)** | [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md) (frames a cada 50 ms + transcrição + métricas) → dossiê no [molde](../14-estilo-mestre/dossies/_TEMPLATE/molde-dossie.md) em `14-estilo-mestre/dossies/` → atualizar o DNA (docs 01–09) e o [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) |
| Reels/vídeos de referência (só links) | [Dissecação de Virais](../12-referencias/02-dissecacao-de-virais.md); se der para baixar ou gravar a tela, tratar como arquivo (linha acima) |
| Métricas, prints de Insights | [Laboratório](../11-laboratorio/01-kpis-e-metas.md) · fichas em [Produções](../13-producoes/README.md) |
| Funil, scripts de DM/WhatsApp, ofertas | [Vendas](../10-vendas/01-funil-reel-para-venda.md) |
| Processos, ferramentas, equipe | [Produção](../07-producao/01-pipeline-e-aprovacoes.md) |
| Footage bruto, SFX, trilhas | [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md) (registro) + armazenamento externo (fora do git) |

## 4. Regras de ouro

1. **O original é sagrado.** A fonte é guardada como chegou; interpretações ficam nos documentos de destino.
2. **Nada se perde.** Se não couber em nenhum módulo, o Claude propõe um documento novo (e o adiciona ao mapa).
3. **Fonte nova não derruba decisão sozinha.** Conflito vira `[VALIDAR]` + registro em [Decisões](05-decisoes-e-changelog.md).
4. **Terceiros = estrutura, nunca cópia.** Texto, marca, layout e personagens de terceiros não entram nos vídeos da OpenMind.
5. **Privacidade.** Dados pessoais de clientes (LGPD), senhas e tokens não entram no repositório.
6. **Arquivos grandes fora do git.** Acima de ~50 MB (footage, masters), registrar o link no inventário.

## 5. Modelo de relatório de integração

```markdown
## FONTE-0XX integrada — <título>
- Recebido: <o quê, quantos arquivos/imagens>
- Integrado em: <doc> (<o que entrou>) · <doc> (…)
- [PREENCHER] resolvidos: <n> · Novos [VALIDAR]: <lista>
- Conflitos com decisões ativas: <D-0XX → proposta>
- Perguntas para vocês: <1–3 perguntas objetivas>
```

---
### ✅ Critério de pronto
- [ ] Equipe sabe os 4 canais de envio
- [ ] Toda fonte recebida tem ID no Registro de Fontes
- [ ] Nenhum material esperando há mais de 48 h em `_entrada/`
- [ ] Conflitos sempre registrados como `[VALIDAR]`, nunca sobrescritos em silêncio
