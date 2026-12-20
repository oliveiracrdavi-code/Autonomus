# 🎨 DNA de Movimento

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Ensinar **como as coisas se movem** nas referências: ritmo, curvas, câmera, transições, entrada e saída de texto, motion blur e sincronia com a fala e a música. Tudo medido frame a frame (50 ms) nos dossiês e no kit de engenharia reversa do V11. É o documento que transforma "bonito parado" em "vivo".
> **Depende de:** [DNA Visual](01-dna-visual.md) · [Método do vídeo viral](15-metodo-do-video-viral.md) · [Dossiês](dossies/) · [Tokens de movimento](../03-motion-system/01-tokens-de-movimento.md) · **Alimenta:** [Efeitos AE → código](14-efeitos-after-effects.md) · [Padrão "nada simples"](08-padrao-nada-simples.md) · [Templates](templates/README.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · [Motor](../ferramentas/motor/README.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. A tese

> **Cada movimento diz uma coisa.** Blur que foca = revelação. Escala que cresce = recompensa. Mergulho = "olha aqui dentro". Corte seco = batida. Nada se move "porque sim" e nada fica parado esperando a fala.

As referências de motion puro usam **dois extremos que funcionam**: o V11/V10/V03 (muitas transições ricas, uma por virada) e o V15/V16 (quase só corte seco, perfeito no tempo). **O que falha é o meio-termo genérico:** dissolve cruzado de 300–500 ms em tudo, texto que sobe com fade e "bounce" de template.

---

## 1. A gramática em números (o ritmo das referências)

| Medida | Valor | Fonte |
|---|---|---|
| Cortes por minuto | **26,6** (≈ 1 corte a cada 2,25 s) | V11, medido pelo kit |
| Tempo em movimento de câmera ou transição | **42,4 %** do vídeo | V11, kit |
| Eventos visuais por segundo | **≈ 3,3** (entrada, troca, saída, contador, clique) | V11, kit · mínimo da OpenMind: **1,5/s** (regra G7) |
| Duração de transição | **100–450 ms**; 600–850 ms só para câmera (seguir digitação, recuar contando) ou luz (light leak) | grupo B (V03, V04, V09, V10, V11) |
| Entrada de palavra | **100–150 ms** (2–4 quadros a 30 fps) | V03, V10, V16 |
| Stagger entre palavras | **pela fala**, nunca número fixo (100–500 ms) | V03, V07, V10, V16 |
| Texto antes da sílaba | **0–100 ms antes** (V10: ~80 ms) | V10, V16 |
| Maior trecho parado | **≤ 0,25 s** (regra G3) | todos |
| Troca de mundo | na fronteira da frase ou **no drop da música** | V11 7,12 s · V09 · V04B |

---

## 2. Curvas: como cada coisa acelera

> Regra do kit (L11): **o easing mora na chave de origem**. No motor: `L.kf(t, [[t0, v0, 'expo'], [t1, v1]])` = o trecho que começa em t0 usa `expo`.

| Uso | Curva | No motor | Equivalente CSS / AE | Por quê |
|---|---|---|---|---|
| **Entrada de texto** | ease-out exponencial, **sem overshoot** | `'expo'` ou `'out5'` | `cubic-bezier(0.16, 1, 0.3, 1)` · AE: influência de entrada ≈ 85 % | o impacto vem de blur + velocidade, não de quique (V07, V10, V11) |
| **Saída** | ease-in | `'expoIn'`, `'in'` | `cubic-bezier(0.7, 0, 0.84, 0)` | sai acelerando "para fora", como se fosse puxada |
| **Câmera (mergulho, pan, recuo)** | ease-in-out forte | `'expoIO'`, `'io'` | Easy Ease com influência 70–90 % | câmera real tem massa: acelera e freia |
| **Cartão, pílula, botão** | **mola** amortecida, overshoot ≈ 9 % | `L.mola(t, {freq: 2.2, amort: 0.6})` (amort 0,6 → 9 % de overshoot; o padrão 0,55 dá ≈ 13 %) | Spring com massa 1, stiffness ≈ 190, damping ≈ 17 | objeto físico quica um pouco; **texto não** (V16: mola só nos cartões) |
| **Recentragem de linha** | mola crítica (sem overshoot) | `L.mola(t, {amort: 1})` ou `'out'` | — | as palavras anteriores deslizam −w/2 quando entra uma nova (V03) |
| **Contador** | ease-out cúbico `1 − (1 − p)³` | `'out'` | — | medido no V16 com erro < 4 %; V11 conta 0 → 24 em 850 ms |
| **Wipe de etiqueta** | linear (≈ 2,1 px/ms) | `'lin'` | linear | rótulo mecânico (V16) |
| **Proibido** | `back` com overshoot em texto, `elastic`, bounce | — | — | "cara de easing de IA" ([IA-14](12-anti-cara-de-ia.md)) |

---

## 3. Câmera: o movimento que mais diferencia

A câmera das referências **tem motivo**: ela vai aonde a história está.

| Movimento | Mecânica | Tempo | Quando usar | Ref. |
|---|---|---|---|---|
| **Mergulho no objeto** | escala até o objeto (ou um detalhe dele) ocupar a tela | 100–150 ms | "olha o que tem aqui dentro"; troca de cena por dentro do objeto | V11 2,30 (relógio) · T40 |
| **Seguir a digitação** | zoom-in progressivo + pan acompanhando o cursor | 2,6 s | produto funcionando, prompt sendo escrito | V11 10,0–12,6 · T45 |
| **Recuo com contador** | a câmera recua de ≈ 5× para 1× enquanto o número conta | 850 ms | revelar a escala de um resultado | V11 14,65 · T48 |
| **Push lateral com blur** | a cena desliza de lado com motion blur e fantasma do acento | 250–350 ms | transição-assinatura (repetida em toda virada) | V10 · T34 |
| **Punch-in** | corte para 1,10–1,15× | 0 ms | ênfase dentro da frase | V16 · V07 |
| **Punch-out de abertura** | escala 1,8 → 1,3 → 1,05 com blur 20 → 0 | 300 ms | quadro 0: entrar "caindo" na cena | V04A 0,00 · T10 |
| **Seguir a linha de luz** | a câmera acompanha a ponta da linha desenhada | 800 ms | mecanismo, passo a passo, caminho | V09 16,4 · T30 |
| **Deriva** | 0,5–1,5 px/s de pan ou zoom contínuo | sempre | "nada morto" entre eventos | todos |

**Regra:** no máximo **1 movimento de câmera grande por cena**, e ele termina **antes** do corte (lição L10: confira as saídas 6–10 quadros antes do corte).

---

## 4. Catálogo de transições

> 64 transições medidas. As de **motion puro** (T01–T52) são a base visual; as do grupo de conteúdo (T53–T64) entram como técnica. Detalhes frame a frame em cada [dossiê](dossies/).

### 4.1 Famílias (escolha pela intenção)

| Família | O que comunica | Transições |
|---|---|---|
| **Morph** (uma forma vira outra) | continuidade, "é a mesma ideia evoluindo" | T01, T13, T24, T36, T44 |
| **Interface vira cenário** | "entramos no produto" | T03, T09, T46, T52 |
| **Mergulho / zoom** | "olha aqui dentro" | T26, T27, T34, T38, T40, T41, T48 |
| **Colapso** | "fecha o assunto" | T05, T06 |
| **Corte seco com motivo** | batida, música, fim de frase | T18, T23, T28, T42, T53 |
| **Luz** | revelação, virada | T29, T31, T47, T60 |
| **Física** (objeto, onda, painel) | troca de mundo com corpo | T25, T50, T51, T61 |
| **Velocidade** (whip, slam, push) | energia, sequência | T12, T15, T32, T34 |
| **Digital** (glitch, scramble, aberração) | erro, troca de palavra | T19, T21, T33 |

### 4.2 Motion puro (V03, V04, V06, V09, V10, V11)

| # | Nome | Mecânica | ms | Ref. |
|---|---|---|---|---|
| T01 | Morph texto → linha → barra | texto desfoca (≈ 8 px), achata (Y 0,4), vira linha 2 px, engrossa, vira pílula de vidro e estica | 350 | V03 1,65 |
| T02 | Limpeza + encolhimento | texto digitado sai em blur + fade; a barra encolhe para a largura do chip | 200 | V03 3,70 |
| T03 | **UI expande e vira o fundo** | clique · chip fica branco · retângulo cresce e cobre o quadro já com o mundo novo | 300 | V03 4,55 |
| T04 | Saída por escala + blur direcional | escala ≈ 1,15 e borra para cima | 100 | V03 6,55 |
| T05 | **Colapso ao ponto** | tudo encolhe até um ponto central, ease-in | 100 | V03 8,20 |
| T06 | Ícone vira palavra | ícone encolhe (80 ms) e no lugar surge a palavra (0,6 → 1 + blur-in) | 100 | V03 8,80 |
| T07 | Promoção de título | título sobe para y ≈ 29 % e encolhe (cap 100 → 64) com blur vertical | 100 | V03 9,30 |
| T08 | Troca de estado de botão | texto antigo → novo em cross-dissolve + preenchimento do estado | 100 | V03 10,15 |
| T09 | Painel sobe + elemento compartilhado | painel branco sobe com motion blur; a pílula desce e vira a 1ª linha (FLIP) | 250 | V03 10,50 |
| T10 | **Punch-out de abertura** | escala 1,8 → 1,3 → 1,05; blur 20 → 0; 2 cópias fantasma | 300 | V04A 0,00 |
| T11 | Revelação por cometa | o texto aparece atrás da cabeça de um traço luminoso | 350 | V04A 0,25 |
| T12 | **Slam lateral** | palavra de x −400 px ao lugar com blur horizontal 80 → 0, depois 1,04 → 1 | 100 + 200 | V04A 1,00 |
| T13 | Morph pílula → ícone + glitch + scramble | o cursor agarra, o contorno dissolve, a pílula vira ícone de vidro | 500 | V04A 3,05 |
| T14 | Saída em rastro | as palavras deslizam deixando 5–6 ecos no acento | 450 | V04A 4,20 |
| T15 | **Corte em movimento** | o plano seguinte já começa andando (continuidade de vetor) | 0 | V04A 4,70 |
| T16 | Glow-out + corte | a palavra 3D estoura em glow/blur e corta | 150 | V04A 5,90 |
| T17 | Emenda de loop | o último quadro ≈ o primeiro; o áudio some 300 ms antes | 300 | V04A 7,40 |
| T18 | **Corte seco no beat + troca de mundo** | fundo e tinta invertem; palavra nova com blur-in vertical 50–100 ms | 0 + 50–100 | V04B 9,35 |
| T19 | Glitch de pixels | 8 → 12 blocos desfocados no acento, somem em 5 quadros; o texto novo nasce durante | 100–250 | V06 0,10 |
| T20 | Anel halftone como wipe | anel de pontos cresce do centro; o que fica dentro some | 150 | V06 1,05 |
| T21 | Zoom-out com feixe + pixels | escala 1,0 → 0,55 com blur radial e feixe vertical | 100 | V06 1,85 |
| T22 | Saída por desfoque | cards: blur 0 → 20 px e sobem 60 px | 100 | V06 2,75 |
| T23 | Corte seco com punch-in + respiro | escala 1,0 → 1,15 no corte, 150 ms sem texto | 0 (+150) | V06 4,25 |
| T24 | **Morph de objeto** | blob ≈ 3× entra girando, encolhe e vira o símbolo; especular contínuo | 550 | V09 0,05 |
| T25 | Troca vertical de objeto | o objeto sai pelo topo; o próximo sobe desfocado e foca | 600 | V09 1,30 |
| T26 | **Mergulho de luminância** | branco → preto por cinzas (`#F1F1F1 → #D8D8D8 → #8E8E8E → #333333 → escuro`), com o próximo elemento já nascendo | ~450 + 400 | V09 2,00 |
| T27 | Zoom-out de close extremo | objeto a ≈ 4× recua para 1× com motion blur | 200 | V09 8,20 |
| T28 | Corte seco preto ↔ branco | troca de mundo no fim da frase | 0 | V09 8,90 |
| T29 | Explosão de luz + recuo | letra de luz estourada (bloom) recua para dentro de um anel | 350 | V09 11,10 |
| T30 | Câmera segue a linha de luz | a linha é desenhada e a câmera acompanha a ponta | 800 | V09 16,40 |
| T31 | Light leak | clarão branco com franja arco-íris revela a cena seguinte | 600 | V09 18,70 |
| T32 | Whip de texto | a frase entra da direita com motion blur horizontal forte | 200 | V09 24,60 |
| T33 | Aberração cromática | separação RGB na última palavra (fim/loop) | 100 | V09 31,75 |
| T34 | **Mergulho para cinza + push** (assinatura do V10) | a tela cai para cinza médio `#959495` em ~100 ms, desliza de lado com blur e fantasma do acento, corta; sempre com um grave | 250–350 | V10 (6×) |
| T35 | Escala com blur | palavra entra grande no topo e encolhe para o centro | 150 | V10 0,75 |
| T36 | Linha → pílula + troca de matiz | linha cresce na vertical e vira pílula; vermelho → acento | 200 | V10 5,25 |
| T37 | Ícone → wordmark | o nome sai de trás do ícone para a direita (máscara) com motion blur | ~400 | V10 7,00 |
| T38 | **Clique → zoom radial ao cheio** | squash do botão + anéis de eco; zoom radial até a cor cheia (90–95 %) | 450 | V10 27,00 |
| T39 | Fade para escuro tingido | o cheio escurece até um escuro da mesma matiz | 600 | V10 29,80 |
| T40 | **Mergulho no objeto** | a câmera entra no relógio até o mostrador ocupar a tela | 100–150 | V11 2,30 |
| T41 | **O ícone engole a tela** | o ícone escala até cobrir o quadro, desfoca e escurece | 150 | V11 4,85 |
| T42 | **Corte escuro → claro no drop da música** | troca de mundo exatamente na entrada da trilha | 0 | V11 7,10 |
| T43 | Foto em tela cheia → cartão | a foto encolhe e ganha cantos e borda tracejada | 300 | V11 8,10 |
| T44 | **Morph de UI (cartão → pílula)** | a mão agarra; o cartão inclina em 3D (≈ 20°), fica no acento e achata em pílula | 400 | V11 9,40 |
| T45 | **Câmera segue a digitação** | zoom-in progressivo e pan com o cursor de texto | 2 600 | V11 10,00 |
| T46 | Vidro emerge | quadrado de vidro fosco cresce e vira a janela de chat | 600 | V11 12,60 |
| T47 | Flash branco | 1–2 quadros brancos | 33–66 | V11 14,60 |
| T48 | **Recuo de câmera com contador** | recua de ≈ 5× para 1× enquanto o número conta | 850 | V11 14,65 |
| T49 | Pan por caminho tracejado | a cena sai à esquerda; o próximo objeto entra por um caminho tracejado | 400 | V11 16,40 |
| T50 | **Onda líquida** | onda da cor do mundo novo sobe de baixo e cobre o quadro | 200 | V11 19,40 |
| T51 | **Objetos na câmera** | notas voam na direção da lente e cobrem o quadro | 250 | V11 23,00 |
| T52 | **Painel que divide a palavra** | painel branco sobe (y 85 % → 45 %) completando a palavra em outra cor, depois cobre o quadro | 600 + 200 | V11 23,40 |

### 4.3 Do grupo de conteúdo (técnica aproveitável no motion)

| # | Nome | Mecânica | ms | Ref. |
|---|---|---|---|---|
| T53 | Corte seco + troca de camada no mesmo quadro | rótulo, contador e legenda trocam no quadro exato do corte | 0 | V15 |
| T54 | **Blur → nítido** (revelação cara) | o "depois" já está no lugar, desfocado ≈ 25–35 px; metade em 150 ms, nítido em 350 ms | 350 | V08 6,20 |
| T55 | Blur para branco | o "antes" desfoca (0 → 40 px) e clareia até quase branco | 200 | V08 11,05 |
| T56 | Letras pelos lados | 2 palavras entram de lados opostos (±420 px) e param sem overshoot | 350 | V08 11,55 |
| T57 | **"Limpa a página"** | todos os elementos saem juntos: opacidade 1 → 0 + blur 0 → 10 px | ≈ 100 | V16 (19×) |
| T58 | Wipe de etiqueta | máscara retangular L → R, velocidade constante | 150 | V16 |
| T59 | **Sobras** | setas e riscos ficam 1–3 quadros depois de a página sumir (sinal humano) | 50–150 | V16 |
| T60 | Light leak na fronteira da frase | clarão amarelo-branco → laranja → resíduo escuro e limpa | 100–200 | V07 (10×) |
| T61 | Transição por objeto | um aparelho sobe de baixo, cresce e cobre o quadro | 300 | V07 10,70 |
| T62 | Burst + mergulho (match cut) | fotos explodem com rotação e blur, o fundo escurece e a câmera mergulha numa delas | 450 | V07 18,65 |
| T63 | Respiro de legenda | 2–3 quadros sem texto antes do 1º bloco da frase nova | 100–150 | V15 |
| T64 | Punch-in de ênfase | corte para ≈ 1,14× | 0 | V16 · V07 |

### 4.4 As 6 leis de transição
1. **Nenhum fade preto simples.** Passagens são morph, expansão, colapso, mergulho, corte em movimento ou corte seco **com motivo** (beat, fim de frase, drop).
2. **1 transição-assinatura por vídeo**, repetida em todas as viradas grandes (V10: T34 seis vezes). Ela vira a identidade do vídeo.
3. **A transição grande cai na fronteira da frase.** Dentro da frase, só cortes de ênfase (punch-in, troca seca).
4. **A cena sai inteira** (T57) ou se transforma (morph). Nada sai palavra por palavra.
5. **Motion blur em todo movimento rápido** (slam, painel, whip, push, mergulho).
6. **Som em toda transição:** whoosh, grave, impacto ou clique. O áudio pode adiantar o quadro em ~100 ms (V03).

---

## 5. Catálogo de animações de texto

| # | Nome | Mecânica | ms · curva | Stagger | Ref. |
|---|---|---|---|---|---|
| A01 | **Blur-in por palavra** | blur 10–12 px → 0, opacidade 0 → 1, escala 1,05–1,10 → 1 | 100 · expo-out | 100–150 ms (menor em palavras curtas) | V03 |
| A02 | **Recentragem viva** | linha centralizada; quando entra uma palavra, as anteriores deslizam −w/2 | ≈ 150 · mola crítica | — | V03 |
| A03 | Assentar sem recentragem | palavras já no lugar entram 8 % maiores e ~12 px abaixo | 100–150 · expo-out | 120–150 ms | V03 |
| A04 | **Digitação humana × máquina** | humano 28 car/s com jitter ±15 % e +120 ms a cada 3º espaço; máquina 56 car/s sem jitter; cursor pisca 530 ms | — | — | V03 |
| A05 | Digitação com câmera | ≈ 20 car/s, câmera acompanha o cursor; fade por letra (~2 letras por quadro, fade em 3 quadros, lição L09) | 2 600 · io | — | V11 |
| A06 | Revelação por cometa | máscara cuja borda acompanha a cabeça de um traço | 350 · io | — | V04A |
| A07 | Write-on de script | traço desenhado (Trim Paths) com glow constante | 200 | — | V04A |
| A08 | **Slam** | lateral: −400 px → 0 + blur horizontal 80 → 0, assenta 1,04 → 1 · escala: 1,2 → 1,0 + blur 16 → 0 | 300 · expo-out | — | V04A |
| A09 | Glitch de fatias | 6 fatias horizontais com deslocamento ±12–30 px e RGB 4 px (remove 1 palavra) | 3 quadros | — | V04A |
| A10 | **Scramble** | glifos aleatórios por caractere e pouso na palavra nova (troca 1 palavra) | 2 quadros | — | V04A · V10 |
| A11 | Eco de saída | 6 cópias, opacidade 0,7ⁿ, tingidas do acento, +600 px | 300 · in | — | V04A |
| A12 | **1 palavra por batida** | entra de y −40 px com blur 30 → 0 e deriva +6 px até o corte | 50–100 · expo-out | = período do beat (0,58–0,61 s) | V04B |
| A13 | **Degraus → linha** | cada palavra entra numa altura diferente; no fim da frase todas alinham | 100 + 300 · mola suave | pela fala | V06 · V10 |
| A14 | Troca de fonte pelo papel | a palavra muda de família quando muda de papel | — | — | V06 |
| A15 | Palavra a palavra + 1 colorida | troca a linha inteira quando a frase muda; só a palavra-sentido no acento | 100–200 · expo-out | pela fala | V09 |
| A16 | Whip | entra da direita com motion blur horizontal forte | 200 · expo-out | — | V09 |
| A17 | **Blur-in antecipado** | cada palavra entra ~80 ms antes de ser dita | 100 · expo-out | pela fala | V10 |
| A18 | Revelação L→R com borda suave | wipe com borda desfocada | 400 · io | — | V10 |
| A19 | Escala com blur | 1,6 → 1,0 com blur ≈ 8 px → 0 | 150–400 · expo-out | — | V10 · V11 |
| A20 | "Acende" | a palavra passa de cinza a preto | ≈ 150 `[VERIFICAR]` | — | V10 |
| A21 | Empurrão | a palavra cresce e engrossa | ≈ 200 · mola `[VERIFICAR]` | — | V10 |
| A22 | Reticências uma a uma | letra entra deslizando; os 3 pontos aparecem 1 a 1 | ≈ 100 por ponto | 100 ms | V11 |
| A23 | **Contador 3D** | números extrudados contam (6–7–8–10; 0 → 24); começam no valor certo (lição L12) | 850 · out | — | V11 |
| A24 | Saturação | a palavra entra rosada/transparente e satura até o vermelho | ≈ 300 `[VERIFICAR]` | — | V11 |
| A25 | **Palavra dividida entre mundos** | metade num mundo; a outra chega num painel que sobe em outra cor | 600 · expo-out | — | V11 |
| A26 | Pílulas com mola | pílula pequena com glow cresce e empilha (1 por verbo falado) | ≈ 300 · mola | 0,9 s (pela fala) | V11 |
| A27 | **Palavra acende com blur** | opacidade 0 → 1 + blur ~10 → 0, sem deslocamento; no início da sílaba (±100 ms) | 150 · expo-out | pela fala | V16 |
| A28 | Payoff por último | a linha do acento entra na palavra-chave da voz | idem | — | V16 |
| A29 | Sobe de baixo com motion blur | +0,5 em → 0, blur vertical 10–16 → 0, sem overshoot | 100–200 · expo-out | — | V07 |
| A30 | Empurra a pilha | entra pela lateral e empurra o bloco anterior para fora | 200 | — | V07 |
| A31 | **Blur → nítido com escala** | escala 1,1 → 1,0 e blur ≈ 12 → 0 (palavra-golpe em caixa-alta) | 100–150 · expo-out | — | V07 |
| A32 | Troca com bloom e franja | a palavra troca no mesmo lugar com RGB ≈ 8 px → 0 e bloom 30 → 0 | 150 | — | V07 |
| A33 | **Rack focus tipográfico** | camadas de trás desfocam 12–16 px; a palavra recua (0,88×) e vira contorno | 800 | — | V07 |
| A34 | Karaokê de brilho | gradiente quente varre cada palavra | ≈ 150 por palavra | pela fala | V07 |
| A35 | Número com pulso | o número troca a cada tique com pulso de escala | 150–200 · out | tique fixo | V12 |
| A36 | Digitação seca | letra a letra sem fade, ≈ 25 ms por caractere | linear | — | V08 |

**Saídas de texto permitidas:** blur + achatamento (morph), escala + blur direcional, colapso ao ponto, eco, glitch, scramble, whip, "limpa a página". Cross-dissolve **só** para troca de estado de botão.

---

## 6. Sincronia: fala, música e som

| Regra | Número | Ref. |
|---|---|---|
| **Texto antes da sílaba** | entra 0–100 ms **antes** de ser dito (âncora − 30 a −80 ms) | V10 · V16 |
| **Troca de mundo no drop** | a trilha entra no corte escuro → claro | V11 7,12 s |
| **Transição grande na fronteira da frase** | nunca no meio de palavra | V07 · V15 · V16 |
| **Objeto na palavra** | o objeto aparece **na** palavra que ele ilustra | V09 · V11 · V14 |
| **Número junto da fala** | o contador começa quando o número é dito e termina antes da próxima frase | V11 · V12 |
| **Som em toda transição** | whoosh (movimento), grave (mergulho/troca de mundo), clique (UI), impacto (slam) | V03 · V10 · V11 |
| **Beat como régua** | no mundo tipográfico (M5), 1 palavra por batida (0,58–0,61 s) | V04B |
| **Vídeo sem locução** | o texto é a voz: leitura confortável ≈ 3–4 palavras por segundo, com respiro de 100–150 ms entre frases | V03 · V04B · V09 |

---

## 7. Motion blur e obturador

| Situação | Amostras (`mb`) | Obturador (`shutter`) | Ref. |
|---|---|---|---|
| Parado ou deriva lenta | 1–6 | 0,5 (180°) | padrão do motor |
| Movimento rápido (slam, whip, painel, push) | **16–22** | 0,6–0,9 | lição L06 (o kit mediu 16–22 sem "degrau") |
| Mergulho e objetos na câmera | **22** + modo passo (`L.fxPasso(0.03)`) | 0,9–1,0 | OM-R000 cena 1 |
| Blur direcional de slam | — | — | 80 px na horizontal → 0 em 100 ms (V04A) |

**Regras:**
- Os cortes ficam em **n,5** (meio do quadro): a cena começa em `INI − 0,5` (lição L07), senão o motion blur "vaza" a cena anterior.
- Motion blur com degrau (amostras visíveis) é pior que nenhum: suba `mb` até sumir o degrau.
- Texto parado nunca recebe motion blur; texto entrando, sim.

---

## 8. "Nada morto": o movimento entre os eventos

- **Deriva:** todo plano anda 0,5–1,5 px/s (pan, zoom ou rotação de 0,1–0,3°/s).
- **Respiração:** luzes e halos oscilam ±4–6 % de brilho em 2–4 s.
- **Objetos 3D:** giram 5–15°/s ou balançam (seno de 2–3 s).
- **Partículas:** poeira de luz a 3–8 % de opacidade no escuro, derivando para cima.
- **Cursor:** pisca 530 ms quando parado (V03); some depois de 1,5 s sem uso.
- **Limite:** o maior trecho sem nenhum evento novo é 0,25 s de quadro parado (G3) e ~1,5 s sem evento (G7 pede ≥ 1,5 eventos/s na média).

---

## 9. Como fazer no motor (resumo)

| Quero… | Faço |
|---|---|
| keyframe com curva | `L.kf(t, [[0, 0, 'expo'], [4, 1]])` (curva na chave de origem) |
| mola | `L.mola(seg, { freq: 2.2, amort: 0.6 })`, com `seg` = segundos desde o início do movimento (a mola assenta em ~1,6 s) |
| blur de entrada | `L.layer(ctx, { blur: 12 * (1 - p), alpha: p }, g => …)` |
| motion blur | na cena: `mb: f => (rapido ? 22 : 6)`, `shutter: f => (rapido ? 0.9 : 0.5)` |
| zoom rápido sem travar | `L.fxPasso(0.03)` no início do `draw` e `L.fxPasso(0)` no fim |
| corte limpo | `from: INI - 0.5, to: FIM - 0.5` |

Detalhes e efeitos do After Effects em código: [Efeitos AE → código](14-efeitos-after-effects.md) e [README do motor](../ferramentas/motor/README.md).

---

## 10. Checklist de movimento (QC)

- [ ] ≥ 1,5 eventos por segundo (meta: ~3/s nas cenas de produto).
- [ ] Nenhum trecho parado > 0,25 s; tudo deriva ou respira.
- [ ] Transições de 100–450 ms (câmera e luz até 850 ms).
- [ ] 1 transição-assinatura repetida nas viradas.
- [ ] Texto entra 0–100 ms antes da sílaba; nenhuma palavra entra "atrasada".
- [ ] Entrada de texto com expo-out e blur, sem overshoot; mola só em cartões e pílulas.
- [ ] Motion blur sem degrau em todo movimento rápido; cortes em n,5.
- [ ] Toda transição tem som.
- [ ] Nenhum dissolve cruzado genérico; nenhum fade preto simples.
- [ ] Saídas conferidas 6–10 quadros antes de cada corte.

---

### ✅ Critério de pronto
- [x] Ritmo das referências em números (cortes/min, eventos/s, durações).
- [x] Curvas com equivalente no motor, em CSS e no AE.
- [x] Câmera com motivo: 8 movimentos medidos.
- [x] 64 transições e 36 animações de texto catalogadas, com fonte.
- [x] Sincronia com fala, música e som; motion blur e obturador.
- [x] Ponte para o motor e checklist.
- [ ] Validar os itens `[VERIFICAR]` (A20, A21, A24) numa segunda passada a 60 fps.
