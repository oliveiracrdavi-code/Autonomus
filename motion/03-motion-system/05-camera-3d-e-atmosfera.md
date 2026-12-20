# 🌀 Câmera, 3D & Atmosfera

> **Módulo:** 03 · Motion System · **Status:** 🔵 Base pronta
> **Para que serve:** As regras de câmera, física, materiais, luz e atmosfera que fazem o 3D da OpenMind parecer filmado num estúdio caro — e não um "ícone de IA".
> **Depende de:** [Tokens de Movimento](01-tokens-de-movimento.md) · [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Universo 3D](../02-marca-visual/02-universo-3d.md) · **Alimenta:** [OM-01](../06-fabrica-de-prompts/openmind/OM-01-reel-talking-head.md) · [OM-02](../06-fabrica-de-prompts/openmind/OM-02-reel-full-3d.md) · [OM-03](../06-fabrica-de-prompts/openmind/OM-03-launch-film.md) · [Aprendizados Técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)

---

## 1. Câmera — nunca parada

| Movimento | Como | Quando | Fonte |
|---|---|---|---|
| Push-in lento | aproxima sempre um pouco (`camera.drift`) | todo shot | P1–P5 |
| Órbita suave | gira em volta do objeto para mostrar profundidade | 3D completo | P2, P3, P5 |
| Dolly | desloca lateralmente, com paralaxe | 3D, transições | P5 |
| Punch-in (falando) | corta de aberto para fechado, desacelera em expo e segue num "creep" lento | ênfase na fala | P4, P5 |
| Punch-in forte | crop de ~1,9× com a pessoa de lado e o texto no espaço livre | shot 5 do Reel | P5 |
| Atravessar | a câmera empurra para dentro do objeto (núcleo, tela) e sai na próxima cena | transições | P1, P2 |
| Paralaxe de camadas | texto e footage se movem em velocidades diferentes | talking shots | P4 |

**Regras**
- Ângulos 3/4 inclinados, objetos flutuando, sombras de contato suaves (P1).
- Variar os caminhos de câmera a cada Reel; não repetir o layout anterior (P5).
- Ao mudar o tamanho do canvas, converta a distância focal corretamente: ela é relativa à altura da imagem (P1).

---

## 2. Física 3D

- **Molas com overshoot real**; `spring.heavy` para objetos pesados (P1, P5).
- **Queda com gravidade + quique pequeno** (P5): `y = y0 + ½·g·t²` até o contato; depois um `spring.ui` curto para o quique.
- **Gira ENQUANTO chega**; giros que desaceleram até parar (P4, P5).
- **Anéis abrem a partir do plano** (escala Y de 0 → 1 com mola) (P5). É o gesto natural do anel da logo.
- **Órbita com depth-split:** os itens passam na frente e atrás da pessoa (P5).
- **Depois de pousar, o objeto herói continua derivando e girando** (P5).
- **Impacto = pequeno flash + anéis de shockwave** (P4, P5).
- **Um detalhe vivo por shot:** areia escorrendo, luz atravessando o vidro, chips estalando quando os feixes chegam, contadores subindo (P4).

---

## 3. Materiais

| Material | Receita | Uso na OpenMind |
|---|---|---|
| **Vidro azul da marca** | refração num fundo analítico + bordas brilhantes, glow interno, rim light (P1, P3) | orbe, anel, objetos-metáfora |
| **Vidro fosco (UI)** | cards e chips com borda clara e leve espessura (P2) | chips, cards, botões |
| **Gloss / cerâmica** | clear-coat + reflexos de softbox (P1) | objetos secundários |
| **Cromo / titânio fosco** | reflexo de softbox com roughness (P1, P3) | detalhes, molduras de device, cadeados |
| **Iridescente / pérola** | paleta cosseno guiada pelo ângulo de visão (P1) | objetos "mágicos" — com parcimônia |

> Todo objeto 3D tem que parecer fisicamente real: vidro iluminado, gloss ou cromo com reflexos suaves de estúdio, rim light, um pouco de brilho interno e sombreamento de contato nas dobras. **Nunca ícones chapados** (P3).

---

## 4. Luz de estúdio (analítica)

- **Ambiente:** gradiente céu/chão + 2–3 softboxes retangulares (key, strip fill, rim), usadas para luz difusa e reflexos Fresnel (P1).
- **Roughness alarga as bordas das softboxes;** camada de clear-coat; 4x MSAA (P1).
- **Nos Reels:** key, fill, rim Fresnel, especulares nítidos, sombras de contato suaves, bloom nas bordas mais brilhantes, névoa sutil (P5).
- **Sombra de contato:** div com gradiente radial borrado sob o objeto, escalada e esmaecida conforme a altura (P1).
- **Motion blur real:** várias amostras de obturador por frame (180°), tirando a média; 1 passada quando lento, até 6–7 quando rápido (P1).

