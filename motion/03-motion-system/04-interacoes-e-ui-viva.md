# 🌀 Interações & UI Viva

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta
> **Para que serve:** Fazer a interface reagir como produto de verdade (cursor, toque, notificações, contadores e chips) para PROVAR cada feature em vez de só mostrá-la.
> **Depende de:** [Tokens de Movimento](01-tokens-de-movimento.md) · [Universo 3D](../02-marca-visual/02-universo-3d.md) · [Empresa & Oferta](../01-fundacao/01-empresa-e-oferta.md) · **Alimenta:** [OM-02](../06-fabrica-de-prompts/openmind/OM-02-reel-full-3d.md) · [OM-03](../06-fabrica-de-prompts/openmind/OM-03-launch-film.md) · [CTAs, DM & Atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)

---

## 1. Princípio

> "Uma interação, guiada pelo cursor, prova a feature." (P3)

A interface reage com hover, pressão, ripple e mudança de estado (P2, P3, P4). **Se nada muda de estado, não é demo — é slide.**

---

## 2. Cursor

- Anda em **caminhos curvos com easing**, nunca em reta linear (P2, P3, P4, P5).
- Chega desacelerando, um beat antes da ação. A interface responde em sequência: hover (lift ou glow) → press-in → ripple → novo estado.
- Tamanho sugerido em 1080×1920: 44–56 px, branco, com sombra curta [VALIDAR].

```js
// Cursor numa curva de Bézier quadrática com easing (helpers em 01-tokens-de-movimento.md)
function cursorAt(t, t0, dur, p0, p1, c) {
  const u = easeInOutCubic(prog(t, t0, dur));
  const k = 1 - u;
  return {
    x: k * k * p0.x + 2 * k * u * c.x + u * u * p1.x,
    y: k * k * p0.y + 2 * k * u * c.y + u * u * p1.y,
  };
}
// c = ponto de controle deslocado ~15–25% para o lado: vira o arco natural de uma mão [VALIDAR]
```

---

## 3. Toque simulado (sequência do P1)

Regra do P1: **pelo menos um toque simulado por cena** em launch films e demos de produto.

| Passo | O que acontece | Tempo sugerido [VALIDAR] |
|---|---|---|
| 1 | Um círculo translúcido aparece | ~0,12 s (escala 0,6 → 1 + fade) |
| 2 | Pressiona (squish) | ~0,08 s (escala ~0,85) |
| 3 | Emite um anel de ripple | ~0,4 s (expande e some) |
| 4 | A UI responde visivelmente | logo após o passo 2 |

**Respostas possíveis (P1):** o botão afunda e o estado se transforma · um toggle vira · um swatch recolore o produto · um coração enche com explosão de partículas · um card é deslizado para fora · um widget abre como um app.

---

## 4. Notificações & toasts (P1)

1. O toast **cai com mola "bouncy"** (`spring.ui`).
2. O ícone **pula um beat depois** (sugestão: 80–120 ms [VALIDAR]).
3. As linhas de texto **entram em cascata** (`text.stagger`).
4. O device dá uma **micro-tremida ("haptic wiggle")** quando a notificação chega. Sugestão: 2–3 oscilações de ±1,5° em ~0,25 s [VALIDAR].

---

## 5. UI viva — nada fica parado (P1, P3)

| Elemento | Comportamento | Ideia de uso na OpenMind |
|---|---|---|
| Contador | sobe quando algo acontece (`ui.countUp`), em formato pt-BR | [PREENCHER: métrica real do produto] |
| Barra de progresso | enche com um brilho correndo por cima | [PREENCHER: processo que o produto acelera] |
| Barras de EQ / waveform | se mexem o tempo todo | voz, áudio, IA "ouvindo" |
| Linha de ECG | rola na horizontal | ritmo, atividade, saúde do sistema |
| Timer | corre | prazos, tempo economizado |

---

## 6. Chips de vidro

