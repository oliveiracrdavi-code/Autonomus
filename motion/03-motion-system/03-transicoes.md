# 🌀 Transições

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta
> **Para que serve:** Catálogo de transições desenhadas (match cuts): cada corte entrega a atenção para o próximo shot em vez de só "trocar de slide".
> **Depende de:** [Tokens de Movimento](01-tokens-de-movimento.md) · [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md) · [OM-01](../06-fabrica-de-prompts/openmind/OM-01-reel-talking-head.md) · [OM-02](../06-fabrica-de-prompts/openmind/OM-02-reel-full-3d.md) · [OM-03](../06-fabrica-de-prompts/openmind/OM-03-launch-film.md) · [Assinatura OpenMind](06-assinatura-openmind.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)

---

## 1. Regras

1. **Nunca crossfade simples entre shots sem relação** (P1).
2. **Cada shot entrega para o próximo** (P3, P4).
3. **O movimento do próximo shot continua a direção do anterior** (P5).
4. **Saídas curtas, entradas energéticas** (P5).
5. **Transição desenhada vale mais que efeito de prateleira:** o elemento que sai vira (ou revela) o que entra (P1).

---

## 2. Catálogo

| ID | Transição | Como funciona | Duração | Quando usar | Fonte |
|---|---|---|---|---|---|
| X01 | **Zoom-blur + streak** (padrão dos Reels) | Zoom rápido com blur radial; um streak anamórfico suave na cor da marca (`om.glow`) cruza o corte | ~0,2 s | Entre todos os shots de Reel | P4, P5 |
| X02 | **Push-forward** | A câmera empurra para dentro da cena e borra; um streak horizontal na cor da marca acende no corte; a próxima cena resolve saindo do blur | sugestão 0,3–0,5 s [VALIDAR] | Launch film, Reel full 3D | P2, P3 |
| X03 | **Íris pelo anel** → "Passagem pelo Anel" | Um anel voa através da câmera e o próximo shot aparece pelo furo do anel (composição com recorte alpha) | sugestão 0,4–0,6 s [VALIDAR] | Assinatura OpenMind: viradas, entrada do CTA | P1 |
| X04 | **Push na tela do celular** | A câmera entra na tela do celular; o painel do app abrindo vira o fundo da próxima cena | sugestão ~0,5 s [VALIDAR] | Demos de produto | P1 |
| X05 | **Whip pan** | Chicote horizontal com blur direcional que atinge o pico exatamente no corte | sugestão 0,2–0,3 s [VALIDAR] | Mudança de tópico, energia | P1 |
| X06 | **Ripple que inunda de preto** | Um toque gera uma ondulação que enche a tela de preto e entra numa cena escura | sugestão ~0,4 s [VALIDAR] | Entrar numa cena escura ou dramática | P1 |
| X07 | **Bloom para branco** | O brilho estoura até o branco e abre um final claro | sugestão ~0,4 s [VALIDAR] | Final luminoso, revelação | P1 |

---

## 3. "Passagem pelo Anel" — a transição-assinatura OpenMind [VALIDAR]

**Por quê:** o anel orbital é o elemento mais reconhecível da logo. Usá-lo como gramática de edição faz o vídeo "falar OpenMind" sem mostrar a logo. Base: a íris pelo furo de um anel do P1.

| Tempo (em relação ao corte) | O que acontece |
|---|---|
| −0,30 s | O anel orbital (mesmo vidro azul da logo) entra girando em direção à câmera |
| −0,10 s | O furo do anel enche o quadro; dentro dele já aparece o próximo shot (recorte alpha) |
| 0,00 s | A borda do anel passa pela câmera com motion blur; um streak curto em `om.glow` |
| +0,20 s | O próximo shot assenta com push-in leve, girando no mesmo sentido do anel |

**Uso:** no máximo 1–2 vezes por Reel, para virar assinatura e não muleta [VALIDAR]. O ideal é na virada principal ou na entrada do CTA. A versão sonora fica no [OM-04](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md).

