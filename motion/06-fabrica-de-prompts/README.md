# ⚙️ Fábrica de Prompts

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** o motor de IA da ÓRBITA. Junta o prompt base (técnica), a camada de marca (identidade) e o brief (o vídeo da vez) num prompt pronto para o Claude executar e renderizar.
> **Depende de:** [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Motion System](../03-motion-system/01-tokens-de-movimento.md) · [Template de Brief](../07-producao/04-template-de-brief.md) · **Alimenta:** [Pipeline](../07-producao/01-pipeline-e-aprovacoes.md) · [Produções](../13-producoes/README.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Como a fábrica funciona: 4 camadas

> **Novo (FONTE-004):** entre a marca e o formato entra a **[OM-06 · Camada de Estilo Mestre](openmind/OM-06-camada-estilo-mestre.md)**, o DNA de design, ritmo e criativo extraído frame a frame de 16 vídeos de referência. A ordem é **OM-00 → OM-06 → OM-0X → brief**.

```
┌──────────────────────────────────────────────┐
│ 1. CAMADA DE MARCA  ·  OM-00                  │  quem somos: logo, paleta, tipo, materiais,
│    (sempre primeiro, vale para tudo)          │  idioma, specs do Instagram, proibições
├──────────────────────────────────────────────┤
│ 2. CAMADA DE ESTILO MESTRE  ·  OM-06          │  como a OpenMind se move e pensa: densidade,
│    (sempre, logo depois da marca)             │  ritmo, tipografia cinética, criativo, "nada simples"
├──────────────────────────────────────────────┤
│ 3. PROMPT DE FORMATO  ·  OM-01 … OM-05        │  o "como": adaptações OpenMind sobre o
│    (+ o prompt base original P1 … P6)         │  prompt base (técnica de motion e render)
├──────────────────────────────────────────────┤
│ 4. BRIEF DO VÍDEO  ·  ficha da produção       │  o "quê": tema, gancho, fala, CTA, prazo
└──────────────────────────────────────────────┘
                      ↓
     Claude Code neste repositório (Playwright + WebGL + ffmpeg)
                      ↓
  Gate 1 roteiro → Gate 2 style frames (PARE) → animação → Gate 3 ("nada simples" + QC) → entrega
```

## 2. Qual prompt usar?

| Eu quero… | Use | Base | Saída principal |
|---|---|---|---|
| Reel com alguém falando para a câmera | [OM-01 · Reel Talking-Head](openmind/OM-01-reel-talking-head.md) | P4 + P5 | 9:16 · 2160×3840 + 1080×1920 |
| Reel sem rosto, 3D puro, explicando algo | [OM-02 · Reel Full 3D](openmind/OM-02-reel-full-3d.md) | P2 + P3 | 9:16 · 2160×3840 + 1080×1920 |
| Lançar produto/feature com filme premium | [OM-03 · Launch Film](openmind/OM-03-launch-film.md) | P1 + P3 | 16:9 · 3840×2160 + cortes 9:16 e 4:5 |
| Som para um vídeo pronto | [OM-04 · Sound Design](openmind/OM-04-sound-design.md) | P6 | mix final + WAV só de efeitos |
| Carrossel, capa ou stills | [OM-05 · Carrossel & Stills](openmind/OM-05-carrossel-e-stills.md) | style frames aprovados | 4:5 ou 3:4 |

**Sempre junto:** [OM-00 · Camada de Marca](openmind/OM-00-camada-de-marca.md) + [OM-06 · Camada de Estilo Mestre](openmind/OM-06-camada-estilo-mestre.md). Para reproduzir um vídeo de referência específico, use também o prompt técnico do dossiê dele (seção 12.4) no [Estilo Mestre](../14-estilo-mestre/README.md).

## 3. Os prompts base (FONTE-001, preservados palavra por palavra)

| ID | Prompt | Formato nativo | Imagens | Arquivo |
|---|---|---|---|---|
| **P1** | Launch Film "$1M": anúncio de software com 3 fases e a linguagem de movimento mais detalhada | 16:9 · 4K · ~30 s | 2 | [P1](base/P1-launch-film-1m.md) |
| **P2** | Promo de motion graphics: Ignição → Hero → 3 features → Outro | 16:9 · 4K · ~44 s | 2 | [P2](base/P2-promo-motion-graphics.md) |
| **P3** | Lançamento SaaS premium com ficha "FILL THIS IN" | 16:9 · 4K · ~43 s | 2 | [P3](base/P3-saas-launch-preencher.md) |
| **P4** | Talking-head → vídeo social vertical premium (5 tipos de shot, matting) | 9:16 · 4K | 2 | [P4](base/P4-talking-head-premium-9x16.md) |
| **P5** | Reel world-class com texto ATRÁS da pessoa (6 shots de ~2,5 s) | 9:16 · 4K · ~15 s | 2 | [P5](base/P5-reel-world-class-9x16.md) |
| **P6** | Sound design com biblioteca de SFX própria | mantém o vídeo | — | [P6](base/P6-sound-design.md) |

Análise das 10 imagens: [Galeria do Prompt Base](../12-referencias/01-galeria-prompt-base.md). Origem: [Registro de Fontes](../12-referencias/00-registro-de-fontes.md).

## 4. Como rodar uma produção (no Claude Code, neste repositório)

1. Peça: *"Claude, abre o OM-R001: Reel talking-head sobre [tema], pilar [x], CTA [y]"*.
2. O Claude cria `13-producoes/OM-R001-<slug>/` a partir do [_TEMPLATE](../13-producoes/_TEMPLATE/ficha-de-producao.md) e preenche o brief.
3. Ele monta o prompt: **OM-00 + OM-06 + OM-01 + Px original + brief** (e, se o brief pedir "igual ao V##", o prompt técnico do dossiê) e executa.
4. Você aprova o roteiro (**Gate 1**) e os 6 style frames (**Gate 2**: o Claude para e espera).
5. Animação, sound design ([OM-04](openmind/OM-04-sound-design.md)), QC com o [Scorecard](../08-qualidade/01-scorecard.md) (**Gate 3**, mínimo 85) e entrega.

**Fora deste repositório** (outro chat ou ferramenta): cole o bloco do OM-00 + o bloco do OM-06 + o texto original do Px + o bloco do OM-0X + o brief, e anexe as imagens de referência.

## 5. Regras da fábrica

- **`base/` é intocável.** Original é original, inclusive com as grafias do autor.
- **`openmind/` é versionado.** Toda mudança atualiza a tabela "Histórico de versões" do arquivo.
- **Aprendeu algo no render?** Registre em [Aprendizados Técnicos](99-aprendizados-tecnicos.md): vira regra para a próxima produção.
- **Prompt novo chegou?** Entra pelo [Protocolo de Entrada](../00-comando/06-protocolo-de-entrada.md) como P7, P8… e ganha resumo, notas e, se fizer sentido, uma versão OpenMind.

---
### ✅ Critério de pronto
- [ ] OM-00 sem `[PREENCHER]` (identidade da OpenMind completa)
- [ ] Cada OM-0X testado em pelo menos 1 produção real
- [ ] Primeira entrada registrada em Aprendizados Técnicos
- [ ] Equipe sabe escolher o prompt certo pela tabela da seção 2