- Vidro fosco, borda clara, leve espessura (P2).
- Entram com mola e depois flutuam (P2, P3); números dentro deles contam (P3).
- **No máximo 2 chips por cena de feature** (P3).
- **Chip "de carona" no anel orbital**, passando atrás e na frente da pessoa (P4, shot B). Encaixa direto com o anel da logo.
- Chip que aparece e ganha um check (P5, shot 3). Na OpenMind, o check pode virar o brilho da estrela de 4 pontas [VALIDAR] — ver [Assinatura](06-assinatura-openmind.md).

```css
/* Chip de vidro — ponto de partida [VALIDAR] (cores = tokens da Brand Bible) */
.chip {
  display: inline-flex; align-items: center; gap: 12px;
  padding: 14px 22px; border-radius: 999px;
  font: 600 30px/1 "Inter", sans-serif; color: #F4F8FF;            /* om.white */
  background: linear-gradient(180deg, rgba(164,206,252,.14), rgba(10,26,51,.55)); /* om.ice → om.navy */
  border: 1px solid rgba(164,206,252,.45);
  box-shadow: inset 0 1px 0 rgba(255,255,255,.35),
              0 8px 24px rgba(5,8,15,.55),
              0 0 24px rgba(79,147,245,.18);                       /* halo om.glow */
  backdrop-filter: blur(14px);
}
```

> ⚠️ **Chips são overlays 2D.** Nunca construa objetos 3D empilhando camadas CSS: `preserve-3d` + `backdrop-filter` rasgam e brigam em profundidade. 3D vai no WebGL (P1).

---

## 7. End card: o botão que muda de estado

O cursor clica num botão de vidro que muda de estado (P4, P5). Versões em PT-BR:

| CTA | Antes | Depois |
|---|---|---|
| Seguir (padrão) | Seguir | Seguindo ✓ |
| Palavra-chave | Comentar "[PREENCHER: palavra]" | Enviado ✓ [VALIDAR] |
| Salvar | Salvar | Salvo ✓ |
| Link | Ver na bio | Abrindo… ✓ [VALIDAR] |

O CTA de cada vídeo vem do [CTAs, DM & Atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md).

---

## 8. Micro-copy de UI (PT-BR)

- Curta, específica e crível; números realistas, no formato pt-BR.
- Nunca lorem ipsum, nunca texto de template esquecido (P1), nunca nomes ou textos das referências.
- Dados reais do produto só com autorização: [PREENCHER: o que pode e o que não pode aparecer na tela?]

*Exemplo* de tom (ilustrativo, não são dados da OpenMind): "✓ Relatório pronto" · "● Ao vivo" · "Atualizado há 2 min" · "3 de 5 concluídas".

---

## 9. Interação → prova de feature (preencher)

| Feature OpenMind | Objeto 3D ([Universo 3D](../02-marca-visual/02-universo-3d.md)) | Interação que prova | Estado antes → depois | Micro-copy |
|---|---|---|---|---|
| *Exemplo: organiza tarefas* | *cards de vidro* | *o cursor marca um card* | *cinza → azul com ✓* | *"✓ Concluído"* |
| [PREENCHER: feature 1] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| [PREENCHER: feature 2] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| [PREENCHER: feature 3] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |

---

## 10. UI kit OpenMind

- [PREENCHER: screenshots reais do produto, se houver, e o que pode ou não aparecer]
- **Se houver app ou plataforma:** cada tela vira uma página HTML própria com `setT(t)`, capturada a cada frame e aplicada como textura emissiva sob uma camada de reflexo de vidro (P1).
- **Se não houver:** UI estilizada, montada com os tokens da [Brand Bible](../02-marca-visual/01-brand-bible.md).

---
### ✅ Critério de pronto
- [ ] Tabela interação → prova preenchida para as 3 features principais
- [ ] Decidido se usamos telas reais do produto (e quais dados podem aparecer)
- [ ] CTA padrão do end card aprovado
- [ ] Chip de vidro aprovado num style frame
- [ ] Tempos sugeridos [VALIDAR] confirmados num teste renderizado
