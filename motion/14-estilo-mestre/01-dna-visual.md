# 🎨 DNA Visual

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Descrever, com número, **o que faz um quadro parecer das referências de motion puro** (V03, V04B, V09, V10, V11; V04A como híbrido). É o "como deve parecer" que todo prompt, todo template e o [motor](../ferramentas/motor/README.md) seguem. Quem lê só este documento sabe reconhecer um quadro bom e um quadro de IA.
> **Depende de:** [Dossiês](dossies/) · [Auditoria pesada](../ferramentas/auditoria/README.md) (envelope medido) · [Método do vídeo viral](15-metodo-do-video-viral.md) · **Alimenta:** [Sistema de Cores](10-sistema-de-cores.md) · [DNA de Movimento](02-dna-de-movimento.md) · [Tipografia](03-tipografia-e-texto.md) · [Biblioteca de Elementos](09-biblioteca-de-elementos.md) · [Bonito × Feio](13-bonito-x-feio.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. O DNA em uma frase

> **Interface de vidro e objetos 3D físicos sobre uma tela neutra iluminada, com tipografia esculpida e uma única cor que acende onde a história acontece. Tudo em movimento, nada chapado.**

![Os mundos das referências](../assets/estilo-mestre/dna-visual/mundos-das-referencias.jpg)
*Um quadro claro e um escuro de cada mundo, recortados sem a interface do Instagram. Daqui a OpenMind leva só a técnica: nunca marca, texto ou pixels ([D-023](../00-comando/05-decisoes-e-changelog.md)).*

**Quais vídeos são referência de quê** (decisão do dono, [D-023](../00-comando/05-decisoes-e-changelog.md)):

| Papel | Vídeos | O que levar |
|---|---|---|
| **Visual (motion puro)** | V03, V04B, V09, V10, V11 | o visual, o movimento, a cor, a tipografia, o ritmo |
| **Híbrido** | V04A | o palco e a luz; a pessoa vira **objeto** (mundo M6) |
| **Conteúdo** | V01, V02, V05, V06, V07, V08, V12–V16 | ganchos, roteiro, regras de viralização, método; **não** o visual de pessoa falando |

---

## 1. Os 9 genes do visual

Um quadro "das referências" tem **todos** estes genes ao mesmo tempo. Faltou um, o quadro escorrega para "cara de IA" ([Anti-cara-de-IA](12-anti-cara-de-ia.md)).

| # | Gene | O que é | Número / receita | Onde aparece |
|---|---|---|---|---|
| **G-01** | **Tela neutra com luz** | o fundo nunca é cor chapada: claro com textura ou escuro tingido com luz | gelo `#F3F3F3` + grade de pontos (passo ≈ 28 px, ponto ≈ 1,2 px a 8 %) + vinheta até `#DCDCDC`; escuro **tingido** (`#0C0000`, `#071533`) com luz gaussiana | V11 todo · V03 halo · V10 gradiente |
| **G-02** | **Texto esculpido** | todo texto de destaque tem estilo de camada do After Effects: bisel suave, extrusão curta, sombra longa e macia | presets do kit em [`estilos.json`](../ferramentas/motor/estilos.json) (ajustados por mínimos quadrados contra o V11); lição L04 | V11 (todos os títulos) · V04A ("show") |
| **G-03** | **Objeto 3D ligado à palavra** | cada substantivo ou emoção da fala vira um objeto físico (plástico, porcelana, metal, vidro) | 1 objeto-herói por cena, 15–35 % da tela, luz de estúdio + sombra de contato; feito em Blender ([D-021](../00-comando/05-decisoes-e-changelog.md)) | V09 (dente, relógio, 🥶) · V11 (relógio, "?", números, notas) |
| **G-04** | **Vidro como material de interface** | barra de busca, pílula, cartão, chat: tudo é vidro | borda 1–1,5 px mais clara no topo + desfoque do fundo + sombra externa larga; translucidez ≈ 70 % | V03 (barra, chip) · V10 (cartões) · V11 (chat) |
| **G-05** | **Luz no lugar de mais cor** | halo, glow, feixe, horizonte, bloom e light leak dão drama sem pintar mais área | halo do acento a 10–35 %; glow estreito atrás de palavra (a ≈ 0,2–0,3) | V03 (horizonte) · V09 ("V" de luz, anel) · V10 (feixe) |
| **G-06** | **Profundidade em camadas** | sempre há algo na frente e algo atrás: palavra-fantasma, objeto desfocado, partículas, paralaxe | palavra-fantasma gigante a ~10 %; objeto de fundo com desfoque 8–20 px; 3 planos de profundidade | V10 ("$" desfocado, palavras-fantasma) · V09 (pilha de cartões) |
| **G-07** | **Um acento que acende** | uma cor por vídeo, escolhida pelo assunto, em 0,3–4,5 % da tela | ver [Sistema de Cores](10-sistema-de-cores.md) | todos |
| **G-08** | **Nada morto** | todo elemento em cena deriva, gira, respira ou tem câmera andando | deriva 0,5–1,5 px/s · respiração ±4–6 % de brilho · nenhum trecho parado > 0,25 s (regra G3) | todos |
| **G-09** | **Textura de captura** | o quadro tem a "sujeira" de uma câmera: grão, desfoque de lente, nitidez não perfeita | grão 3 % (overlay) · desfoque de fundo ≈ 3 px · contraste do fundo ×0,6 (lição L05: nítido demais parece falso) | V11 (medido pelo kit) |

---

## 2. O envelope: o "tamanho" de um quadro bom, medido

A [auditoria](../ferramentas/auditoria/README.md) mediu **60 quadros-chave** de V03, V04, V09, V10 e V11 e separou em dois mundos (claro: luz > 140). Um quadro novo deve cair **dentro da faixa p10–p90** do seu mundo; a regra G8 reprova quem sai de mais de 2 métricas.

| Métrica | O que mede, em palavras simples | Claro p10 · **p50** · p90 | Escuro p10 · **p50** · p90 |
|---|---|---|---|
| **luz** | brilho médio do quadro (0–255) | 201 · **218** · 238 | 11 · **29** · 64 |
| **contraste** | quanto o claro e o escuro se separam (desvio da luminância) | 33 · **42** · 54 | 21 · **42** · 64 |
| **detalhe** | quantidade de informação fina (energia de alta frequência) | 2,3 · **5,0** · 13,0 | 2,2 · **6,1** · 11,3 |
| **bordas** | fração do quadro com contorno nítido | 0,04 · **0,06** · 0,17 | 0,04 · **0,08** · 0,13 |
| **ocupação** | fração do quadro ocupada por "coisa" (texto, objeto, UI) | 0,10 · **0,24** · 0,47 | 0,11 · **0,17** · 0,42 |
| **vinheta** | centro mais claro que as bordas (positivo = vinheta) | −36 · **24** · 51 | 4 · **24** · 97 |
| **cor viva** | fração do quadro com cor saturada | 0,00 · **0,02** · 0,11 | 0,00 · **0,01** · 0,15 |
| **fundo plano** | fração do quadro sem nenhuma variação | 0,19 · **0,26** · 0,84 | 0,16 · **0,28** · 0,57 |

**Como ler na prática:**
- **Ocupação mediana de 17–24 %.** O herói (texto + objeto) ocupa **um quarto da tela**. Quadro com 5 % parece vazio; com 70 % parece slide.
- **Vinheta positiva (+24)**: o centro é mais claro que as bordas, nos dois mundos. Tela clara uniforme é "cara de template".
- **Cor viva mediana de 1–2 %**: a cor é um evento, não o fundo (o perfil antigo tinha 83–88 % de azul).
- **Fundo plano ≈ 26 %**: só um quarto do quadro é "liso". O resto tem grade, gradiente, luz, desfoque ou objeto.

---

## 3. Composição

| Regra | Número | Por quê |
|---|---|---|
| **Centro óptico** | texto e herói entre **y 42 % e 57 %** da altura (≈ 800–1100 px) | é onde o olho para no Reels; V03 e V09 medem isso |
| **Zona segura** | tudo que importa em **x 60–940 · y 250–1500** ([Specs](../07-producao/02-specs-instagram-e-render.md)) | interface do app (topo 250, base 420, trilho direito 140) |
| **1 herói por quadro** | 1 coisa grande + no máximo 2 de apoio | hierarquia: o olho sabe aonde ir em < 0,3 s |
| **Contraste de escala** | palavra-sentido **2,5–4×** maior que o contexto | V11: Regular pequeno ≈ 40 % do golpe ExtraBold |
| **≤ 7 palavras na tela** | ≤ 2 linhas; ≈ 5 palavras é o normal | V03, V09, V10 |
| **Assimetria com motivo** | objeto entra pelo canto, sai do quadro ou vaza a borda; o texto pode ficar centralizado | o perfil antigo centralizava tudo (anti-referência) |
| **Quadro 0 cheio** | o 1º quadro já tem o objeto mais forte, em movimento | lição L08; regra G4 (ocupação ≥ 0,02 no quadro 0) |
| **Vazar o quadro** | 1 elemento por cena corta na borda (palavra gigante, objeto, mão) | dá escala e "câmera"; V04B ("code" vaza), V11 (notas) |

---

## 4. Materiais: as receitas

| Material | Aparência | Receita (motor / CSS / Blender) | Onde usar |
|---|---|---|---|
| **Vidro escuro** | pílula/caixa translúcida no escuro | fill `#1E1E20` a 70 % · borda 1,5 px com gradiente vertical (topo `rgba(255,255,255,.35)` → base `.05`) · `backdrop-filter: blur(18px)` · sombra `0 20px 60px rgba(0,0,0,.45)` | barra de busca, chip, pílula de status (V03, V10) |
| **Vidro fosco claro** | janela de app no gelo | fill `#D1CFD0` a 60 % · cantos ≈ 28 px · borda 1 px branca a 60 % · sombra larga `0 30px 80px rgba(20,24,40,.18)` | janela de chat, cartão de produto (V11) |
| **Plástico 3D** | tecla, mão, "?", emoji | Blender ([`tecla.py`](../ferramentas/motor/blender/tecla.py)): Principled BSDF com coat 0,35 (rugosidade do coat 0,18), bisel arredondado de 9 segmentos (perfil 0,55), rótulo em relevo; luz key + rim; sombra de contato | objetos-herói (V09, V11; teclas da OM-R000) |
| **Texto esculpido** | título com volume | aefx, na ordem do AE: 1–2 sombras macias → extrusão curta para baixo (0,05–1,1 px no espaço da camada) → face em degradê vertical → Bevel & Emboss smooth (size 0,3–6,5 · depth 0,2–3,7 · soften 0,3–0,6). Valores ajustados contra o V11 nos 12 presets de [`estilos.json`](../ferramentas/motor/estilos.json) | todo título e número ([Efeitos AE](14-efeitos-after-effects.md)) |
| **Luz/neon** | linha ou letra que emite | traço do acento + 2 glows (6 px a 60 %, 24 px a 30 %) em `lighter` | linha de luz, anel, "V" de luz (V09) |
| **Papel** | tela tipográfica | cor chapada + grão de papel a 3 % + vinheta leve | M5 (V04B) |

---

## 5. Luz

1. **Mundo claro:** um **ponto de luz branco atrás do texto** (halo radial a 40–60 %) e vinheta escurecendo as bordas para `#DCDCDC`. A luz "segura" a leitura sem caixa atrás do texto.
2. **Mundo escuro:** 2–4 **luzes gaussianas elípticas** tingidas da cor da cena (`{x, y, rx, ry, cor, a}` somadas em `lighter`), mais escuras nas bordas. Nunca um gradiente linear de cima para baixo.
3. **Objetos:** luz de estúdio (key a 45° em cima, rim atrás) e **sombra de contato** macia (elipse borrada em `multiply`, cor do mundo, nunca preto).
4. **Luz do acento:** só em **1 elemento por vez** (o botão, a palavra, o anel). Duas coisas brilhando = nenhuma brilha.
5. **Clima do 3D:** o objeto renderizado no Blender recebe a luz do mundo (`--clima escuro-vermelho`, `escuro-azul`): no mundo vermelho, a tecla branca fica rosada nas bordas.

---

## 6. Profundidade

- **3 planos sempre:** fundo (grade, luz, palavra-fantasma) · meio (texto, UI) · frente (objeto, partícula, mão, cursor).
- **Desfoque por distância:** frente desfocada 6–14 px; fundo 8–20 px; o plano do texto sempre nítido.
- **Escala por distância:** objetos "mais perto" são maiores e passam mais rápido (paralaxe 1,5–3× a velocidade do fundo).
- **Oclusão:** um elemento passa **na frente** de outro pelo menos 1× por cena (fitas em hélice V06, notas na câmera V11, objeto cruzando o título V02).
- **Palavra atrás do objeto:** no palco (M6), a palavra gigante fica atrás do objeto-herói e o objeto a corta.

---

## 7. O que a OpenMind leva (as constantes da marca)

| Constante | Regra |
|---|---|
| **Logo** | só dos arquivos oficiais com alpha ([FONTE-009](../12-referencias/00-registro-de-fontes.md), [D-020](../00-comando/05-decisoes-e-changelog.md)), nunca redesenhada |
| **Orbe** | símbolo do end card (M0) e, no máximo, 1 aparição curta no meio como "assinatura" |
| **✦** | 1× por vídeo, em `om.blue #3178E6`, no momento da virada ou do reveal |
| **Cursor** | sempre `#3178E6` com contorno claro; clica de verdade (squash + onda) |
| **End card** | M0 · Vidro OpenMind: `#F4F8FF` ou `om.void #05080F`, Orbe com glow, nome, CTA |
| **Fontes** | ver [Tipografia](03-tipografia-e-texto.md) (Inter e Inter Display já instaladas) |

---

## 8. Os 10 sinais de que o quadro NÃO tem o DNA

| Sinal | Gene que falta | Conserto |
|---|---|---|
| fundo de cor chapada (azul cheio, roxo cheio) | G-01, G-07 | tela neutra do mundo + acento só no evento |
| texto chapado, sem volume | G-02 | preset de estilo de camada (aefx) |
| ícone genérico de banco de imagem no centro | G-03 | objeto 3D da palavra falada, com luz do mundo |
| caixa branca com sombra preta dura | G-04 | vidro: borda clara no topo, desfoque, sombra larga e macia |
| glow em tudo | G-05 | luz em 1 elemento por vez |
| tudo no mesmo plano, nítido | G-06 | 3 planos e desfoque por distância |
| 3+ cores vivas | G-07 | 1 acento + 1 semântica pequena |
| quadro parado esperando a fala | G-08 | deriva, respiração, câmera andando |
| nítido e limpo demais ("render de IA") | G-09 | grão 3 %, desfoque de lente, contraste do fundo ×0,6 |
| tudo centralizado e simétrico | composição | assimetria com motivo, vazar o quadro |

---

## 9. Checklist do DNA (por quadro-chave)

- [ ] Tela do mundo com textura ou luz (não chapada); escuro tingido, nunca preto puro.
- [ ] Todo título com estilo de camada (sombra + extrusão + bisel).
- [ ] 1 objeto-herói 3D ligado à palavra da cena (quando a cena tem substantivo concreto).
- [ ] Interface em vidro (borda clara no topo, desfoque, sombra larga).
- [ ] Luz do acento em 1 elemento só.
- [ ] 3 planos de profundidade, com desfoque por distância.
- [ ] Acento entre 0,3 % e 4,5 % (≤ ~10–20 % só em cena de interface).
- [ ] Algo se movendo em todo quadro (nenhum trecho parado > 0,25 s).
- [ ] Grão e desfoque de lente presentes.
- [ ] Métricas dentro do envelope do mundo (G8 da auditoria).

---

### ✅ Critério de pronto
- [x] Os 9 genes descritos com número e receita.
- [x] Envelope medido em 60 quadros-chave (claro × escuro), explicado em palavras simples.
- [x] Composição, materiais, luz e profundidade com receitas aplicáveis no motor.
- [x] Constantes da marca OpenMind.
- [x] Sinais de "sem DNA" com conserto e checklist por quadro.
- [ ] Validar com o dono 3 quadros da OM-R000 contra este documento `[VALIDAR]`.
