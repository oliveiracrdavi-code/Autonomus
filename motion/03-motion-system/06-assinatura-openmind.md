# 🌀 Assinatura OpenMind — "Ignição Orbital"

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta · proposta [VALIDAR]
> **Para que serve:** Definir o "logo em movimento" e os códigos visuais que fazem qualquer vídeo ser reconhecido como OpenMind em 1 segundo — mesmo sem a logo na tela.
> **Depende de:** [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Universo 3D](../02-marca-visual/02-universo-3d.md) · [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md) · [Tokens de Movimento](01-tokens-de-movimento.md) · **Alimenta:** [Transições](03-transicoes.md) · [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [OM-03](../06-fabrica-de-prompts/openmind/OM-03-launch-film.md) · [OM-04](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

![Logo OpenMind](../../Logotipo%20OpenMind%20em%20Vidro%20Azul.png)

---

## 1. A ideia

A logo já é um sistema de movimento:

| Elemento da logo | O que significa | O que faz em movimento |
|---|---|---|
| **Orbe de vidro** | a mente, o núcleo | nasce, respira, ilumina |
| **Estrela de 4 pontas** | o insight — "caiu a ficha" | acende com flash e shockwave |
| **Anel orbital** | alcance, sistema, movimento | abre do plano, carrega luz, vira transição |

A assinatura conta essa história: **a energia converge → o núcleo nasce → o insight acende → o alcance se abre → o nome aparece.** Inspiração: a cena "Ignição" do [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) e o "Despertar" do [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md).

---

## 2. Beat a beat — versão completa (~1,5 s a 30 fps) [VALIDAR]

| Tempo | Frames | Beat | Movimento | Token |
|---|---|---|---|---|
| 0,00–0,25 s | 0–7 | Partículas convergem | partículas azuis (`om.ice`) correm para o centro e aceleram | `easeOutExpo` |
| 0,20–0,55 s | 6–16 | O orbe nasce | o orbe de vidro faz pop de escala 0,4 → 1 com `spring.heavy`; blur 10 → 0 | `spring.heavy`, `pop.*` |
| 0,50–0,70 s | 15–21 | A estrela acende | a estrela de 4 pontas acende: flash curto (~2 frames) + anel de shockwave | flash + shockwave |
| 0,60–1,00 s | 18–30 | O anel abre | o anel orbital abre a partir do plano (escala Y 0 → 1) com `spring.ui`; a luz percorre o anel | `spring.ui` |
| 0,85–1,25 s | 25–37 | O nome aparece | a logo oficial é revelada por máscara (wipe) com borda brilhante — nunca redesenhar as letras | T05 wipe |
| 1,20–1,50 s | 36–45 | Sheen + vida | um sheen varre o wordmark; o orbe entra em idle (glow respirando) | T09 sheen, `idle.glow` |

---

## 3. Regras de reconstrução

- O símbolo (orbe + estrela + anel) **pode ser reconstruído em 3D** — ele é o nosso símbolo herói —, mas tem que bater com a logo: estrela de 4 pontas, anel inclinado no mesmo ângulo da logo [VALIDAR: medir no arquivo vetorial], vidro azul indo de `om.royal` a `om.glow` e `om.ice`.
- O wordmark OPENMIND **nunca é redesenhado** nem digitado numa fonte parecida: ele vem do arquivo oficial, revelado por máscara.
- Se o 3D não ficar fiel em closes, use o arquivo oficial também para o símbolo no frame final.

---

## 4. Onde e quanto usar

| Contexto | Versão | Duração | Regra |
|---|---|---|---|
| **Início de Reel** | — | — | **NUNCA.** O primeiro frame é do gancho; logo no começo mata a retenção. |
| **End card de Reel** | curta | ≤ ~1 s | Dentro do end card, junto do CTA: o anel fecha, a estrela pisca, a logo aparece pequena. O fim volta para o começo sem pausa (loop). |
| **Launch film** | completa | 1,2–1,6 s | No outro, colada ao CTA. |
| **Stories** | selo | 0,5–0,8 s [VALIDAR] | Transição ou fechamento. |
| **Carrossel** | estática | — | O frame final, na capa ou no último slide. |
| **Site e apresentações** | loop | 3–4 s [VALIDAR] | O orbe em idle com a estrela pulsando. |

> A foto de perfil e as capas de destaque do Instagram são estáticas: use o frame final da assinatura.

---

## 5. Códigos de marca (reconhecível sem logo)

| Código | Significado | Como aparece | Onde |
|---|---|---|---|
| **Anel orbital** | alcance, sistema | moldura de cena, chip "de carona" no anel, transição "Passagem pelo Anel" | todos os formatos — ver [Transições](03-transicoes.md) |
| **Estrela de 4 pontas** | o momento de insight | flash quando a ideia-chave aparece; pode substituir o "check" genérico nas viradas [VALIDAR] | gancho, payoff |
| **Glow azul** | a "mente ligada" | backlight atrás do apresentador, borda dos chips, horizonte | tudo |
| **Vidro azul** | premium, transparência | material padrão dos objetos-metáfora | 3D |

---

## 6. Par sonoro

Proposta para o [OM-04](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md): um **"chime" de vidro** quando a estrela acende + um **whoosh orbital** quando o anel abre [VALIDAR]. Tem que usar gravações reais da biblioteca de SFX (regra do [P6](../06-fabrica-de-prompts/base/P6-sound-design.md)). Biblioteca: [PREENCHER] no [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md).

---

## 7. ⚠️ Pré-requisito: logo com alpha real

O arquivo atual (`Logotipo OpenMind em Vidro Azul.png`, 1695×928) é **RGB, sem canal alpha**: o xadrez de "transparência" está desenhado dentro da imagem. Usado em vídeo, o xadrez aparece. Antes da primeira assinatura, precisamos de:

- [ ] PNG com alpha real, em alta resolução (≥ 4K de largura) — [PREENCHER: arquivo]
- [ ] SVG ou outro vetor — [PREENCHER: arquivo]
- [ ] Versão só do símbolo e versão monocromática — [PREENCHER: arquivos]

Logo com xadrez aparecendo é item da [kill list](../08-qualidade/02-checklist-qc.md).

---

## 8. Variações por formato

| Formato | Resolução | Duração | Composição | Uso |
|---|---|---|---|---|
| 9:16 end card | 2160×3840 (entrega 1080×1920) | ≤ ~1 s | símbolo central na faixa segura (y de 250 a 1500 px), CTA acima da base | fim de todo Reel |
| 16:9 launch film | 3840×2160 | 1,2–1,6 s | símbolo à esquerda do centro + wordmark | outro |
| 1:1 | 1080×1080 | loop 3–4 s | só o símbolo | site, apresentações, frame do perfil |
| 4:5 carrossel | 1080×1350 | estática | símbolo + wordmark pequenos | último slide |

---
### ✅ Critério de pronto
- [ ] Logo com alpha real (e vetor) recebida e registrada no inventário
- [ ] Versões completa e curta renderizadas e aprovadas
- [ ] Ângulo do anel e material conferidos lado a lado com a logo
- [ ] Par sonoro escolhido da biblioteca real
- [ ] Regra "nunca no início do Reel" incorporada ao [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md)
