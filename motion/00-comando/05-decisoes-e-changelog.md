# 🛰️ Decisões & Changelog

> **Módulo:** 00 · Comando · **Status:** 🔵 Base pronta
> **Para que serve:** a memória oficial da ÓRBITA: o que foi decidido, por quê e quando. Decisão registrada só muda com nova aprovação.
> **Depende de:** — · **Alimenta:** todos os documentos · [CLAUDE.md](../CLAUDE.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Registro de decisões

| ID | Data | Decisão | Motivo | Status |
|---|---|---|---|---|
| D-001 | 2026-12-19 | Criar a **ÓRBITA** como divisão de motion em `motion/`, com 14 módulos (00–13) | Pedido da OpenMind: um sistema completo, preenchível e executável pelo Claude | ✅ Ativa |
| D-002 | 2026-12-19 | Adotar o documento *Premium Animations — Zane Hoyer* (6 prompts + 10 imagens) como base técnica → [FONTE-001](../12-referencias/00-registro-de-fontes.md) | Padrão de qualidade de referência definido pela OpenMind | ✅ Ativa |
| D-003 | 2026-12-19 | Prompts base preservados palavra por palavra em `base/`; adaptações só em `openmind/` | Rastreabilidade: sempre dá para voltar ao original | ✅ Ativa |
| D-004 | 2026-12-19 | Paleta OpenMind derivada da logo (tokens `om.*`) | A logo é a única fonte visual oficial até agora → [Brand Bible](../02-marca-visual/01-brand-bible.md) | ⏳ VALIDAR |
| D-005 | 2026-12-19 | Tipografia proposta: Inter Tight · Inter · Anton · Instrument Serif | Gratuitas (OFL), cobrem acentos do PT-BR, renderizam em código, Canva e Figma | ⏳ VALIDAR |
| D-006 | 2026-12-19 | Símbolo herói = o orbe da logo (vidro + estrela de 4 pontas + anel orbital) | Coerência total entre logo e vídeos → [Universo 3D](../02-marca-visual/02-universo-3d.md) | ⏳ VALIDAR |
| D-007 | 2026-12-19 | Formato principal: Reels 9:16 com master 4K (2160×3840) e entrega 1080×1920 | Instagram é o canal; o master 4K permite recortes e reuso | ✅ Ativa |
| D-008 | 2026-12-19 | Gate 2 obrigatório: 6 style frames + contact sheet aprovados antes de animar | Regra de todos os prompts base; evita o retrabalho mais caro | ✅ Ativa |
| D-009 | 2026-12-19 | Mínimo de 85/100 no [Scorecard](../08-qualidade/01-scorecard.md) para publicar; ≥ 95 = Padrão Insano | Torna "qualidade insana" mensurável | ✅ Ativa |
| D-010 | 2026-12-19 | Renders e frames fora do git (`render/`, `frames/` no `.gitignore`) | Arquivos grandes; masters vão para [PREENCHER: armazenamento] | ✅ Ativa |
| D-011 | 2026-12-19 | Imagens de referência salvas como JPEG q92 em resolução original | Repositório leve, sem perda visível | ✅ Ativa |
| D-012 | 2026-12-19 | Todo conteúdo novo entra pelo [Protocolo de Entrada](06-protocolo-de-entrada.md) com um ID FONTE-### | Preparar o sistema para enriquecimento contínuo | ✅ Ativa |
| D-013 | 2026-12-19 | Sem logo fixo nos Reels; a marca aparece no end card (≤ 1 s) | Retenção e cara de conteúdo, não de anúncio | ⏳ VALIDAR |
| D-014 | 2026-12-19 | **Estilo Mestre obrigatório:** todo vídeo da OpenMind segue o DNA de design, ritmo e criativo extraído dos 16 vídeos da FONTE-004, adaptado à marca ([Estilo Mestre](../14-estilo-mestre/README.md)) | Pedido explícito do dono: "nenhum vídeo simples, todos nesse nível de design" | ✅ Ativa |
| D-015 | 2026-12-19 | **Padrão "nada simples"** é eliminatório no Gate 3, antes do scorecard ([critérios](../14-estilo-mestre/08-padrao-nada-simples.md)) | Garantir na prática a D-014, com metas numéricas medidas nas referências | ✅ Ativa |
| D-016 | 2026-12-19 | Prompt de toda produção = OM-00 + **OM-06** + formato + brief ([OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)) | Levar o estilo para dentro da IA de produção | ✅ Ativa |
| D-017 | 2026-12-19 | Vídeos de referência passam pelo [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md) (frames a cada 50 ms + transcrição + métricas) e ganham dossiê no molde | Padronizar o aprendizado contínuo com material novo | ✅ Ativa |

### Modelo para nova decisão

```markdown
| D-0XX | AAAA-MM-DD | <o que foi decidido> | <por quê / dado que embasa> | ✅ Ativa / ⏳ VALIDAR / ♻️ Substituída por D-0YY |
```

---

## 2. Changelog

### v0.2 — 2026-12-19 · Estilo Mestre (FONTE-004)
- **FONTE-004** integrada: 16 gravações de tela de Reels → **10.710 frames** (1 a cada 50 ms), 16 transcrições com tempo por palavra e métricas de ritmo e cor ([Registro](../12-referencias/00-registro-de-fontes.md)).
- Novo módulo **[14 · Estilo Mestre](../14-estilo-mestre/README.md)**: 16 dossiês de vídeo (frames, falas, textos, shots, medidas, lições, receita de replicação e prompt técnico OpenMind) + DNA visual, de movimento, tipografia, método criativo, arquétipos, dicas de viralização, tradução OpenMind, Padrão "nada simples" e biblioteca de elementos.
- Nova camada de prompt **[OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)**. Fábrica passa a ter 4 camadas.
- Nova ferramenta **[Estudo de Vídeo](../ferramentas/estudo-de-video/README.md)**. Decisões D-014 a D-017.

### v0.1 — 2026-12-19 · Arquitetura inicial
- Estrutura completa criada: 14 módulos, mapa no [README](../README.md), manual do agente em [CLAUDE.md](../CLAUDE.md).
- **FONTE-001** integrada: 6 prompts base (P1–P6) preservados + resumos em PT-BR + 10 imagens de referência salvas e analisadas na [Galeria](../12-referencias/01-galeria-prompt-base.md).
- **FONTE-002** integrada: logo OpenMind → paleta extraída por medição + diagnóstico do arquivo (sem canal alpha, xadrez embutido).
- **FONTE-003** integrada: dados do Instagram verificados em 2026-12-19 (sinais de ranking, skip rate, grade 3:4, safe zones, Trial Reels).
- Camada de marca [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) + prompts de formato OM-01 a OM-05.
- Ferramenta [`progresso.py`](../ferramentas/progresso.py) para acompanhar o preenchimento.

### Modelo de entrada

```markdown
### vX.Y — AAAA-MM-DD · <título curto>
- <o que mudou> (fonte: FONTE-0XX / K## / D-0XX)
```

---
### ✅ Critério de pronto
- [ ] Todas as decisões ⏳ VALIDAR aprovadas ou substituídas
- [ ] Toda mudança relevante desde v0.1 registrada no changelog
- [ ] Nenhuma decisão contradiz outra ativa