```glsl
// Fresnel (Schlick): reflexo mais forte nas bordas
float fresnel(vec3 N, vec3 V, float F0) {
  return F0 + (1.0 - F0) * pow(1.0 - max(dot(N, V), 0.0), 5.0);
}
// Iridescência = paleta cosseno guiada pelo ângulo de visão (P1)
vec3 iridescence(vec3 N, vec3 V) {
  float t = 1.0 - max(dot(N, V), 0.0);
  vec3 a = vec3(0.50), b = vec3(0.50), c = vec3(1.0);
  vec3 d = vec3(0.00, 0.10, 0.20);   // [VALIDAR] puxar a paleta para os azuis OpenMind
  return a + b * cos(6.28318 * (c * t + d));
}
```

---

## 5. Atmosfera

| Camada | Receita | Intensidade sugerida [VALIDAR] | Fonte |
|---|---|---|---|
| Raios de luz de cima | feixes suaves, volumétricos | opacidade 8–15% | P3, P4, P5 |
| Poeira | partículas finas + alguns pontos fora de foco | 40–120 partículas, com semente | P3, P4 |
| Linhas de onda | linhas sutis ao fundo | opacidade 4–8% | P3 |
| Film grain | textura deslocada a cada frame | 3–6% | P1, P3 |
| Vinheta | escurece as bordas | 15–25% | P3, P4 |
| Bloom | blur em canvas reduzido, só nas partes mais claras | — | P2, P3, P5 |
| Névoa (haze) | névoa na cor da marca | `om.royal` a 10–20% | P4, P5 |
| Partículas | derivando lentamente | — | P2, P5 |

---

## 6. Fundos para shots 3D

| Opção | Receita | Fonte |
|---|---|---|
| **Grid em perspectiva** | gradiente escuro + raios volumétricos + piso de grid rolando que some num brilho de horizonte + partículas lentas | P5 |
| **Superfície de vidro pontilhada** | grande superfície de vidro escuro com textura de pontos finos e bordas luminosas, subindo da base do quadro; reflexos só nas bordas | P3 |
| **Horizonte Planetário OpenMind** [VALIDAR] | curva de um planeta de vidro escuro com pontos finos e borda azul luminosa (`om.glow` → `om.ice`), raios de luz de cima — ecoa o orbe/planeta da logo | proposta ÓRBITA (a partir do P2 e do P3) |

- **Cores:** fundo `om.void` → `om.navy`; névoa `om.royal`; brilho de borda `om.glow`; highlights `om.ice`.
- **Técnica:** o anti-aliasing dos pontos é feito pelo footprint do pixel (distância × ângulo do pixel), não por derivadas de tela — senão os pontos viram cinza (P3).
- **Variar:** alternar o fundo padrão entre Reels para não repetir o layout (P5).

---

## 7. Talking shots — pilha de camadas

| Ordem (de baixo para cima) | Camada | Fonte |
|---|---|---|
| 1 | Plate graduado (footage) | P4, P5 |
| 2 | Texto de trás (palavra gigante) + glow | P4, P5 |
| 3 | Metade de trás do 3D | P4, P5 |
| 4 | Recorte da pessoa (matte) | P4, P5 |
| 5 | Texto "entre" (entre a pessoa e o 3D da frente) | P5 |
| 6 | Metade da frente do 3D | P4, P5 |
| 7 | Overlays e UI | P4, P5 |
| 8 | Legendas | P4, P5 |

- **Depth-split:** divida o 3D num plano de profundidade na altura da pessoa; desenhe a metade de trás antes do recorte e a da frente depois (P4, P5).
- **Matting:** receita completa (GrabCut + guided filter) no [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) e no [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md).
- Mantenha os elementos de trás longe do que o matte não separa, como uma cadeira da mesma cor da parede (P4).

---

## 8. Grade do footage

- Levemente mais frio, sombras mais profundas tingidas para o acento, pele natural, vinheta suave (P4).
- Chão escurecendo para a base, backlight suave atrás da pessoa na cor da marca para separá-la da parede (P5).
- Cada frame de saída aponta para o frame de origem pelo tempo: `round(t × source_fps)` (P5).

```bash
# Prévia rápida de grade [VALIDAR] — o render final aplica o grade dentro do pipeline
ffmpeg -i plate.mp4 \
  -vf "colorbalance=rs=-0.03:bs=0.05:rm=-0.01:bm=0.02,eq=contrast=1.05:saturation=0.97" \
  -c:v libx264 -crf 15 -pix_fmt yuv420p -c:a copy graded_preview.mp4
```

Performance e armadilhas de render (um programa de shader por objeto, halos zerados na borda do retângulo etc.): ver [Aprendizados Técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md).

---
### ✅ Critério de pronto
- [ ] Fundo padrão escolhido (grid, superfície pontilhada ou Horizonte Planetário)
- [ ] Intensidades de atmosfera aprovadas num style frame
- [ ] Material "vidro azul OpenMind" aprovado lado a lado com a logo
- [ ] Grade do footage testado num clipe real do apresentador
- [ ] Pilha de camadas validada num talking shot com objeto orbitando
