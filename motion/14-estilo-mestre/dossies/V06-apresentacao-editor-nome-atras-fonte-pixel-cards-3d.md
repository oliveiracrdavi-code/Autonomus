# 🎨 V06 — Autoapresentação de editor: nome gigante atrás da cabeça, palavra-valor em fonte pixel e cards 3D orbitando a pessoa

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** dossiê completo do vídeo de referência V06 (FONTE-004): o que ele diz, como foi construído frame a frame e como a IA reproduz esse padrão para a OpenMind.
> **Depende de:** [Registro de Fontes](../../12-referencias/00-registro-de-fontes.md) · [OM-00](../../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · **Alimenta:** [DNA Visual](../01-dna-visual.md) · [DNA de Movimento](../02-dna-de-movimento.md) · [Método Criativo](../04-metodo-criativo.md) · [OM-06](../../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

---

## 0. Ficha técnica

| Campo | Valor |
|---|---|
| ID · fonte | V06 · FONTE-004 |
| Arquivo original (não versionado) | `7f3159ca-ScreenRecording_12-17-2026_23-01-59_1.mp4` (15 MB) |
| Gravado em | 2026-12-17 (gravação de tela do app do Instagram) |
| Duração · resolução · fps | 7,80 s · tela 1290×2796 · 59,94 fps (AAC 44,1 kHz estéreo). Reel 9:16 na faixa 0–91,07 % da tela; medidas em 1080×1920 (a largura visível equivale a 973 px do quadro; x = 53 + px visível) |
| Frames analisados (1 a cada 50 ms) | 156 |
| Loop | **≈ 7,0 s**: 0,00–0,05 é a cauda do ciclo anterior; o glitch de 0,10 é o recomeço; em 7,00 o ciclo recomeça igual |
| Criador visível | @mr_xyric (crédito público) |
| Idioma e tipo de áudio | inglês, **voz masculina gravada em estúdio** + trilha baixa; texto sincronizado palavra a palavra |
| Sinais de desempenho visíveis | 1.870 curtidas · 210 comentários · 70 reposts · 1.458 envios · **2.359 salvamentos (1,26× curtidas)**; legenda "DM for Premium Edit 🧊" |
| Arquétipo | **autoapresentação de prestador de serviço** (talking-head sentado em estúdio branco) com tipografia cinética sincronizada à fala, nome atrás da cabeça e portfólio em cards 3D |
| Tema | editor de motion se apresenta e pede DM de quem precisa de edição de vídeos curtos |

## 1. Em uma frase
Um homem de preto numa poltrona caramelo, num estúdio branco infinito, diz quem é e o que faz em 7 segundos, enquanto cada palavra falada explode na tela em vermelho: o nome gigante passa **atrás da cabeça**, um glitch de pixels troca as cenas, fitas vermelhas giram em volta do corpo, a câmera recua e revela **cards 3D do portfólio flutuando** sobre ele, e a promessa ("COMMITED EDITOR") e o CTA ("DM") aparecem numa **fonte pixelada** diferente de todo o resto.

## 2. Transcrição integral

| Tempo (s) | Fala (fiel, corrigida) | Observação (ênfase, pausa, tom) | Tradução PT-BR |
|---|---|---|---|
| 0,00–2,40 | "Hi, I'm [nome], a motion graphics video editor." | tom simpático e rápido; palavras: Hi 0,00 · I'm 0,34 · [nome] 0,46 · a 1,14 · motion 1,16 · graphics 1,42 · video 1,76 · editor 2,12 | "Oi, eu sou o [nome], editor de vídeo de motion graphics." |
| 2,60–6,62 | "If you're looking for a committed editor who can edit your short-form content, just DM me." | ênfase em "committed" (3,34) e "DM" (6,14); If 2,60 · you're 2,72 · looking 2,84 · for 3,02 · a 3,24 · committed 3,34 · editor 3,66 · who 4,12 · can 4,40 · edit 4,56 · your 4,82 · short 5,02 · -form 5,26 · content 5,50 · just 6,00 · DM 6,14 · me 6,38 | "Se você procura um editor comprometido que edite seu conteúdo curto, é só me mandar DM." |
| 6,80–7,78 | "Hi, I'm [nome]." | **recomeço do loop**: a fala emenda sem corte audível | "Oi, eu sou o [nome]." |

Velocidade: **3,60 palavras/s** (alta, mas legível porque cada palavra-chave vira imagem).

## 3. Todos os textos na tela
Tamanhos @1080×1920. Posição = centro em % do quadro. Todo o texto mora no **terço superior** (y 230–620), acima da cabeça ou atrás dela.

| Entra (s) | Sai (s) | Texto exato | Tipo | Tipografia | Cor (hex) | Posição (% x,y) | Tamanho (px) | Animação entrada/saída (ms) |
|---|---|---|---|---|---|---|---|---|
| 0,20 | 1,15 | "hi, I'm" | kicker | **itálica condensada** pequena, minúsculas | vermelho #D1001C | (29, 15) · x 240–412 | cap ≈ 42 | sai do glitch de pixels em **degraus** (palavras em alturas diferentes 0,20–0,35, assentam 0,40); sai no anel halftone |
| 0,35 | 1,20 | "[NOME]" | nome | grotesca **Black Itálica**, caixa-alta, tracking −1 % | gradiente #D1001C → #B4163D | (50, 19) · x 188–892 | cap ≈ 134 | aparece inteiro em 1 frame no fim do glitch; **a cabeça cobre "P" e "E"**; marca-texto vermelho passa 0,60–0,90; sai por **anel halftone** 1,05–1,20 |
| 1,20 | 1,85 | "a motion" | kicker | grotesca Regular, minúsculas | #111111 | (40, 15) · y ≈ 276–300 | cap ≈ 26 | palavra a palavra ("a" 1,20; "motion" 1,25) |
| 1,40 | 1,85 | "graphics" | palavra-golpe | grotesca **Black**, minúsculas, tracking −2 % | #C10015 com miolo #9A0008 | (50, 19) · x 172–907 (com "a motion") · y 300–422 | altura x ≈ 82 | entra 1,40–1,55 com uma fita vermelha dando a volta; hold até o zoom-out |
| 1,95 | 2,85 | "a motion / graphics / video editor" | pilha | idem, menor (escala ≈ 0,55 pelo zoom-out) | #111111 / #C10015 / #111111 | (50, 38) | "graphics" altura x ≈ 45 | chega com o zoom-out; sai com o blur dos cards |
| 2,90 | 3,55 | "if you are looking for a" | frase | grotesca **condensada Regular**, minúsculas | #100F0F | (50, 20) · x 243–837 · y 374–422 | cap ≈ 36 | palavras **pulam em degraus** (baselines diferentes) e **assentam numa linha** em ~300 ms |
| 3,60 | 4,20 | "COMMITED EDITOR" (grafia do original, com 1 "T") | promessa | **fonte pixel/bitmap**, caixa-alta | gradiente L→R #E0123A → #8E0E1E + sombra em bloco #6D0004 | (51, 25) · x 147–962 · y 430–575 | cap ≈ 86 | **glitch de pixels** 3,55–3,65 e já está no lugar; partícula vermelha flutua |
| 4,45 | 5,05 | "who can edit your" | frase | condensada Regular | #111111 (forte #060606) | (50, 24) · x 272–808 · y 337–575 | cap ≈ 38 | palavras em degraus → assentam em 4,85 |
| 6,05 | 6,95 | "just DM me" | CTA | "just"/"me" condensada Regular preta; **"DM" em pixel vermelho com extrusão vermelho-escura** | #111111 · #D1001C / #6D0004 | (52, 25) · y 345–613 | "DM" cap ≈ 120 | palavras escalonadas 6,05–6,25; um card gira e entra à direita 6,15–6,30 |
| 1,95 | 2,85 | "XYRIC" + selos "?" e "next" | rótulos de card | sans bold caixa-alta | selos vermelhos #D1001C com texto branco | nos cards (topo) | ≈ 18–24 | acompanham os cards 3D |

## 4. Linha do tempo shot a shot
| # | Início–fim (s) | Duração | O que se vê | Texto | Movimento | Transição de saída | Som |
|---|---|---|---|---|---|---|---|
| 1 | 0,00–0,10 | 0,10 | cauda do loop: nome na tela | "hi, I'm [NOME]" | — | **glitch de pixels vermelhos** | ataque 0,06 |
| 2 | 0,10–0,35 | 0,25 | blocos vermelhos desfocados (8–14 por quadro) espalham e encolhem sobre a pessoa | "hi" surge | blocos 140 → 40 px | blocos somem | estalo digital |
| 3 | 0,35–1,05 | 0,70 | plano fixo: homem sentado; nome gigante atrás da cabeça; **marca-texto vermelho** varre o nome (0,60–0,90); **rabisco de pincel** vermelho perto das pernas (0,85–1,00) | "hi, I'm / [NOME]" | nome desliza ~20 px para a direita | **anel de pontos halftone** cresce e apaga o nome | — |
| 4 | 1,05–1,85 | 0,80 | **2 fitas vermelhas finas em hélice** giram em volta do corpo (1,15–1,45); "graphics" nasce com uma fita dando a volta | "a motion / graphics" | fitas passam **na frente e atrás** do corpo | **zoom-out com feixe vertical vermelho + anel de pixels** (1,85–1,95) | impactos 1,28 · 1,51 |
| 5 | 1,95–2,85 | 0,90 | plano aberto: homem pequeno embaixo; **cards 3D inclinados** (molduras brancas, sombras, selos "?" e "next") flutuam acima; pilha de texto no meio | "a motion graphics video editor" | cards flutuam (±10 px, rotação ±3°) | cards desfocam e saem (2,75–2,85) | impacto 2,43 |
| 6 | 2,85–3,55 | 0,70 | estúdio livre acima da cabeça; palavras pulam e se alinham; **cursor de seta preto** voa (3,00–3,45); **barra vermelha** se desenha (3,45–3,55) | "if you are looking for a" | degraus → linha (300 ms) | **glitch de pixels** (3,55–3,65) | impacto 3,21 |
| 7 | 3,60–4,20 | 0,60 | promessa em fonte pixel com sombra em bloco | "COMMITED EDITOR" | hold com partícula | **corte seco com punch-in** | impacto 3,97 |
| 8 | 4,25–4,40 | 0,15 | **punch-in ~1,15×** sem texto (respiro) | — | — | corte | — |
| 9 | 4,45–5,05 | 0,60 | palavras em degraus assentam | "who can edit your" | degraus → linha | **zoom-out** (5,10) | — |
| 10 | 5,10–6,00 | 0,90 | **cards de vídeo vertical voam com motion blur** e orbitam a pessoa (miniaturas de trabalhos variados) | (a fala diz "short-form content": os cards SÃO o conteúdo) | órbita + profundidade | — | — |
| 11 | 6,05–6,95 | 0,90 | CTA com "DM" em pixel 3D; um card **gira 180°** e entra à direita (6,15–6,30) | "just DM me" | palavras escalonadas | **corte com zoom-out + glitch de pixels** (7,00) | impacto 7,04 |
| 12 | 7,00–7,80 | 0,80 | recomeço: "hi, I'm" (7,30–7,75) | "hi, I'm" | = shots 2–3 | — | "Hi, I'm…" |

## 5. O gancho (0–3 s) a cada 100 ms
![V06 gancho 0–3 s a cada 100 ms](../../assets/referencias-videos/V06/V06-gancho.jpg)

| t (s) | O que acontece |
|---|---|
| 0,0 | cauda do loop: "hi, I'm / [NOME]" vermelho com o homem sentado no estúdio branco |
| 0,1 | **glitch**: blocos vermelhos grandes e desfocados (≈ 120 px) cobrem o centro e a cabeça |
| 0,2 | blocos menores e espalhados; "hi" pequeno surge à esquerda |
| 0,3 | blocos quase sumindo; "hi," e "I'm" em alturas diferentes (degraus) |
| 0,4 | "hi, I'm" assentado + "[NOME]" inteiro, atrás da cabeça |
| 0,5 | hold; o nome desliza de leve |
| 0,6 | borrão vermelho (marca-texto) na ponta direita do nome |
| 0,7 | o marca-texto varre para a esquerda, sobre "hi, I'm" |
| 0,8 | marca-texto na borda esquerda; nome completo e mais saturado |
| 0,9 | traço vermelho começa perto dos pés (rabisco) |
| 1,0 | rabisco de pincel vermelho na altura das pernas; nome ainda lá |
| 1,1 | **anel de pontos halftone** grande envolve o nome; as letras ficam rosadas (apagando) |
| 1,2 | "a motion" pequeno no topo; "I'm" fantasma; banda halftone no rodapé; fitas vermelhas nas pernas |
| 1,3 | fitas vermelhas cruzam o tronco (hélice); gradiente de pontos embaixo |
| 1,4 | "graphics" nascendo em vermelho com uma fita dando a volta pela cabeça |
| 1,5 | "a motion / graphics" completo; a fita se dissolve |
| 1,6 | hold limpo (bloco x 172–907, y 276–422) |
| 1,7 | hold |
| 1,8 | barra vertical vermelha aparece no canto inferior direito (início do feixe) |
| 1,9 | **zoom-out**: feixe vertical vermelho no centro + blocos de pixel; cards entram no topo direito |
| 2,0 | plano aberto: homem pequeno embaixo; pilha "a motion graphics video editor" no meio; cards 3D no topo |
| 2,1 | cards flutuando (selo "?" vermelho) |
| 2,2 | cards com rótulo e selos "next" |
| 2,3 | cards girando levemente em 3D |
| 2,4 | idem (profundidade de campo: o card de trás mais desfocado) |
| 2,5 | idem |
| 2,6 | idem |
| 2,7 | cards começam a desfocar |
| 2,8 | cards borrados subindo |
| 2,9 | cards sumiram; "you" pequeno surge no topo; homem sozinho |

**Tempo até o 1º texto:** 0,20 s. **1ª palavra-golpe:** 0,40 s (o nome). **Fala:** começa em 0,00 (vem do loop). **O que para o polegar:** o glitch vermelho num estúdio branco limpo (o maior contraste de cor possível no 1º frame), o nome **atrás** da cabeça (profundidade = "isso foi caro") e a velocidade: 8 eventos visuais nos primeiros 2 s.

## 6. Design

### 6.1 Paleta medida
| Hex | Papel | % aprox. |
|---|---|---|
| #F1F1F1 · #E9E9E9 (topo) · #C1C1C1 (vinheta embaixo) | estúdio branco infinito (a tela é o ambiente) | ~65 % |
| #111111 · #16161A | figurino (jaqueta, calça) | ~10 % |
| #FFFFFF | camiseta, tênis, molduras dos cards | ~4 % |
| #704532 → #965B4B | poltrona de couro caramelo (cor de cenário, não gráfica) | ~3 % (com a pele) |
| #D1001C · #B4163D · #C10015 · #9A0008 | vermelho do nome e de "graphics" | ver acento |
| #E0123A → #8E0E1E · #6D0004 | gradiente e sombra da fonte pixel | ver acento |
| #E0263A (desfocado) | glitch de pixels | picos de até 30 % por 3–5 frames |
| #100F0F | texto preto | ~2 % |

**Leitura em 3 números (HSV nos frames, sem a interface do Instagram):** tela **#EEEEEE** (mediana; estúdio #F1F1F1) · tinta **#100F0F** · acento **vermelho #D1001C/#D4000E = 1,95 % da tela em média** (mediana 1,6 %, pico de 5,1 % em 3,75 s, no "COMMITED EDITOR"). Poltrona + pele = 3,4 % (cor de conteúdo, não de design). Nenhuma outra cor saturada passa de 0,5 %.

Lógica: **neutro absoluto (branco + preto) + 1 cor de ação (vermelho)**. O único outro calor é a poltrona (cenário). O vermelho aparece em 3 "temperaturas" (vivo, profundo, rosado do halftone), nunca outra cor.

### 6.2 Tipografia
| Estilo | Classe · peso · caixa · tracking | Tamanho | Cor | Efeitos | Fonte provável |
|---|---|---|---|---|---|
| Kicker ("hi, I'm") | itálica condensada, minúsculas | cap ≈ 42 | vermelho | entra em degraus | condensada itálica de display [VERIFICAR] |
| Nome | grotesca Black Itálica, CAIXA-ALTA | cap ≈ 134 | gradiente vermelho | atrás da cabeça, marca-texto | grotesca heavy italic de display [VERIFICAR] |
| Frases de apoio | grotesca condensada Regular, minúsculas | cap 26–38 | preto | degraus → linha | grotesca condensada neutra [VERIFICAR] |
| Palavra-golpe ("graphics") | grotesca Black, minúsculas | altura x ≈ 82 | vermelho escuro | fita em volta | grotesca Black [VERIFICAR] |
| Promessa e CTA ("COMMITED EDITOR", "DM") | **bitmap/pixel**, caixa-alta | cap 86–120 | gradiente vermelho + sombra em bloco/extrusão | glitch de pixels | fonte pixel de display [VERIFICAR] |

Regra extraída: **3 vozes tipográficas com papéis fixos**: (1) itálica = identidade (quem), (2) condensada fina = fala corrida, (3) pixel = promessa e ação. A fonte muda quando o **papel da palavra** muda.

### 6.3 Layout e grid
- Câmera fixa, pessoa centralizada e sentada, ocupando y ≈ 560–1520 no plano fechado (topo da cabeça em y ≈ 560).
- **Todo o texto no terço superior** (y 230–620), centralizado; o nome invade a área da cabeça (por trás).
- Plano aberto (zoom-out 0,55×): pessoa no terço inferior (y ≈ 1150–1700), texto no centro (y ≈ 650–900), cards no topo (y ≈ 100–600) = **3 andares**: prova (cards) / promessa (texto) / pessoa.
- Assimetria nos degraus: as palavras pulam em alturas diferentes (±20–40 px) antes de alinhar.

### 6.4 Elementos gráficos
| Elemento | Spec |
|---|---|
| Glitch de pixels | 8–14 quadrados vermelhos #E0263A desfocados (blur 6–10 px), lados 40–140 px, posições aleatórias, 3–5 frames |
| Marca-texto | retângulo vermelho com borda suja, altura ≈ 60 px, varre em 300 ms (direita → esquerda) |
| Rabisco de pincel | traço vermelho com afinamento (taper) 2–10 px, desenhado em 150 ms |
| Anel halftone | anel de pontos vermelhos/rosados (pontos 6–14 px) que cresce de r 200 a 700 px em 150 ms; funciona como **wipe** |
| Fitas em hélice | 2 fitas vermelhas de 4–8 px, laços em volta do tronco, passando na frente e atrás (oclusão) |
| Feixe vertical | barra vermelha de 40–80 px cruzando o quadro de cima a baixo em 100 ms |
| Cards 3D | molduras brancas de 8–12 px, cantos de 16 px, rotação Y 15–30°, sombra suave embaixo, selos vermelhos arredondados "?" e "next" |
| Cards de vídeo vertical | miniaturas 9:16 de trabalhos, 180–260 px de altura, com motion blur ao entrar |
| Cursor | seta preta com contorno branco, 48 px |
| Barra de destaque | retângulo vermelho fino desenhado da esquerda para a direita sob a frase (3,45–3,55) |

### 6.5 Fundo, luz, textura e profundidade
- Estúdio **branco infinito** (cyclorama) com luz suave e difusa; vinheta leve embaixo (#C1C1C1) e sombra de contato da poltrona.
- Profundidade: (1) estúdio → (2) nome/texto → (3) pessoa (recorte) → (4) fitas, cards e glitch na frente. As fitas alternam atrás/na frente: é isso que vende "3D".
- Sem grão; o "sujo" vem dos efeitos (halftone, pincel, pixel).

## 7. Movimento (medido)

### 7.1 Ritmo
| Métrica | Valor |
|---|---|
| Duração | 7,80 s (loop ≈ 7,0 s) |
| Cortes/min | 30,8 (eventos de cena 0,10 · 1,15 · 1,90 · 7,00 + corte seco 4,25) |
| Shot médio / mediano / mais longo | 1,56 s / 0,80 s / 5,10 s (plano contínuo com zooms digitais) |
| % de frames com movimento | **75,5 %** (quase tudo se mexe) |
| Maior trecho parado | 0,25 s a partir de 3,95 |
| Eventos visuais/s | ≈ 4,1 (32 eventos em 7,8 s) |
| Palavras/s | 3,60 |
| 1º texto | 0,20 s |

### 7.2 Transições
| Tempo (s) | Tipo | Mecânica frame a frame | Duração |
|---|---|---|---|
| 0,10–0,35 | **Glitch de pixels** (abre o loop) | f1: 8 blocos grandes desfocados; f2–f3: 12 menores e mais espalhados; f4–f5: somem; o texto novo nasce durante | 250 ms |
| 1,05–1,20 | **Anel halftone como wipe** | anel de pontos cresce a partir do centro do nome; o que fica dentro do anel some (rosado → branco) | 150 ms |
| 1,85–1,95 | **Zoom-out com feixe + pixels** | escala 1,0 → 0,55 em 100 ms com blur radial; feixe vermelho vertical no centro; blocos de pixel em anel | 100 ms |
| 2,75–2,85 | Saída por desfoque | cards: blur 0 → 20 px e sobem 60 px | 100 ms |
| 3,55–3,65 | **Glitch de pixels** | como em 0,10, com blocos menores | 100 ms |
| 4,25 | **Corte seco com punch-in** | escala 1,0 → 1,15 no corte, sem texto por 150 ms (respiro) | 0 ms |
| 5,10 | Zoom-out | escala 1,15 → 0,6 em 150 ms (ease-out) | 150 ms |
| 7,00 | **Corte + zoom-out + glitch** (emenda do loop) | = 0,10 | 100 ms |

![V06 transições: glitch de pixel → nome, marca-texto e anel halftone, graphics e zoom-out com cards](../../assets/referencias-videos/V06/V06-transicoes.jpg)
![V06 transições 2: degraus → linha e glitch da promessa, punch-in e who can edit, cards voando, DM e loop](../../assets/referencias-videos/V06/V06-transicoes-2.jpg)

### 7.3 Animação de texto
- **Degraus → linha:** as palavras de uma frase entram cada uma numa altura diferente (offset y −40…+40 px, escala 0,9–1,1) no tempo da fala e, quando a frase termina, **todas se alinham** na mesma baseline em ~300 ms. É a assinatura do vídeo: a fala "se organiza" diante do olho.
- **Sincronia de palavra:** cada palavra aparece entre **−100 ms e +300 ms** do instante em que é falada (o nome chega ~100 ms antes da fala; frases de apoio até 300 ms depois).
- **Troca de fonte por papel:** promessa e CTA entram em pixel com glitch; identidade em itálica; fala corrida em condensada.
- O nome **não entra animado**: aparece inteiro no fim do glitch (o glitch É a animação).

### 7.4 Câmera e elementos
- Câmera real travada; toda a "câmera" é digital: zoom-out 1,0 → 0,55 (1,90), punch-in 1,15 (4,25), zoom-out (5,10), zoom-out do loop (7,00).
- Cards 3D em perspectiva (rotação Y 15–30°, X 5–10°) flutuando com deriva lenta e profundidade de campo.
- Fitas em hélice com oclusão real pelo corpo (rotoscopia).

### 7.5 Sincronia fala × texto × corte × som
| Palavra falada (s) | Imagem (s) | Defasagem |
|---|---|---|
| I'm 0,34 · nome 0,46 | "hi, I'm" 0,20–0,40 · nome 0,35–0,40 | **−100 ms** (texto antes) |
| motion 1,16 | "a motion" 1,20–1,25 | +50 ms |
| graphics 1,42 | "graphics" 1,40–1,55 | 0 ms |
| video editor 1,76–2,12 | pilha no zoom-out 1,95 | +100 ms |
| looking for a 2,84–3,24 | degraus 2,90–3,50 | +100…+300 ms |
| committed 3,34 | "COMMITED EDITOR" 3,60 | +260 ms (glitch no impacto) |
| who can edit your 4,12–4,82 | 4,45–4,85 | +300 ms |
| short-form content 5,02–5,50 | cards de vídeo 5,15–5,40 | a **imagem substitui a palavra** |
| just DM me 6,00–6,38 | 6,05–6,25 | +50 ms |

## 8. Som
- −18,2 LUFS integrado, **LRA 1,7 LU** (voz muito comprimida, trilha baixa e constante).
- Onsets fortes: 0,06 · 1,28 · 1,51 · 2,43 · 3,21 · 3,97 · 7,04 (SFX de glitch e impactos nas trocas de cena).
- A voz começa no frame 0 (vinda do loop) e se emenda em 6,80 ("Hi, I'm…"): o loop é **sonoro** também.

![V06 espectrograma com eventos de áudio](../../assets/referencias-videos/V06/V06-zoom-espectrograma.jpg)

## 9. O que o vídeo ENSINA
| ID | Tempo | Original (tradução) | Regra objetiva | Como aplicar na OpenMind | Como checar |
|---|---|---|---|---|---|
| RV-V06-1 | 00:00–00:02 | "Hi, I'm …, a motion graphics video editor." ("Oi, sou …, editor de motion graphics.") | **Quem + o quê em ≤ 2,5 s** na abertura de vídeo de apresentação | "Oi, eu sou [PREENCHER: nome], [PREENCHER: função] da OpenMind." ([Banco de Ganchos](../../04-motor-viral/03-banco-de-ganchos.md)) | nome e função falados e escritos antes de 2,5 s |
| RV-V06-2 | 00:00 | nome gigante atrás da cabeça | O **nome vira cenário**: ≥ 60 % da largura, atrás da pessoa | Nome do produto em Black Itálica atrás do **objeto-herói** (a oclusão vem do alpha do objeto) | largura do nome ≥ 650 px; o objeto cobre 1–2 letras |
| RV-V06-3 | 00:00–00:07 | cada palavra aparece quando é falada | **Texto sincronizado por palavra** (−100 a +300 ms), não legenda em bloco | Legenda cinética palavra a palavra ([Texto cinético](../../03-motion-system/02-texto-cinetico-e-legendas.md)) | defasagem ≤ 300 ms em 100 % das palavras-chave |
| RV-V06-4 | 00:03–00:05 | "committed editor who can edit your short-form content" | **Nicho explícito**: o que exatamente você faz e para quem | Dizer o tipo de cliente e o entregável [PREENCHER] | 1 frase com público + entregável |
| RV-V06-5 | 00:05 | cards de vídeos curtos orbitando enquanto ele diz "short-form content" | **Mostre a prova no instante em que fala dela** (a imagem substitui a palavra) | Cards com trabalhos REAIS da OpenMind [PREENCHER: só cases autorizados] | prova visual ≤ 200 ms depois da palavra |
| RV-V06-6 | 00:03 | "COMMITED EDITOR" em fonte pixel | A **promessa** ganha uma fonte própria, diferente de todo o resto | Palavra-valor em pixel; o resto em condensada | 1 só fonte "estranha" por vídeo, só na promessa e no CTA |
| RV-V06-7 | 00:06 | "just DM me" + legenda "DM for Premium Edit 🧊" | **CTA de 1 ação** (DM) repetido na fala, na tela e na legenda | "Me chama na DM: [PREENCHER: palavra]" ([Funil](../../10-vendas/01-funil-reel-para-venda.md)) | CTA idêntico nos 3 lugares |
| RV-V06-8 | 00:06–00:07 | a fala recomeça "Hi, I'm…" sem corte | **Loop de áudio e imagem**: o fim chama o começo | Terminar a fala no 1º frame da abertura ([Retenção](../../04-motor-viral/04-arquitetura-de-retencao.md)) | 3 repetições sem emenda audível |
| RV-V06-9 | 00:04 | punch-in sem texto por 150 ms | **Respiro com zoom** a cada ~2 s para reiniciar a atenção | Punch-in 1,15× em corte seco entre frases | ≥ 1 mudança de escala a cada 2,5 s |
| RV-V06-10 | 00:02 | zoom-out revela cards + pessoa pequena | **Hierarquia em 3 andares** no plano aberto: prova / promessa / pessoa | Plano aberto com cards no topo, texto no meio, objeto-herói embaixo | 3 andares legíveis no frame |
| RV-V06-11 | — | estúdio branco + figurino preto e branco + 1 vermelho | **Neutro absoluto + 1 cor de ação** (1,95 % da tela): o figurino não compete com o acento | Figurino sem cor; 1 acento por vídeo, escolhido pelo assunto | só 1 matiz saturado além da pele e do cenário |
| RV-V06-12 | métricas | 2.359 salvamentos × 1.870 curtidas | Apresentação bem desenhada é **salva como referência** | Fazer a peça "de portfólio" da OpenMind ([Scorecard](../../08-qualidade/01-scorecard.md)) | salvamentos ≥ curtidas |

## 10. Por que funciona (análise viral)
1. **Velocidade com clareza:** 3,6 palavras/s, mas cada palavra-chave vira imagem; o cérebro não precisa ler, só reconhecer.
2. **Contraste de cor máximo** (vermelho no branco) no frame que o feed mostra parado.
3. **Profundidade** (nome atrás, fitas em volta, cards na frente) = sensação de produção cara.
4. **Prova junto da promessa:** os cards de trabalho aparecem quando ele fala do trabalho.
5. **Loop sonoro** de 7 s: o vídeo roda 2–3 vezes antes de o polegar decidir.
6. **CTA simples e repetido** (DM).

### 10.1 Por que parece feito por humano (anti-cara-de-IA)
**Sinais de mão humana:**
- **Erro de grafia real** ("COMMITED"): um humano com pressa errou e o vídeo vendeu mesmo assim (não copiamos o erro, mas ele prova que não é gerado).
- **Degraus irregulares** nas palavras (alturas e escalas diferentes, decididas a olho).
- **Rabisco de pincel** e marca-texto com borda suja; halftone com pontos de tamanhos diferentes.
- **Rotoscopia** das fitas passando atrás do corpo (trabalho manual, quadro a quadro).
- **Pessoa real falando**, com micro-gestos de mão e respiração; a voz manda no tempo.
- **Defasagens variáveis** texto × fala (−100 a +300 ms): humano ajusta no ouvido, não por regra fixa.
- **Cards de portfólio reais** (trabalhos diferentes, cores diferentes) em vez de mockups genéricos.

**Erros que uma IA cometeria ao imitar:**
- Legenda em bloco embaixo (estilo automático) em vez de palavras no topo sincronizadas.
- Todas as palavras do mesmo tamanho, entrando com o mesmo fade.
- Texto sobre o rosto ou sem recorte (nada atrás da pessoa).
- 4–5 cores de destaque, fundo colorido e gradientes neon.
- Cards 3D vazios e iguais, sem profundidade de campo.
- Glitch "digital" de template; fitas perfeitas e simétricas.

## 11. Especificação técnica de replicação (como foi feito)
**Canvas** 1080×1920 · 30 fps · loop 7,0 s (210 frames) · captação de talking-head em estúdio branco + composição em 4 planos.

**Camadas (de baixo para cima):** L0 plate do estúdio com a pessoa (vídeo) · L1 texto "atrás" (nome, kicker) · **L2 recorte da pessoa (alpha por frame)** · L3 fitas (trecho da frente) · L4 texto "na frente" (frases de apoio, pixel) · L5 cards 3D · L6 cursor, barra, partículas · L7 glitch de pixels (acima de tudo).

**Beats:**
1. **0,10–0,35** glitch: 8 → 12 → 6 → 0 blocos (#E0263A, blur 8 px, opacidade 0,9), lados 140 → 40 px, posições por PRNG, 1 configuração a cada 2 frames (posterize 15 fps).
2. **0,20–0,40** kicker em degraus: "hi," em y −30 px, "I'm" em y +20 px, escala 1,1 → 1; assentam na baseline em 0,40 (mola f 2,4 Hz ζ 0,5).
3. **0,35** nome aparece inteiro (sem fade, 1 frame) atrás do recorte; **0,35–1,05** desliza +20 px em x (linear).
4. **0,60–0,90** marca-texto: retângulo #D1001C de 60 px de altura, scaleX 0 → 1 → 0 com a âncora trocando de lado (direita → esquerda), opacidade 0,85, borda com ruído de 3 px.
5. **0,85–1,00** rabisco: path de 6 vértices, stroke 2–10 px (taper), Trim End 0 → 100 % em 150 ms.
6. **1,05–1,20** anel halftone: grade de pontos (passo 18 px), raio do ponto = f(distância ao anel), anel r 200 → 700 px; dentro do anel o texto vai a opacity 0.
7. **1,15–1,45** fitas: 2 curvas helicoidais (raio 260 px, passo 300 px) girando 360°/s em volta do eixo vertical do corpo; trecho de trás em L1, trecho da frente em L3; espessura 4–8 px.
8. **1,20–1,55** "a motion" palavra a palavra (pop 100 ms); "graphics" escala 0,9 → 1 + tracking −2 % → −4 % (200 ms).
9. **1,85–1,95** zoom-out 1,0 → 0,55 (ease-out expo) + blur radial 0 → 12 → 0; feixe #D1001C de 60 px vertical (opacidade 0 → 1 → 0 em 100 ms); anel de blocos de pixel.
10. **1,95–2,85** cards: 3–4 planos 3D (rotY 15–30°, rotX 5–10°), moldura branca 10 px, raio 16, sombra 0 30px 50px rgba(0,0,0,.25), flutuação senoidal ±10 px (período 1,6 s, fases diferentes), card de trás com blur 4 px; **2,75–2,85** saem com blur 20 px e y −60 px.
11. **2,90–3,50** degraus da frase (cada palavra entra no seu tempo de fala com y aleatório ±40 px) → **3,20–3,50** alinhamento (mola f 2,0 Hz ζ 0,6); cursor 3,00–3,45 em arco Bézier de (900, 900) a (560, 430); **3,45–3,55** barra vermelha de 6 px, scaleX 0 → 1.
12. **3,55–3,65** glitch menor; **3,60** "COMMITED EDITOR" em pixel (gradiente L→R #E0123A → #8E0E1E; sombra em bloco #6D0004 deslocada (+6, +6) px, sem blur).
13. **4,25** corte com escala 1,15; **4,45–4,85** "who can edit your" em degraus → linha.
14. **5,10** zoom-out 1,15 → 0,6 em 150 ms; **5,15–5,40** 6 cards 9:16 voam de fora do quadro em trajetórias curvas com motion blur (shutter 180°) e passam a orbitar a pessoa (raio 380 px, 45°/s), alguns atrás dela.
15. **6,05–6,25** "just" / "DM" / "me" escalonados (60 ms entre palavras); "DM" em pixel com extrusão de 12 camadas (#6D0004); **6,15–6,30** um card gira rotY 180 → 0 e entra à direita.
16. **7,00** corte + zoom-out + glitch = volta ao beat 1 (loop).

**Checklist "para ficar igual":**
- [ ] Texto sempre no terço superior; nome atrás da cabeça com recorte.
- [ ] Palavras sincronizadas à fala (−100 a +300 ms) e em degraus antes de alinhar.
- [ ] 3 vozes tipográficas com papéis fixos (itálica, condensada, pixel).
- [ ] Tela neutra + tinta + 1 acento (≈ 2 % da tela); o figurino não compete.
- [ ] Glitch de pixels como transição principal (3 vezes no vídeo).
- [ ] Prova visual (cards) quando a fala cita o trabalho.
- [ ] Loop sonoro e visual de ~7 s.

### 11.1 Efeitos de After Effects identificados
| Efeito / técnica provável no AE | Tempo (s) | Evidência visual | Parâmetros estimados | Como replicar em código |
|---|---|---|---|---|
| **Roto Brush 2 + Track Matte (Alpha Inverted)** | 0,35–1,20 · 1,15–1,45 | nome e fitas passam atrás da cabeça e do corpo | borda 2–3 px, feather 1 px | PNG sequence de alpha da pessoa composta acima das camadas "de trás" |
| **Mosaic + Posterize Time + Fast Box Blur** (ou Shape Repeater de quadrados com Wiggle) — glitch de pixels | 0,10–0,35 · 3,55–3,65 · 7,00 | blocos vermelhos desfocados que mudam a cada 2 frames | 8–14 blocos; 40–140 px; blur 8; 15 fps | Canvas2D: `fillRect` com posições de PRNG(seed, floor(t*15)); `filter: blur(8px)` |
| **Shape Rectangle + Scale X com âncora trocada** (marca-texto) | 0,60–0,90 | barra vermelha varrendo o nome | 300 ms; 60 px; 85 % | div com `transform: scaleX()` e `transform-origin` trocando de lado; borda com máscara de ruído |
| **Trim Paths + Taper (Shape Layer)** — rabisco de pincel | 0,85–1,00 | traço que afina nas pontas | 150 ms; 2–10 px | SVG path com `stroke-dashoffset`; largura variável desenhada como polígono |
| **CC Ball Action / Color Halftone + Radial Wipe** — anel halftone | 1,05–1,20 | anel de pontos que apaga o nome | passo 18 px; r 200 → 700 | shader ou Canvas: grade de pontos com raio em função de \|d − r(t)\|; usada como máscara |
| **Trapcode 3D Stroke / Saber em path helicoidal** + roto | 1,15–1,45 | 2 fitas girando em volta do corpo | raio 260; 360°/s; 4–8 px | gerar pontos 3D da hélice e projetar; trechos com z < 0 atrás do matte, z > 0 na frente |
| **Text Animator (Position Y + Scale) com offset por palavra** + Graph Editor | 0,20–0,40 · 2,90–3,50 · 4,45–4,85 | palavras em degraus que se alinham | y ±40 px; escala 0,9–1,1; alinhamento 300 ms | cada palavra com y0 = PRNG; y(t) = y0·(1 − mola(t − t_fala)) |
| **Transform Scale + CC Radial Fast Blur** (zoom-out) | 1,85–1,95 · 5,10 · 7,00 | o quadro encolhe com rastro radial | 1,0 → 0,55 em 100 ms; força 12 | `scale()` + blur radial em shader (12 amostras) ou 6 cópias de escala decrescente a 15 % |
| **Light Rays / Shape com Glow** (feixe vertical) | 1,85–1,95 | barra vertical brilhante | 60 px; 100 ms | div com `box-shadow: 0 0 40px <acento>` |
| **Camadas 3D + Camera + Depth of Field** (cards) | 1,95–2,85 · 5,15–6,30 | cards inclinados com perspectiva e desfoque por distância | rotY 15–30°; DOF 0–4 px | CSS `perspective: 1400px` + `rotateY/rotateX`; `filter: blur()` por z |
| **Wiggle (expressão)** nos cards | 1,95–2,85 | flutuação suave | `wiggle(0.6, 10)` | seno determinístico: y = 10·sin(2πt/1,6 + fase) |
| **Motion Blur (shutter 180–360°)** | 5,15–5,40 | cards de vídeo borrados ao voar | shutter 180° | 4–8 subframes por frame e média (acumulação) |
| **Fonte bitmap + Drop Shadow (softness 0) / Repeater de offsets** | 3,60–4,20 · 6,05–6,95 | pixel com sombra em bloco e extrusão | sombra (+6, +6); extrusão 12 camadas | `text-shadow` empilhado de 1 px na diagonal; ou rasterizar o texto a 1/8 e ampliar com `image-rendering: pixelated` |
| **Card flip (Y Rotation 180°)** | 6,15–6,30 | card gira e mostra a frente | 150 ms, ease-out | `rotateY(180deg → 0)` com `backface-visibility: hidden` |
| **Corte com Scale 115 %** (punch-in) | 4,25 | quadro maior sem transição | 115 % | `scale(1.15)` no corte |

## 12. Versão OpenMind

> **Este vídeo tem pessoa:** ele serve à OpenMind como referência de **conteúdo** (gancho de apresentação, ritmo de 3,6 palavras/s, 3 vozes tipográficas, prova em cards, CTA por DM). A versão OpenMind é **motion puro**: um **objeto-herói 3D** ocupa o lugar da pessoa, no **mundo M1 · Gelo** (o mundo medido mais próximo do estúdio branco #EEEEEE deste vídeo). [VALIDAR]

### 12.1 Conceitos
1. **"Prazer, eu sou o [PREENCHER: produto]" (principal):** o produto se apresenta em 1ª pessoa. Um **objeto-herói de vidro** (a janela do produto, em vidro fosco, de pé no chão do estúdio gelo) ocupa o centro; o **nome do produto gigante passa atrás dele** (o objeto oclui 1–2 letras, como a cabeça fazia); fitas em hélice giram em volta do objeto; o zoom-out revela **cards com telas reais do produto** [PREENCHER]; a promessa aparece no **"pixel próprio"**; CTA "me chama na DM".
2. **"Cada serviço se apresenta":** série sem rosto em que cada episódio tem um objeto-símbolo de vidro (balão de conversa, engrenagem, gráfico) [PREENCHER: só serviços reais]; **o acento muda com o assunto do episódio** (produto/IA = azul; vendas = verde; erro = vermelho; regra = amarelo marca-texto) e a **tela** alterna entre gelo e palco escuro. Série com identidade, cada vídeo com cara própria.
3. **"Seu negócio, apresentado":** o mesmo molde para apresentar o negócio de um cliente [PREENCHER: autorizado], com o objeto do nicho no lugar do objeto-herói.

### 12.2 Roteiro em beats da ideia principal (8,6 s · 258 frames @30 fps, em loop)
| Beat | Tempo (s) | Visual | Texto na tela | Movimento | Som |
|---|---|---|---|---|---|
| B1 | 0,00–0,30 | glitch de pixels azuis sobre o estúdio gelo; o objeto-herói já de pé | "oi, eu sou o" (degraus) | blocos 140 → 40 px | estalo digital |
| B2 | 0,30–1,10 | **nome do produto gigante atrás do objeto**; marca-texto; rabisco | "[PRODUTO]" | nome desliza +20 px; objeto gira ±6° | voz: "Oi, eu sou o [produto]" |
| B3 | 1,10–1,25 | anel halftone apaga o nome | — | wipe 150 ms | swish |
| B4 | 1,20–2,00 | 2 fitas em hélice em volta do objeto; função | "[PREENCHER: o que faz, 2–3 palavras]" | fitas atrás/na frente do objeto | impacto |
| B5 | 2,00–2,95 | zoom-out: objeto pequeno embaixo; **cards com telas reais** no topo | "[função] / da OpenMind" | cards flutuam | impacto |
| B6 | 2,95–3,70 | frase em degraus → linha; **cursor #3178E6** voa; barra | "se você precisa de" | degraus → linha | — |
| B7 | 3,70–4,40 | promessa em "pixel próprio"; **a ✦ (1× no vídeo)** flutua | "[PREENCHER: PROMESSA EM 2 PALAVRAS]" | glitch | impacto |
| B8 | 4,40–4,55 | punch-in 1,15× no objeto, sem texto | — | corte | — |
| B9 | 4,55–5,25 | frase em degraus | "[PREENCHER: para quem]" | degraus → linha | — |
| B10 | 5,25–6,20 | cards de vídeo/tela **orbitam o objeto** | (a fala cita o entregável) | órbita | whoosh |
| B11 | 6,20–7,40 | CTA com "DM" em pixel 3D; um card gira | "me chama na DM" | escalonado | impacto |
| B12 | 7,40–7,90 | corte + zoom-out + glitch | — | glitch | estalo |
| B13 | 7,90–8,60 | **end card M0** (logo oficial com alpha) → o glitch de B1 recomeça o loop | — | escala 0,96 → 1 | assinatura |

### 12.3 Mapeamento de estilo: referência → OpenMind
**Mundo M1 · Gelo** · **combo C01 Gelo Azul** (assunto produto/IA) — ver [combos-de-cor.json](../combos-de-cor.json) e o [Sistema de Cores](../10-sistema-de-cores.md). [VALIDAR]

Regra das referências: **tela neutra + tinta + 1 acento escolhido pelo assunto**, nada de fundo colorido. A tela é o **gelo** (branco #F3F3F3 com grade de pontos e vinheta, como o estúdio da referência); a tinta é quase-preta; o assunto é **o produto da OpenMind** → acento **azul OpenMind**. Se o episódio for de outro assunto, troque só o acento (ver 12.5). Constantes: **✦ 1×** (B7), **cursor #3178E6**, **end card M0**.

| Papel | Referência (medido) | OpenMind | Contraste |
|---|---|---|---|
| Tela | estúdio #F1F1F1 (mediana #EEEEEE), topo #E9E9E9, vinheta #C1C1C1 | **gelo M1**: `radial-gradient(rgba(20,22,28,.08) 1.2px, transparent 1.7px) 0 0/28px 28px, radial-gradient(120% 90% at 50% 45%, #F5F5F5 0%, #F1F1F1 55%, #DCDCDC 100%)` + sombra de contato do objeto no "chão" | — |
| Tinta | #100F0F | **#14161C** | 16,3:1 |
| Protagonista | pessoa sentada (rosto, figurino, poltrona) | **objeto-herói de vidro** (janela do produto em vidro fosco #D1CECF a 85 %, cantos 28 px, borda branca 1,5 px, reflexo om.ice #A4CEFC, sombra larga) [PREENCHER: tela real do produto dentro do vidro] | tinta no vidro 11,57:1 |
| Acento em formas (glitch, marca-texto, rabisco, halftone, fitas, feixe) | vermelho #D1001C/#D4000E: 1,95 % da tela em média, pico 5,1 % | **azul OpenMind #3178E6** | 3,82:1 (só forma e texto ≥ 60 px) |
| Acento em texto (nome, palavra-golpe, pixel) | gradiente #D1001C → #B4163D | **#114BC2** (nome em gradiente vertical #3178E6 → #114BC2) | 6,74:1 |
| Sombra em bloco / extrusão do pixel | #6D0004 | **om.navy #0A1A33** | 15,66:1 |
| Luz | sem glow no texto | sem glow no texto; glow do acento a 20 % só no feixe e nas fitas; vinheta do gelo | — |
| Ponte OpenMind | — | acento = azul da logo; **✦ 1×** (B7); cursor #3178E6; **end card M0** com a logo oficial só com o arquivo com alpha ([PREENCHER: K20]; o PNG atual tem xadrez desenhado) | — |
| Tipografia identidade | itálica condensada + Black Itálica | **Instrument Serif Italic** ("oi, eu sou o") + **Inter Tight Black Italic 900** (nome do produto) | — |
| Fala corrida | condensada Regular | **Inter Tight Regular 400**, scaleX 0,92 | — |
| Promessa/CTA | fonte pixel | **"pixel próprio"**: Inter Tight Black rasterizada a 1/8 e ampliada com nearest-neighbor (pixel de 8 px) | — |
| Orbe | — | **não aparece** | — |

### 12.4 🧠 Prompt técnico de produção (copiar e colar)
```text
=== PROMPT TÉCNICO · V06 → OPENMIND · "PRAZER, EU SOU O ___" (motion puro: objeto-herói + nome atrás + pixel + cards 3D · mundo M1 · combo C01) ===
Cole DEPOIS de OM-00 e OM-06. Este bloco manda na cor, nas fontes de acento e no ritmo DESTA peça.

0. PAPEL
Você é diretor(a) de motion 3D e tipografia cinética. Domina: objeto-herói 3D de vidro com oclusão (texto e fitas
passando ATRÁS dele), legenda cinética sincronizada por palavra, glitch de pixels, cards 3D com câmera e
profundidade de campo. Pensa como editor de After Effects (Element 3D/Cinema 4D, Track Matte, Text Animator com
offset, Mosaic + Posterize Time, 3D Stroke/Saber, Camera com DOF) e entrega uma cena determinística.
NÃO há pessoa nesta peça: a referência V06 é um talking-head; aqui o objeto-herói faz o papel da pessoa.

1. FICHA (preencha antes; sem dado, sem texto na tela)
- PRODUTO (nome que aparece, 4–10 letras em CAIXA-ALTA): [PREENCHER]
- OBJETO_HEROI: janela do produto em vidro fosco com a tela real dentro [PREENCHER: print real do produto] — ou
  outro objeto-símbolo de vidro aprovado [VALIDAR].
- FUNCAO: [PREENCHER: 2–3 palavras] · PROMESSA: [PREENCHER: 2 palavras em CAIXA-ALTA]
- PARA_QUEM: [PREENCHER: 3–5 palavras] · ENTREGAVEL: [PREENCHER: o que o cliente recebe]
- ASSUNTO (decide o acento): produto/IA → azul OpenMind (padrão) · vendas/resultado → verde · erro/alerta →
  vermelho · regra/dica → amarelo marca-texto. [PREENCHER: qual]
- CARDS: [PREENCHER: 4–6 telas reais do produto ou trabalhos autorizados] — sem material autorizado, NÃO invente
  cliente: use telas do produto.
- CTA: "me chama na DM" + PALAVRA_DM [PREENCHER] (a mesma na legenda).
- ROTEIRO FALADO (≤ 7,9 s, ≤ 3,6 palavras/s): "Oi, eu sou o [PRODUTO], [FUNCAO] da OpenMind. Se você precisa de
  [PROMESSA] para [PARA_QUEM], me chama na DM." Locução humana [PREENCHER: quem grava] ou só trilha + SFX.

2. OBJETO-HERÓI (obrigatório antes da composição)
- Render 3D (Blender) ou Three.js do OBJETO_HEROI: vidro fosco (transmissão 0,6, rugosidade 0,35), borda branca
  1,5 px, reflexo om.ice #A4CEFC, sombra de contato no chão; de pé no centro, base em y 1520, topo em y ≈ 620,
  largura ≈ 520 px; gira ±6° em Y num ciclo de 8,6 s (loop perfeito).
- Exporte sequência PNG com alpha 2160×3840 (258 frames) + a sombra de contato em camada separada.
- O alpha do objeto É a máscara de oclusão: tudo o que for "de trás" é desenhado ABAIXO dessa camada.
- A GPU aqui é software (SwiftShader): AVISE o tempo de render no início; prefira pré-render no Blender.

3. FORMATO E PIPELINE (determinístico)
- 1080×1920 de entrega · master 2160×3840 (DSF 2) · 30 fps · 8,6 s = 258 frames · LOOP (f257 → f0 pelo glitch).
- window.SCENE.frame(t) puro; PRNG mulberry32(seed=6) para glitch, degraus e cards.
- Ordem das camadas: L0 gelo · L1 sombra de contato · L2 texto "de trás" (nome, kicker) + trechos das fitas com
  z < 0 · L3 objeto-herói (PNG com alpha) · L4 trechos das fitas com z > 0 · L5 texto "da frente" (frases, pixel) ·
  L6 cards 3D · L7 cursor, barra, ✦ · L8 glitch de pixels (acima de tudo).
- Playwright (DSF 2), 1 screenshot por frame; ffmpeg libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart; também
  1080×1920. Motion blur por 6 subframes nas janelas 1,90–2,00; 5,25–5,55; 7,40–7,50.
- Fontes locais: Inter Tight 400/900/900 Italic + Instrument Serif Italic (baixar: Stack & Setup);
  await document.fonts.ready antes do 1º frame.

4. COR DESTA PEÇA · MUNDO M1 (GELO) · TINTA QUASE-PRETA · 1 ACENTO (assunto = produto/IA → azul OpenMind) [VALIDAR]
- Tela: radial-gradient(rgba(20,22,28,.08) 1.2px, transparent 1.7px) 0 0/28px 28px,
  radial-gradient(120% 90% at 50% 45%, #F5F5F5 0%, #F1F1F1 55%, #DCDCDC 100%). Nada de fundo pintado.
- Tinta: #14161C (16,3:1).
- Acento em FORMAS (glitch, marca-texto, rabisco, anel halftone, fitas, feixe, barra): #3178E6 (3,82:1: só forma e
  texto ≥ 60 px).
- Acento em TEXTO (nome, palavra-golpe, pixel): #114BC2 (6,74:1). Nome em gradiente vertical #3178E6 → #114BC2.
- Sombra em bloco e extrusão do pixel: om.navy #0A1A33 (15,66:1).
- Área do acento: 0,5–4 % da tela na média (referência: 1,95 %, pico 5,1 %); frames de glitch até 25 % por no
  máximo 3 frames.
- Luz em vez de cor: nenhum glow em texto; glow do acento a 20 % só no feixe e nas fitas; vinheta do gelo; sombra
  de contato do objeto rgba(20,22,28,.18) 0 24px 48px.
- ✦ estrela de 4 pontas #3178E6 (22 px): exatamente 1× no vídeo (B7). Cursor: seta #3178E6 com contorno branco.
- Se o ASSUNTO não for produto/IA: troque SÓ o acento (verde #25D366 / vermelho #C8102E / amarelo #F4D817). Verde e
  amarelo sobre o gelo viram MARCA-TEXTO atrás de texto #14161C (9,12:1 no verde); o vermelho pode ser texto
  (5,3:1, só ≥ 48 px). A ✦ e o cursor continuam azuis.
- End card M0: #05080F + radial-gradient(42% 26% at 50% 44%, rgba(79,147,245,.36), transparent 72%) + logo oficial
  com alpha ([PREENCHER: K20]); o PNG atual da raiz tem xadrez desenhado: NÃO usar.
- PROIBIDO: fundo colorido; 2º acento; gradiente "de designer"; vermelho nesta versão (o assunto é produto).

5. TIPOGRAFIA (@1080×1920) — 3 vozes com papéis fixos
- IDENTIDADE: "oi, eu sou o" Instrument Serif Italic 46 px, #114BC2, centrado em (300, 290).
  [PRODUTO] Inter Tight Black Italic 900, 190 px (cap ≈ 135), CAIXA-ALTA, tracking −0,01em, gradiente vertical
  #3178E6 → #114BC2, largura 650–900 px, baseline em y 700 (o topo do objeto cobre 1–2 letras).
- FALA CORRIDA: Inter Tight Regular 400, 52 px (cap ≈ 37), minúsculas, scaleX 0,92, #14161C, centrada em y 400.
  Palavra-golpe da função: Inter Tight Black 900, 118 px, minúsculas, tracking −0,03em, #114BC2.
- PROMESSA/CTA: "pixel próprio" = Inter Tight Black desenhada num canvas a 1/8 do tamanho final e ampliada ×8 com
  imageSmoothingEnabled=false (pixel de 8 px); cap ≈ 88 (promessa) e 120 ("DM"); cor #114BC2; sombra em bloco
  #0A1A33 em (+8, +8) sem blur; "DM" com extrusão de 12 camadas de 1 px na diagonal (#0A1A33).
- Zonas: texto em x 60–940, y 230–720. Nada abaixo de y 1500 (UI do Instagram).

6. LINGUAGEM DE MOVIMENTO (números)
- Glitch de pixels: 3 gerações (2 frames cada, posterize 15 fps): 8 blocos de 100–140 px → 12 de 50–90 px →
  6 de 30–50 px → 0; cor #3178E6 a 90 %, blur 8 px; posições por PRNG.
- Degraus → linha: cada palavra entra no seu tempo de fala (−100 ms) com y0 aleatório ±40 px e escala 0,9–1,1
  (pop 80 ms); quando a última palavra entra, todas vão à baseline com mola f 2,0 Hz ζ 0,6 (≈ 300 ms).
- Nome: aparece inteiro em 1 frame no fim do glitch, ATRÁS do objeto; deriva linear +20 px em x até sair.
- Marca-texto: retângulo #3178E6 de 60 px de altura, 85 %, scaleX 0 → 1 (âncora direita, 150 ms) → 0 (âncora
  esquerda, 150 ms); borda com ruído de 3 px.
- Rabisco: 6 vértices, taper 2–10 px, Trim 0 → 100 % em 150 ms, ao pé do objeto.
- Anel halftone: grade de 18 px; ponto com raio 0–7 px em função de |d − r(t)|; r 200 → 700 px em 150 ms (ease-in);
  dentro do anel o texto some.
- Fitas em hélice: 2 hélices (raio 300 px em volta do eixo vertical do objeto, passo 300 px, espessura 4–8 px)
  girando 360°/s; trechos com z < 0 em L2 (atrás do objeto), z > 0 em L4.
- Zoom-out: escala 1,0 → 0,55 em 100 ms (ease-out expo) + blur radial 12 → 0; feixe vertical de 60 px #3178E6 com
  glow de 40 px a 20 %.
- Cards 3D: perspective 1400 px; rotY 15–30°, rotX 5–10°; moldura branca 10 px, raio 16; sombra 0 30px 50px
  rgba(20,22,28,.22); flutuação ±10 px (período 1,6 s, fases por PRNG); o card mais distante com blur 4 px.
- Cards de vídeo/tela: entram por trajetórias curvas em 250 ms com motion blur (6 subframes) e passam a orbitar o
  objeto (raio 420 px, 45°/s), alternando atrás/na frente dele (z < 0 abaixo de L3).
- Punch-in: corte com escala 1,15 centrado no objeto, 150 ms sem texto.
- Cursor: seta #3178E6 com contorno #FFFFFF 2 px, 48 px, arco Bézier em 450 ms (ease-in-out).
- NADA MORTO: nos holds o objeto gira ±6° e respira (escala ±1 %), o nome deriva, os cards flutuam.

7. LINHA DO TEMPO (s → frames)
B1 0,00–0,30 (f0–8) glitch; "oi, eu sou o" em degraus 0,10–0,30.
B2 0,30–1,10 (f9–32) [PRODUTO] em 0,30 (1 frame) atrás do objeto; marca-texto 0,55–0,85; rabisco 0,85–1,00.
B3 1,10–1,25 (f33–37) anel halftone apaga nome e kicker.
B4 1,20–2,00 (f36–59) fitas 1,20–1,50; [FUNCAO] palavra a palavra; palavra-golpe 1,45–1,60.
B5 2,00–2,95 (f60–88) zoom-out 1,90–2,00 + feixe; cards (3–4) no topo; pilha "[FUNCAO] / da OpenMind" no meio;
   cards saem com blur 2,85–2,95.
B6 2,95–3,70 (f88–110) "se você precisa de" em degraus → linha (3,40–3,70); cursor 3,05–3,50; barra 3,55–3,65.
B7 3,70–4,40 (f111–131) glitch curto 3,65–3,75; [PROMESSA] em pixel; a ✦ (única) flutua ±6 px.
B8 4,40–4,55 (f132–136) punch-in 1,15 no objeto, sem texto.
B9 4,55–5,25 (f137–157) [PARA_QUEM] em degraus → linha.
B10 5,25–6,20 (f158–185) zoom-out 1,15 → 0,6 (150 ms); 6 cards voam e orbitam o objeto (prova = CARDS).
B11 6,20–7,40 (f186–221) "me chama na" escalonado (60 ms por palavra) + "DM" em pixel 3D; um card gira rotY 180 → 0
    à direita (6,30–6,45).
B12 7,40–7,90 (f222–236) corte + zoom-out + glitch.
B13 7,90–8,60 (f237–257) end card M0; o f257 entra no glitch do f0 (loop).

8. LUZ E MATERIAIS
- Gelo com vinheta; luz-chave de cima à esquerda no objeto, rim light fria (om.ice); sombra de contato.
- Cards: moldura branca fosca, conteúdo com brilho especular diagonal (gradiente 135°, 8 %).
- Acento chapado (sem glow) no texto; glow só no feixe e nas fitas (20 %).

9. SOM
Estalo digital nos glitches (0,05; 3,68; 7,42) · locução (manda no tempo) ou, sem voz, 1 SFX por palavra-chave ·
impactos curtos em 1,50; 2,00; 3,72; 6,30 · whoosh nos cards (5,25) · assinatura curta no end card (7,90) · trilha
licenciada [PREENCHER] a −24 LUFS sob a voz · mix −14 LUFS ±1, pico −1 dBTP · emenda do loop sem clique.

10. LEGENDAS E ZONAS SEGURAS
O texto cinético é a legenda (palavras-chave). Texto em x 60–940, y 230–720. Cards podem usar y 80–700 no plano
aberto. Objeto em y 620–1520. Nada importante abaixo de y 1500.

11. PROCESSO
Fase A: roteiro cronometrado (≤ 7,9 s) + marcação palavra a palavra + escolha do OBJETO_HEROI.
Fase B: style frames 1080×1920 em t = 0,60; 1,55; 2,40; 3,90; 5,70; 6,80; 8,20 + tabela de cor com contrastes e % do
acento → PARE E ESPERE APROVAÇÃO (Gate 2).
Fase C: render do objeto (PNG com alpha) → animação → preview 540×960 com áudio → render final.
Fase D: QC e entrega.

12. ENTREGÁVEIS
master 2160×3840 · entrega 1080×1920 · versão "loop ×3" · capa (frame 0,60 s, com o nome atrás do objeto) · style
frames · contact sheet (a cada 0,25 s) · crops 100 % (borda do vidro sobre o nome, pixel, cards) · tabela palavra ×
tempo · relatório de QC.

13. QC (metas numéricas)
- 1º texto ≤ 0,30 s; nome legível até 0,60 s, com 1–2 letras cobertas pelo objeto.
- Defasagem texto × fala entre −100 e +300 ms em 100 % das palavras-chave.
- Eventos visuais/s ≥ 3,5; maior trecho sem evento ≤ 0,8 s; frames com movimento ≥ 65 %.
- Mudança de escala (zoom/punch) a cada ≤ 2,5 s.
- Acento 0,5–4 % da tela na média, ≤ 8 % fora dos frames de glitch; ✦ exatamente 1×; cursor #3178E6; end card M0.
- Contrastes conforme a seção 4; nenhum texto < 36 px.
- Loop: f257 × f0 casam pelo glitch; 3 repetições sem clique.
- ffprobe: 1080×1920, 30 fps, 258 frames, yuv420p, faststart.

14. PROIBIÇÕES
Não usar pessoa, nome, rosto, voz, a frase "committed editor", os cards de portfólio nem a trilha da referência
(@mr_xyric). Não copiar o erro de grafia. Não pintar o fundo. Não inventar cases, clientes ou números. Não usar o
Orbe. Não usar o PNG da logo com xadrez.
=== FIM DO PROMPT ===
```

### 12.5 Botões de variação
Mudam **acento, tela, brilho e textura** (nunca "uma paleta nova inteira") e também objeto, tipografia, layout, transição e ritmo:

| Botão | Opções |
|---|---|
| Acento (pelo assunto) | **azul OpenMind** #3178E6/#114BC2 (produto/IA: padrão, C01) · **verde** #25D366 como marca-texto atrás do texto preto (episódio sobre vendas/resultado, C03) · **vermelho** #C8102E (episódio sobre o erro que o produto resolve, C02) · **amarelo** #F4D817 como marca-texto (episódio de regra/dica). A ✦ e o cursor continuam azuis |
| Tela | **gelo M1** (padrão) · **palco escuro** (mundo M6: `radial-gradient(55% 42% at 50% 36%, #2C2C2C 0%, #151515 45%, #060606 100%)`; tinta #EDEDED 17,31:1; acento em texto #4F93F5: 4,54:1 no centro do spot #2C2C2C, 6,58:1 na borda #060606) · **ambiente**: foto desfocada do lugar onde o produto é usado [PREENCHER], escurecida a 50 %, só como fundo do objeto |
| Brilho | chapado, sem glow (padrão) · glow do acento a 20 % nas fitas, no feixe e no pixel · contraluz forte com halo no contorno do objeto |
| Textura | grade de pontos (padrão) · halftone mais presente (anel + sombra pontilhada no nome) · grão de filme 3 % |
| Objeto-herói | janela do produto em vidro fosco (padrão) · celular de vidro com a tela do produto · objeto-símbolo do assunto (balão, engrenagem, gráfico) de vidro |
| Tipografia | serifada itálica + Black Itálica + pixel (padrão) · tudo condensada (Inter Tight 400/900, scaleX 0,85) + pixel · Black + "carimbo" (texto em contorno de 3 px) no lugar do pixel |
| Layout | objeto centrado e texto no topo (padrão) · objeto no terço esquerdo e texto à direita · close do objeto com nome gigante ocupando 95 % da largura |
| Transição | glitch de pixels · anel halftone como transição principal · whip vertical com rastro do acento |
| Elemento de profundidade | fitas em hélice · cards girando em carrossel atrás do objeto · partículas de vidro em profundidade (DOF) |
| Ritmo | 3,6 palavras/s (original) · 2,8 palavras/s com mais holds de pixel · 1 palavra por batida da trilha |

**3 combinações concretas:**
1. **"Palco escuro"** (assunto: produto/IA): palco M6 com spot · tinta #EDEDED · acento #4F93F5 no texto e #3178E6 nas formas · glow a 20 % · halftone presente · celular de vidro como objeto · objeto no terço esquerdo · tudo condensada + pixel · anel halftone como transição principal · cards em carrossel atrás.
2. **"Marca-texto verde" · C03** (assunto: vendas/resultado): gelo · tinta #14161C · acento **verde** #25D366 como marca-texto atrás do nome e da promessa (✦ e cursor azuis) · chapado · grão 3 % · objeto-símbolo (gráfico de vidro) · close do objeto com nome gigante · serifada itálica + pixel · glitch de pixels · fitas em hélice.
3. **"Clássico" · C01** (esta ficha): gelo · tinta #14161C · acento azul OpenMind · chapado · grade de pontos · janela do produto em vidro fosco · objeto centrado · glitch de pixels · cards orbitando · 3,6 palavras/s.

## 13. Frames-chave
![V06 visão geral a cada 0,25 s (loop de ~7,0 s)](../../assets/referencias-videos/V06/V06-visao-geral.jpg)

| Imagem | Tempo · o que observar |
|---|---|
| ![V06 0,20 s](../../assets/referencias-videos/V06/V06-kf-00.20s.jpg) | 0,20 s · glitch de pixels vermelhos abrindo o loop |
| ![V06 0,50 s](../../assets/referencias-videos/V06/V06-kf-00.50s.jpg) | 0,50 s · nome gigante atrás da cabeça |
| ![V06 0,75 s](../../assets/referencias-videos/V06/V06-kf-00.75s.jpg) | 0,75 s · marca-texto varrendo o nome |
| ![V06 1,10 s](../../assets/referencias-videos/V06/V06-kf-01.10s.jpg) | 1,10 s · anel halftone apagando o nome |
| ![V06 1,45 s](../../assets/referencias-videos/V06/V06-kf-01.45s.jpg) | 1,45 s · "graphics" com a fita dando a volta |
| ![V06 2,20 s](../../assets/referencias-videos/V06/V06-kf-02.20s.jpg) | 2,20 s · plano aberto em 3 andares: cards / texto / pessoa |
| ![V06 3,30 s](../../assets/referencias-videos/V06/V06-kf-03.30s.jpg) | 3,30 s · palavras em degraus + cursor |
| ![V06 3,85 s](../../assets/referencias-videos/V06/V06-kf-03.85s.jpg) | 3,85 s · promessa em fonte pixel com sombra em bloco (pico do acento: 5,1 % da tela) |
| ![V06 4,35 s](../../assets/referencias-videos/V06/V06-kf-04.35s.jpg) | 4,35 s · punch-in sem texto (respiro) |
| ![V06 4,70 s](../../assets/referencias-videos/V06/V06-kf-04.70s.jpg) | 4,70 s · "who can edit your" em degraus |
| ![V06 5,60 s](../../assets/referencias-videos/V06/V06-kf-05.60s.jpg) | 5,60 s · cards de vídeo orbitando a pessoa |
| ![V06 6,50 s](../../assets/referencias-videos/V06/V06-kf-06.50s.jpg) | 6,50 s · CTA com "DM" em pixel 3D e card girando |

Zooms:
![V06 zoom: nome atrás da cabeça](../../assets/referencias-videos/V06/V06-zoom-nome-atras-da-cabeca.jpg)
![V06 zoom: promessa em fonte pixel](../../assets/referencias-videos/V06/V06-zoom-commited-editor.jpg)
![V06 zoom: DM em pixel com extrusão](../../assets/referencias-videos/V06/V06-zoom-dm-pixel.jpg)
![V06 zoom: cards 3D do portfólio](../../assets/referencias-videos/V06/V06-zoom-cards-3d.jpg)

## 14. O que NÃO copiar
- A pessoa como protagonista: na OpenMind esta técnica vira **motion puro** com um objeto-herói (ver 12).
- Nome, rosto, voz, figurino exato e poltrona do criador (@mr_xyric); o rótulo "XYRIC" e os cards do portfólio dele.
- As frases ("Hi, I'm…", "committed editor", "just DM me", "DM for Premium Edit") e o erro de grafia.
- O vermelho como acento fixo (na OpenMind o acento vem do assunto) e a fonte pixel exata.
- A trilha. Levamos só a técnica: 3 vozes tipográficas, degraus → linha, nome atrás da cabeça, glitch de pixels, fitas com oclusão, cards 3D como prova e loop sonoro.

---
### ✅ Critério de pronto
- [x] Transcrição e textos conferidos frame a frame
- [x] Medidas (cores, tamanhos, tempos) registradas
- [ ] Prompt técnico OpenMind usado em 1 produção [PREENCHER: ID OM-R###]
- [ ] Aprendizados levados ao DNA (docs 01–09 do módulo 14)