---

## 4. Como fazer (técnica)

- O streak é feito de **gradientes elípticos suaves, nunca retângulos** (P3, P4).
- **Sem filtro CSS `brightness` durante transições:** ele desloca as cores dos highlights (P3, P4).
- **PNG com alpha só onde a transição precisa;** o resto vai em JPEG (P1).
- Componha as transições em numpy/OpenCV e mande os frames crus por pipe ao ffmpeg, numa passada só (P1).
- Whip pan: o blur direcional horizontal atinge o pico exatamente no frame do corte (P1).
- Depois do render final, confira os frames em volta de cada transição (P1) e os frames em tamanho cheio em cada corte (P3).

```js
// Streak anamórfico: elipse bem achatada com gradiente radial suave (nunca retângulo — P3)
// raio horizontal = w, raio vertical = h; cor em "r,g,b"; a = intensidade 0–1
function streak(ctx, cx, cy, w, h, rgb, a) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(w / h, 1);                                  // achata o círculo numa elipse
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, h);
  g.addColorStop(0, `rgba(${rgb}, ${a})`);
  g.addColorStop(0.35, `rgba(${rgb}, ${a * 0.35})`);
  g.addColorStop(1, `rgba(${rgb}, 0)`);                 // termina exatamente em zero: sem borda visível
  ctx.globalCompositeOperation = 'lighter';
  ctx.fillStyle = g;
  ctx.beginPath(); ctx.arc(0, 0, h, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}
// Exemplo no centro de um quadro 1080×1920, em om.glow (#4F93F5 = 79,147,245):
// streak(ctx, 540, 960, 700, 18, '79,147,245', 0.9);
```

---

## 5. Mapa de transições (preencher na ficha de cada produção)

| Corte | De → Para | Transição | Direção do movimento | SFX ([OM-04](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md)) |
|---|---|---|---|---|
| *Exemplo:* 1→2 | *Gancho falando → 3D completo* | *X01 zoom-blur + streak* | *push para frente* | *whoosh curto* |
| 1→2 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 2→3 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 3→4 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 4→5 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 5→6 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |

## 6. Loop: emendar o fim no começo [VALIDAR]

Reassistir conta como tempo assistido. Por isso, todo Reel da OpenMind fecha em **loop**:
1. **Último frame = primeiro frame em espírito:** mesmo fundo, o Orbe (ou o objeto herói) na mesma posição e no mesmo tamanho, luz igual.
2. **O som também emenda:** a cauda do último SFX ou da música termina no tom do primeiro beat, sem silêncio morto no fim.
3. **A frase final puxa a primeira:** quando o roteiro permitir, a última fala deixa uma pergunta que a primeira responde.
4. **Teste:** exporte 2 ciclos seguidos e assista. Se "pular", ajuste posição, luz ou áudio até o corte sumir.

## 7. Transições medidas nas referências

O catálogo acima vem dos prompts base. As transições **medidas frame a frame** (em ms) nos 16 vídeos de referência estão no [DNA de Movimento](../14-estilo-mestre/02-dna-de-movimento.md) e na [Biblioteca de Elementos](../14-estilo-mestre/09-biblioteca-de-elementos.md) do Estilo Mestre. Quando houver conflito de duração, vale a medida da referência, adaptada às molas OpenMind.

---
### ✅ Critério de pronto
- [ ] X01 e a "Passagem pelo Anel" renderizadas como teste e aprovadas
- [ ] Loop testado em 2 ciclos seguidos sem "pulo"
- [ ] Duração final de cada transição definida (substituindo as sugestões [VALIDAR])
- [ ] Mapa de transições usado na [ficha de produção](../13-producoes/_TEMPLATE/ficha-de-producao.md) do primeiro Reel
- [ ] Zero crossfades simples nos vídeos publicados
