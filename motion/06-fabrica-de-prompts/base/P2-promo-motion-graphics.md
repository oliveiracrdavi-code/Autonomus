# ⚙️ P2 — Promo de Motion Graphics (produto de software, 16:9)

> **Módulo:** 06 · Fábrica de Prompts · **Tipo:** prompt base original (texto preservado, sem edição) · **Status:** 🔵 Base pronta
> **Fonte:** documento *Premium Animations — Zane Hoyer* (Google Doc enviado pela OpenMind), prompt 2 de 6
> **Formato nativo:** 16:9 · 3840×2160 · 30 fps · ~44 s · 6 cenas
> **Usado em:** [OM-02 · Reel Full 3D](../openmind/OM-02-reel-full-3d.md) e [OM-03 · Launch Film](../openmind/OM-03-launch-film.md)

## 🖼️ Imagens que acompanham este prompt no documento original

| Referência A | Referência B |
|---|---|
| ![P2-ref-a-zanebrain-globe-search](../../assets/referencias-prompt-base/P2-ref-a-zanebrain-globe-search.jpg) | ![P2-ref-b-zanebrain-task-cards](../../assets/referencias-prompt-base/P2-ref-b-zanebrain-task-cards.jpg) |

Análise completa de cada imagem (paleta, o que faz parecer caro, o que a OpenMind aproveita): [Galeria do Prompt Base](../../12-referencias/01-galeria-prompt-base.md).

## 🧠 O que este prompt faz (resumo em português)

- **Estrutura de 6 cenas:** Ignição → Hero → Feature 1 → Feature 2 → Feature 3 → Outro.
- **Look:** fundo quase preto tingido por UMA cor de marca, objetos 3D realmente iluminados (orbe de vidro com rede neural, globo de continentes pontilhados, estrela 3D em pedestal, anéis orbitais com luz viajando), cards de vidro fosco, cabos de luz neon, bloom, grain e partículas.
- **Tipografia:** display sans grande com gradiente prata e a cor de acento na palavra-chave; UI sans nítida; wordmark de peso leve + peso bold na cor de acento.
- **Regras de movimento:** sempre algo se movendo, nada frenético; texto sobe saindo do blur; widgets entram com mola e flutuam; câmera sempre derivando/orbitando; cursor em curvas; transições empurram a câmera para frente.
- **Notas técnicas:** ray-tracing por objeto em WebGL, um programa de shader pequeno por objeto, anéis finos como curvas 3D projetadas, bloom em canvas reduzido.

## 🛰️ Notas de adaptação OpenMind

- O **orbe de vidro com rede neural + anéis orbitais** deste prompt conversa diretamente com a logo OpenMind (orbe + anel + estrela). É o DNA do nosso [Universo 3D](../../02-marca-visual/02-universo-3d.md).
- Trocar o verde neon de exemplo pelo azul OpenMind (token `om.glow` [VALIDAR]).
- A cena “Ignição” inspirou a [Assinatura OpenMind](../../03-motion-system/06-assinatura-openmind.md).

## 📋 Prompt original — copie a partir daqui

```text
Create a 4K (3840×2160), 30 fps motion graphics promo video for a software product called [PRODUCT NAME]. [One line on what it does, e.g. "an AI that sorts out your life, creates personal challenges, searches the web for you, and has live globe features."]

I've attached reference images. Study them first and pull out the palette, typography, materials, lighting and layout. Then design an original piece in that spirit.

LOOK
- Near-black background tinted with one brand colour (e.g. #2EF28B neon green), a pale highlight tint, and colour used sparingly.
- Real 3D objects that are actually rendered with lighting, not flat icons: a glass orb with a glowing neural network inside, a dotted-continent globe with a bright atmospheric edge, a glossy 3D star on a glowing pedestal, thin orbit rings with light travelling along them.
- Frosted-glass UI cards and chips with bright edges and slight thickness, neon light cables, soft bloom, subtle film grain, drifting particles.
- Clean modern fonts: a large display sans for headlines (silver gradient with the accent colour on key words), a crisp UI sans for labels, and a wordmark of light weight plus bold weight in the accent colour.
- Minimal and centred: the 3D object is the hero of every scene, with one short headline at most. No paragraphs, no clutter.

STORYBOARD (about 44 s, six scenes)
1. Ignition: a neon line draws itself in and hits a glass core. The core flashes, its neural network lights up node by node, orbit rings spring into place, HUD numbers count up, and the camera pushes through the core.
2. Hero: a dotted globe rises from below and spins. The product name assembles letter by letter, gliding up out of a blur. City-to-city arcs draw across the globe. Feature chips pop in with a spring bounce. A cursor clicks the call-to-action button.
3. Feature 1: task cards pop in out of order, then physically re-sort themselves. The cursor ticks one and it flips to the accent colour with a check.
4. Feature 2: a 3D star drops in spinning, bounces onto a pedestal, and a progress ring fills, then ticks up with a spark burst.
5. Feature 3: a search query types itself into a glass search bar over the globe. On click, light beams fly from the globe to result chips that pop in as each beam arrives.
6. Outro: a planet horizon rises, the core rises over it like a sun, the wordmark assembles, call-to-action buttons pop in, the cursor clicks, and everything fades to black.

MOTION RULES
- Something is always moving, but nothing is frantic. Use eased curves only, never linear motion.
- Text glides up out of a blur, staggered word by word or letter by letter.
- Widgets pop in with damped-spring overshoot, then float gently.
- The camera always slowly drifts or orbits so the 3D objects show real depth.
- The cursor moves in curved, eased paths. The interface reacts with hover lifts, press-in, ripples and state changes, so it feels interactive.
- Transitions push forward: the camera zooms into one scene with blur, and the next resolves out of it.

PROCESS
1. Break down my references and write the storyboard.
2. Render six full-resolution 4K style frames, one per scene, and stop for my approval before animating.
3. After I approve, animate. Before the full render, check full-size frames at the busiest moments.
4. Render each scene to its own video file, join them losslessly, and give me the 4K master plus a 1080p preview.

TECHNICAL NOTES (if you're rendering with code)
- Ray-trace the 3D objects in WebGL fragment shaders, layered under HTML/CSS for the glass UI and type, then capture frames with a headless browser.
- With software rendering, use a separate small shader program per object and draw it only over that object's screen area, using depth testing to combine them. One big shader is many times slower.
- Draw very thin rings as projected 3D curves, not ray-marched shapes.
- Run the bloom blur on small downscaled canvases.
```

---
*Texto original preservado palavra por palavra (inclusive grafias do autor). Para mudar algo, crie uma versão OpenMind em [`../openmind/`](../openmind/) — nunca edite este arquivo.*
