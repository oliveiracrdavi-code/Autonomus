# 🎨 Efeitos de After Effects → código do motor

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta (20 efeitos testados em folha; Trim Paths, typewriter, varredura de luz e Levels já aparecem na [OM-R000](../13-producoes/OM-R000-calibracao/ficha-de-producao.md))
> **Para que serve:** dizer, efeito por efeito, **como fazer em código o que as referências fizeram no After Effects**: o nome do efeito no AE, o que ele faz na tela, os parâmetros medidos nos dossiês e a função do motor que o reproduz. Quem anima uma peça da OpenMind procura aqui o efeito que viu na referência e copia a chamada, com os números certos.
> **Depende de:** [Dossiês V01–V16 (seção 11.1)](dossies/) · [DNA de Movimento](02-dna-de-movimento.md) · [Motor](../ferramentas/motor/README.md) · [kit de engenharia reversa (FONTE-008)](../12-referencias/00-registro-de-fontes.md) · **Alimenta:** [Padrão "nada simples"](08-padrao-nada-simples.md) · [Templates](templates/README.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · todas as produções
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. A tese

> **O After Effects é o motor.** Cada efeito das referências virou uma função com o nome do efeito no comentário. Não existe "efeito genérico de IA" aqui: existe Trim Paths com 300 ms, Directional Blur de 80 → 0 px em 100 ms, Echo com 6 ecos a 0,7. Número medido, não vibe.

Três regras antes de qualquer efeito:
1. **Efeito serve a uma batida do roteiro.** Se não dá para dizer em uma frase o que ele significa ("o rastro mostra velocidade", "a varredura diz: pronto, é isso"), ele sai.
2. **Um efeito "de assinatura" por vídeo.** Varredura de luz, flare da ✦, glitch e RGB split viram clichê de IA quando aparecem toda hora ([Anti-cara-de-IA](12-anti-cara-de-ia.md)).
3. **Movimento rápido pede motion blur de verdade** (16–22 amostras, obturador 0,5–1,0). Efeito rápido sem rastro parece barato ([DNA de Movimento §7](02-dna-de-movimento.md#7-motion-blur-e-obturador)).

---

## 1. Onde está cada coisa no motor

| Camada do AE | No motor | Arquivo |
|---|---|---|
| Keyframes + Graph Editor (Easy Ease, ease-out forte) | `L.kf(t, [[t0, v0, 'ease'], [t1, v1]])` + `L.E.*` | [`lib.js`](../ferramentas/motor/lib.js) |
| Expressão de mola / overshoot / inertia | `L.mola(seg, { freq, amort })` | `lib.js` |
| Layer Styles (Bevel & Emboss, Drop Shadow, extrusão, Gradient Overlay) | `L.text(..., { fx: 'preset' })` · `L.shape(...)` | [`aefx.js`](../ferramentas/motor/aefx.js) + `estilos.json` |
| Pré-composição com blur, opacidade, modo de mistura, sombra | `L.layer(ctx, { blur, alpha, op, shadows }, fn)` | `lib.js` |
| Câmera 2D (escala em volta de um ponto, deslocamento, giro) | `L.camera(...)` / `C.cam(...)` da produção | `lib.js` |
| Motion blur da composição (Shutter Angle / Phase) | `mb` e `shutter` por cena | [`render.js`](../ferramentas/motor/render.js) |
| **Os efeitos deste documento** | `const F = require('…/ferramentas/motor/efeitos.js')` | [`efeitos.js`](../ferramentas/motor/efeitos.js) |
| Objeto 3D (Element 3D / Cinema 4D) | sprite PNG com alfa renderizado no Blender | [`blender/tecla.py`](../ferramentas/motor/blender/) |

**Convenções do `efeitos.js`:**
- `p` é o progresso 0..1, já com o easing que você quiser: `F.trim(ctx, L, pts, 0, L.E.out(u))`.
- `fn(g)` desenha a camada no contexto `g`, como uma pré-composição do AE.
- **Tudo é determinístico.** O acaso vem de `F.rnd(semente)` ou `F.hash(a, b)`, nunca de `Math.random`. Assim os 4 workers e as 22 amostras do obturador desenham exatamente o mesmo quadro.

Teste visual de todos os efeitos (cada linha em p = 0,25 · 0,5 · 0,75 · 1), gerado por [`testes/folha-efeitos.js`](../ferramentas/motor/testes/folha-efeitos.js):

![Efeitos 1–10](../assets/estilo-mestre/efeitos/efeitos-1.jpg)
![Efeitos 11–20](../assets/estilo-mestre/efeitos/efeitos-2.jpg)

---

## 2. O catálogo (efeito do AE → função → parâmetros medidos)

Os tempos são do vídeo de referência (s). "Medido" quer dizer contado quadro a quadro nos frames de 50 ms dos dossiês.

### 2.1 Texto

| Efeito no AE | O que faz na tela | Parâmetros medidos | Onde aparece | No motor |
|---|---|---|---|---|
| **Text Animator** (Range Selector por palavra/letra) com Blur + Opacity + Scale/Position | palavra ou letra nasce desfocada e assenta | V03: blur 12 → 0, opacidade 0 → 100, escala 108 → 100 %, Ease High 100. V10: 160 ms por palavra, blur 10 → 0. V11: ~2 letras/quadro, cada letra em 3 quadros | V03 0,05–0,80 · V10 0,75 · V11 inteiro | `C.letras(ctx, L, s, x, y, o, n, t0, { vel: 2, dur: 3, dy: 22, blur: 7 })` (OM-R000) ou `L.text(..., { blur, alpha })` dentro de um `kf` |
| **Typewriter** (Opacity por caractere / `sourceText.substr`) | caracteres aparecem 1 a 1 com cursor | V03: 28 car/s (56 no autocompletar). V11: ≈ 20 car/s. Cursor pisca ~2 Hz | V03 2,25–3,35 · V11 10,0–12,6 · V08 2,50 | `F.digitar(s, t, t0, cps)` + `F.cursorTexto(ctx, x, y, h, t, digitando)` |
| **Character Offset aleatório** (scramble) | letras sorteiam caracteres até pousar | V10: 4–6 sorteios por letra, 33 ms. V04: 2 quadros de letras aleatórias | V10 13,70–14,20 · V04 3,25–3,35 | `F.embaralhar(s, t, t0, { stagger, dur, passo, seed })` |
| **Slider Control + `Math.round()`** (contador) | número conta com saltos e desacelera | ease-out; termina **na batida** | V11 2,5–2,9 · 14,65–15,5 · V15 | `F.contador(L, t, t0, t1, de, ate, { prefixo, casas })` (pt-BR: `1.240`) |
| **Bevel & Emboss + Drop Shadow + extrusão** (Layer Styles) | texto "esculpido" com volume e sombra de contato | presets medidos no V11 pelo kit (12 presets) | V11 inteiro · V04 4,70–7,65 | `L.text(..., { fx: 'titulo-navy' })` ([Tipografia §5](03-tipografia-e-texto.md)) |
| **Gradient Ramp** no texto | face com degradê vertical (prata, ouro) | V04: #EAE9E3 → #C0C2C6 | V04 1,00–4,65 | `face`/`face2` do preset, ou `cor: [r,g,b]` para recolorir |
| **Stroke** (Layer Style) na legenda | contorno escuro de 4–5 px | V12 · V14: 4–5 px, #000, por fora | grupo de conteúdo | contorno por fora: `ctx.strokeText` na cor do contorno, `lineWidth` = 2 × espessura e `lineJoin 'round'`, **antes** do texto. O `o.stroke` do `L.text` usa a cor do próprio texto (serve para engrossar, não para contornar) |

### 2.2 Caminhos e formas

| Efeito no AE | O que faz | Parâmetros medidos | Onde | No motor |
|---|---|---|---|---|
| **Trim Paths** (End 0 → 100 %) + Stroke | traço desenhado: sublinhado, check, seta, gráfico, rabisco | sublinhado 300 ms, 6 px (V10). Check 200 ms (V09). Gráfico 300–600 ms (V11). Linha de luz 800 ms, traço 4 px, glow 12 px (V09) | V10 5,00 · 11,90 · V09 16,40 · 24,30 · V11 5,3 · V14 | `F.trim(ctx, L, pts, p0, p1, { lw, cor, brilho: [raio, a], cabeca })` |
| **Trim Paths** (Start/End juntos) em elipse | anel de timer, arco que gira, círculo do Venn | anel do timer: 30 degraus (V12). Arcos de ~60° girando a 90°/s, traço 22 (V04) | V12 · V04 4,70–6,00 · V14 | `F.trim(ctx, L, F.arco(cx, cy, rx, ry, a0, a1), p0, p1, {...})` |
| **Trim Paths + Turbulent Displace** (rabisco à mão com "boil") | círculo irregular que tremula | write 150 ms, escala 1 → 1,9, boil 12 fps, 1,5 px | V04 3,25–3,90 | `F.trim(ctx, L, F.rabisco(cx, cy, rx, ry, t, seed), 0, p, {...})` |
| **Saber / Trapcode Shine** em path (cometa) | traço afina e tem cabeça brilhante | 350 ms, largura 14 → 2 px, glow 12 px | V04 0,25–0,95 | `F.trim(..., { cabeca: 6, brilho: [12, 0.35] })` |
| **Rectangle Size + Roundness** | linha vira pílula; chip vira tela | V10: 4 → 186 px de altura em 120 ms, raio = altura/2. V03: chip cresce até cobrir o quadro, ease (0.7, 0, 0.2, 1) | V10 5,25 · V03 1,65–2,00 · 4,60–4,85 | `F.morfRet(L, a, b, p)` → `ctx.roundRect` ou `L.shape` (com bisel) |
| **Shape Repeater** (grade de pontos) | grade fraca no fundo | V11: passo 28 px, 8 %. V04: passo 48 px, 3 px, 6 % | V11 7,15–19,4 · V04 | `L.pontos(ctx, { P, r, dot })` (anda com a câmera = profundidade) |
| **Ellipse + Scale + Opacity + Stroke Width** | anel de toque, onda do clique | V10: Ø 200 → 900 em 500 ms. V11: Ø 40 → 300 em 500 ms | V10 24,60 · 27,00 · V11 34,00 | `F.anel(ctx, L, cx, cy, p, { r0, r1, lw, cor })` |
| **Wave Warp** / path animado | borda líquida que sobe | amplitude 40 px, 200 ms | V11 19,40–19,60 | `F.onda(ctx, yBorda, amp, compr, fase, cor)` |
| **Stroke com Dashes** | borda tracejada, anel do botão | traço 18/12, 4 px | V11 8,40 · 33,40 | `ctx.setLineDash([18, 12])` + `lineDashOffset` animado |

### 2.3 Blur, luz e "estética de lente"

| Efeito no AE | O que faz | Parâmetros medidos | Onde | No motor |
|---|---|---|---|---|
| **Gaussian / Fast Box Blur** animado | foco que entra (revelação) | V08: 30 → 0 em 350 ms, ease-out expo. V11: blur 8 → 0 com escala 1,6 → 1 em 400 ms | V08 6,20 · V11 0,40–0,80 | `L.layer(ctx, { blur: v }, fn)` ou `o.blur` no texto |
| **Directional Blur** (chicote, slam, subida) | rastro numa direção | slam: −400 px → 0 em 100 ms, blur 80 → 0 (V04). Subida: 40 → 0 vertical (V10). Whip: 60 → 0 horizontal (V09) | V04 1,00 · V10 2,10 · V09 24,60 | `F.blurDirecional(ctx, L, ang, dist, fn, 12)`. Para movimento real, prefira o **motion blur da cena** (`mb` 16–22): o rastro sai exato |
| **CC Radial Blur / Fast Blur "Fading Zoom"** | zoom com rastro radial (punch-in, o ícone engole a tela) | V11: escala 1 → 8 em 150 ms + radial + escurece. V10: força 60 → 0. V09: 200 ms, força ≈ 30 | V11 4,85–5,00 · V10 27,40 · V09 8,20 | `F.blurRadial(ctx, L, cx, cy, forca, fn, 14)` |
| **Camera Lens Blur** por distância (profundidade de campo) | longe e perto borrados, plano focal nítido | V09: cartões em z 0/−400/−800, blur proporcional | V09 2,90–5,45 · OM-R000 S2 | blur e `brightness()` por `z` em cada objeto (ver a chuva de teclas da [OM-R000](../13-producoes/OM-R000-calibracao/motor/cenas/02-todo-santo-dia.js)) |
| **Glow / Deep Glow** | neon, bloom, palavra estourada | raio 20–80 px, intensidade 40–100 % (V09). Linha 2 px com glow 10–16 px (V10) | V09 7,20–14,0 · V10 | `F.brilho(ctx, L, raio, intensidade, fn)` |
| **CC Light Sweep** | faixa de brilho que atravessa logo/botão | sweep de 350 ms (V04). Na OM-R000: 18 quadros na logo | V04 0,35–0,95 · OM-R000 S5 | `F.varredura(ctx, L, caixa, p, fn, { larg, inclinacao })`. **1× por vídeo** |
| **Optical Flares / Light Leaks** (Add/Screen) | explosão de luz, flash com franja | 600 ms, 100 % no pico | V09 11,10 · 18,70 | `L.halo(..., 'lighter')` empilhado. Flare da ✦: `C.flare` da OM-R000 (**1× por vídeo**: é a micro-assinatura) |
| **Echo** | rastro de cópias atrasadas | V04: Echo Time −0,033 s, 6 ecos, decay 0,7. V10: 2 cópias, 33 ms, 0,5 | V04 4,20–4,50 · V10 0,40 · 5,20 | `F.eco(ctx, L, t, { n, dt, decai }, (g, tk) => ...)` |
| **Channel Shift / RGB Split** | franjas vermelha e ciano | ±6 px (V09). ≈ 3 px dentro da lupa (V03) | V09 31,75 · V03 5,45–6,45 | `F.franjas(ctx, L, dx, fn, 'escuro'\|'claro')`. Máximo 2–4 quadros: mais que isso é cara de IA |
| **Displacement / glitch em blocos** | texto se fatia e desloca | 6 fatias, ±12–30 px, RGB 4 px, 3 quadros | V04 3,15–3,25 | `F.fatias(ctx, L, t, caixa, fn, { n: 6, amp: 30 })` |
| **Exposure / Levels animado** (mergulho de luminância) | branco vira preto passando por cinzas | 450 ms | V09 2,00–2,90 | cor de fundo por `F.misturaLinear(c0, c1, p)` (luz linear: sem "cinza sujo" no meio) |
| **Levels: preto de saída** | nenhum pixel chega a preto puro | regra G2 da auditoria (≤ 0,5 % com RGB < 8) | todo mundo escuro da OpenMind | `C.piso(ctx, [11, 4, 6])` no fim da cena escura (OM-R000) |
| **Fractal Noise** + máscara (geada, textura) | textura nas bordas | contraste 200, escala 40, 30 % | V09 8,85 | `L.grain` (grão do quadro) ou ruído com `F.hash` numa máscara radial |
| **Solid branco Opacity 100 → 0** | flash de 1–2 quadros | 66 ms | V11 14,60 · V14 11,05 | `F.flash(ctx, a)` |

### 2.4 Máscaras e composição

| Efeito no AE | O que faz | Parâmetros medidos | Onde | No motor |
|---|---|---|---|---|
| **Track Matte** (Alpha / Alpha Inverted) | palavra muda de cor na borda do painel; wordmark nasce atrás do ícone | V11: 600 ms (palavra dividida). V10: 400 ms | V11 23,40–24,00 · V10 7,40–7,80 | `F.matte(ctx, L, fnMascara, fnConteudo, inverter)` |
| **Linear Wipe** com feather | revelação com borda suave | feather 60 px | V10 1,40–1,80 | `F.wipe(ctx, L, caixa, p, fn, { pena: 60, ang })` |
| **Mask** com Feather | recorte de uma área | — | todos | `ctx.clip()` (borda dura) ou `F.wipe`/`F.matte` com degradê (borda suave) |
| **Modos de mistura** (Add, Screen, Multiply, Overlay) | luz soma, sombra multiplica | luz = Add/Screen; sombra de contato = Multiply | todos | `L.layer(ctx, { op: 'lighter' \| 'screen' \| 'multiply' }, fn)` |
| **Roto Brush + Track Matte** (texto atrás da pessoa) | o sujeito cobre a base do texto | borda 2–3 px | V02 · V04 1,00–7,65 | na OpenMind não há pessoa: texto **atrás do objeto 3D** (desenhe o texto, depois o sprite por cima) |

### 2.5 Câmera, 3D e física

| Efeito no AE | O que faz | Parâmetros medidos | Onde | No motor |
|---|---|---|---|---|
| **Câmera 3D: dolly/push** | empurrão lento contínuo | OM-R000: +6 a +7,5 % por cena | V11 inteiro | `C.cam(ctx, L, { s: L.lerp(1, 1.07, L.E.io(t / dur)) })` |
| **Câmera 3D: mergulho** (entra no objeto) | escala enorme com motion blur | V11: 1 → 6 em 150 ms; recuo 5 → 1 em 850 ms | V11 2,30 · 14,65 | `kf` de escala com `'expoIn'` + `mb` 22 + `shutter` 1,0 |
| **Chicote** (whip pan entre cenas) | a cena sai rápida e a próxima entra no mesmo sentido | 150–250 ms; a cena nova **já está na tela** no 1º quadro | V09 · V11 · OM-R000 S2→S3 | `kf` de x com `'expoIn'` (saída) e `'expo'` (entrada, começando no meio do caminho) |
| **Parallax** (camadas 3D em z) | longe anda menos que a câmera, perto anda mais | OM-R000 S3: fundo 0,62–0,72, frente 1,35 | V09 · V11 · OM-R000 S3 | uma câmera por camada: `y: camY * par` ([OM-R000 S3](../13-producoes/OM-R000-calibracao/motor/cenas/03-e-se-rodasse-sozinho.js)) |
| **Null + Parent** com rotação | ícones orbitando | ≈ 30°/s | V11 25,90–27,20 | `F.orbita(cx, cy, rx, ry, n, t, 30)`: desenhe primeiro os de trás (`!frente`) |
| **Element 3D / Cinema 4D** | objeto com bisel, reflexo e sombra coerentes | — | V09 · V10 · V11 | sprite do Blender ([`tecla.py`](../ferramentas/motor/blender/tecla.py)) com a luz do mundo (`--clima`) |
| **Expressão de overshoot / inertia** | pop com rebote | V03: f ≈ 2,4 Hz, ζ ≈ 0,42. V11: f 2,0–2,4 Hz, ζ 0,45–0,5 | V03 8,20 · V11 13,2 · 33,4 | `L.mola(seg, { freq: 2.2, amort: 0.5 })` (`seg` em segundos) |
| **`wiggle(freq, amp)`** | tremor orgânico, câmera na mão, boil | 0,5–2 Hz, 2–16 px | V04 6,20–7,15 (balões) | `F.wiggle(t, freq, amp, seed)` |
| **Particular / CC Particle World** | números e notas caindo com gravidade e giro | 600–900 px/s, ±20° | V11 5,15–7,10 · 22,0–23,25 | `F.particulas(seed, n, t, { g, vy, vr, ... })` |
| **Hold keyframes / Split Layer** nos marcadores | troca seca no quadro exato da fala | 0 ms; +40–160 ms depois da palavra | V02 · V08 | corte de cena em n,5 (`from: INI - 0.5`) |

---

## 3. Os 12 que mais aparecem nas referências de motion puro (prioridade)

| # | Efeito | Por que importa | Função |
|---|---|---|---|
| 1 | Text Animator com blur por palavra/letra | é o "jeito de falar" do texto em V03, V10 e V11 | `C.letras` |
| 2 | Layer Styles (bisel, extrusão, sombra) | é o que tira a cara de "texto chapado de template" | `L.text({ fx })` |
| 3 | Motion blur da composição | todo movimento rápido das referências tem rastro | `mb` / `shutter` |
| 4 | Câmera viva (push, mergulho, chicote) | as referências nunca ficam com a câmera parada | `C.cam` + `kf` |
| 5 | Trim Paths | sublinhado, check, gráfico, rabisco: o "desenho à mão" | `F.trim` |
| 6 | Mola com overshoot | pop de pílula, bolha e botão | `L.mola` |
| 7 | Profundidade de campo + parallax | objetos em camadas: longe borrado, perto fora de foco | blur por `z` + câmera por camada |
| 8 | Typewriter + cursor | barra de busca, chat, prompt | `F.digitar` |
| 9 | Contador | número que conta até a batida | `F.contador` |
| 10 | Glow + luz gaussiana no mundo | luz de uma fonte só, nunca spotlight barato | `L.halo`, `F.brilho` |
| 11 | Rectangle Size + Roundness | linha → pílula, chip → tela | `F.morfRet` |
| 12 | Track Matte | palavra que troca de cor na borda, texto que nasce atrás | `F.matte` |

---

## 4. Receitas (combinações prontas)

| Receita | Ingredientes | Duração |
|---|---|---|
| **Slam de palavra** | `kf` de x com `'expo'` (−400 → 0) + `mb` 22 + soco de câmera (`C.soco`, +3 %) | 100 ms + 150 ms de assentar |
| **Palavra que nasce** | `C.letras` (vel 2, dur 3, dy 22–26, blur 7–8) | 2 letras por quadro |
| **Mergulho para outra cena** | escala da câmera `'expoIn'` até 6–8× no ponto de interesse + `F.blurRadial` leve + a cena nova começa em escala 1,28 → 1 | 150–300 ms |
| **Linha vira pílula vira botão** | `F.morfRet` (linha 4 px → pílula) + `L.shape` com bisel + `F.digitar` no rótulo + `L.mola` no clique | 120 ms + 400 ms |
| **Gráfico que conta a história** | `F.trim` com `cabeca` + câmera seguindo `F.ponto(pts, p)` + `F.contador` na ponta | 600–800 ms |
| **Reveal da logo (end card)** | corte casado da Orbe + `F.wipe` ou máscara na palavra + `F.varredura` 1× + `L.mola` no botão | 1–2 s |
| **Mundo escuro do V11** | base tingida + 1 luz forte num canto + 1 fraca + brilho neutro atrás do texto + objetos escuros e borrados por `z` + texto branco + `C.piso` | a cena inteira |

---

## 5. Erros que estragam o efeito (bonito × feio)

| ❌ Feio | ✅ Bonito | Por quê |
|---|---|---|
| Directional Blur "pintado" num objeto que nem se mexe | motion blur da cena no movimento real | rastro sem movimento é filtro, não física |
| 6 amostras de motion blur num chicote | 16–22 amostras, obturador 0,9–1,0 | com poucas amostras aparecem cópias em degrau |
| Glow forte em tudo | glow só na palavra-sentido ou na luz do mundo | glow em tudo = neon de template |
| RGB split e glitch por mais de 4 quadros | 2–3 quadros, numa batida de "erro" | glitch longo é clichê de vídeo de IA |
| Varredura de luz em todo elemento | 1× por vídeo (logo ou botão final) | repetir mata o "pronto, é isso" |
| Fade de cor em sRGB (cinza sujo no meio) | `F.misturaLinear` (luz linear) | o AE trabalha em linear; o meio fica limpo |
| Preto puro no mundo escuro | base tingida + `C.piso` | regra G2; o V11 é tingido |
| Typewriter com caracteres "saltando" de largura | largura contínua (`n + parcial`) e cursor colado | a câmera e a pílula seguem sem tranco |
| Efeito com `Math.random` | `F.rnd(semente)` / `F.hash` | cada worker sortearia uma coisa: o vídeo "pisca" |
| Mola de easing `back` em tudo | `L.mola` com f e ζ medidos | `back` é o overshoot genérico de IA |

---

## 6. Como acrescentar um efeito novo

1. Ache o efeito no dossiê (seção 11.1) e anote: nome no AE, tempo, parâmetros, o que significa na história.
2. Escreva a função no [`efeitos.js`](../ferramentas/motor/efeitos.js), com o nome do efeito do AE no comentário. Ela tem que ser determinística, receber `p` ou `t` e não depender de relógio.
3. Acrescente uma linha na [folha de teste](../ferramentas/motor/testes/folha-efeitos.js), rode `node motion/ferramentas/motor/testes/folha-efeitos.js motion/assets/estilo-mestre/efeitos` e **olhe** os 4 momentos.
4. Acrescente a linha na tabela da §2 e registre em [Decisões & Changelog](../00-comando/05-decisoes-e-changelog.md).

## 7. Preparação para a engenharia reversa completa do AE (próxima fase)

O dono vai pedir a engenharia reversa do After Effects. O que já está pronto e o que falta pedir:

| Já temos | Falta (pedir ao dono) |
|---|---|
| Os efeitos de cada referência catalogados com tempo e parâmetro estimado | o projeto `.aep` (ou export de keyframes) de pelo menos 1 peça, para trocar estimativa por número exato |
| Modo `recriacao` da [auditoria](../ferramentas/auditoria/README.md) (PSNR, SSIM, ΔE, pior célula) | lista dos plugins usados (Deep Glow, Saber, Element 3D, Optical Flares) e versões |
| Presets de Layer Style ajustados por mínimos quadrados no V11 (kit) | expressões usadas (mola, wiggle, contadores) em texto |
| Motor com motion blur por obturador, câmera e camadas | os renders 3D originais, se existirem, para calibrar a luz dos sprites |

Método (o mesmo do kit): recriar quadro a quadro, medir contra o original no modo `recriacao`, ajustar parâmetro por mínimos quadrados e **relatar o número real**. A regra anti-trapaça continua valendo: nunca usar pixel do original na recriação.

---

### ✅ Critério de pronto
- [x] Cada efeito das seções 11.1 dos dossiês de motion puro (V03, V04, V09, V10, V11) tem função ou receita no motor.
- [x] 20 efeitos implementados em `efeitos.js` e testados em folha (4 momentos cada).
- [x] Receitas de combinação e erros "bonito × feio" escritos.
- [x] Caminho para a engenharia reversa completa do AE descrito.
- [ ] Usar e validar em produção: varredura, contador, Track Matte e partículas ainda não estão em vídeo entregue `[VALIDAR]`.
