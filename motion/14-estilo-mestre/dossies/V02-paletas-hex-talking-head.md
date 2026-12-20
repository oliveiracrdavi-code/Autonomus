# 🎨 V02 — Três paletas, um intruso: talking head com cartões hex e painel de prova

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** dossiê completo do vídeo de referência V02 (FONTE-004): o que ele diz, como foi construído frame a frame e como a IA reproduz esse padrão para a OpenMind.
> **Depende de:** [Registro de Fontes](../../12-referencias/00-registro-de-fontes.md) · [OM-00](../../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [Combos de cor](../combos-de-cor.json) · **Alimenta:** [DNA Visual](../01-dna-visual.md) · [DNA de Movimento](../02-dna-de-movimento.md) · [Método Criativo](../04-metodo-criativo.md) · [OM-06](../../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

> **Convenções deste dossiê.** Todos os tempos são **tempo da gravação** (o arquivo); o Reel começa em **0,10 s**. Posições em % do quadro do Reel e tamanhos em px num canvas **1080×1920**, convertidos da gravação 592×1280 supondo que o Instagram mostra o Reel 9:16 em *aspect-fill* (laterais cortadas): `X = (x + 64) × 1,5` e `Y = y × 1,5` [VERIFICAR]. O painel de exemplo sai centrado exatamente em X = 540, o que sustenta a conversão. Cores entre parênteses = valor medido no vídeo (compressão); cor principal = o hex escrito no cartão.

---

## 0. Ficha técnica
| Campo | Valor |
|---|---|
| ID · fonte | V02 · FONTE-004 |
| Arquivo original (não versionado) | `c979d60e-ScreenRecording_12-17-2026_22-52-58_1.mp4` (7,2 MB) |
| Gravado em | 2026-12-17 (gravação de tela do app do Instagram) |
| Duração · resolução · fps | 21,95 s · 592×1280 (H.264) · ~60 fps variável · áudio AAC 44,1 kHz estéreo |
| Frames analisados (1 a cada 50 ms) | 439 |
| Reels contidos | A: 0,10–21,95 s (@jorgedaweb). O Reel tem **0:27** (barra de tempo); a gravação cobre ~0:00–0:22, faltam ~5 s finais [VERIFICAR]. 0,00–0,10 s = prévia da barra de busca (fora do Reel) |
| Criador(es) visível(is) | @jorgedaweb (selo verificado), crédito público |
| Idioma e tipo de áudio | PT-BR, voz original + música de fundo da biblioteca do Instagram (rótulo "…ози, whyslow · dudka beat" [VERIFICAR]). A UI oferece "Traduzir com IA", mas o áudio é o original (não é dublagem) |
| Sinais de desempenho visíveis | 120 mil curtidas · 614 comentários · 3.055 repostagens · 24,6 mil envios · **81,1 mil salvamentos** (salvamentos ÷ curtidas = 0,68: conteúdo "de guardar") · legenda do post: "NA PEGADA SACANETIONS! Segue o… mais" |
| Arquétipo | Talking head-educador + coluna de amostras hex + painel de prova, em **3 atos idênticos** (cor 1 → cor 2 → intruso) |
| Tema | Combinação de cores: par base (dominante + neutro claro quente) + um acento "intruso" que para o scroll |

## 1. Em uma frase
Um criador de óculos escuros, sentado numa cadeira gamer diante de uma cortina preta, fala três fórmulas de cor ("rosa com bege fica bom; agora joga um azul…") enquanto, a cada cor falada, entra um cartão hex na coluna da direita e o painel de baixo troca de cor chapada para um site/peça real e, por fim, ganha um elemento "intruso" na cor de acento: o vídeo **mostra a regra no exato momento em que fala a regra**.

## 2. Transcrição integral
| Tempo | Fala (fiel, corrigida) | Observação (ênfase, pausa, tom) |
|---|---|---|
| 0,10–1,90 | "Rosa sacana com bege fica bom, pô." | Abre sem respiração, já no 1º frame. "Sacana" = gíria elogiosa (ousado, gostoso de ver). Aponta o dedo para o cartão em 0,45–0,70 |
| 2,15–3,30 | "Agora, se tu joga um azul covarde…" | "Covarde" = gíria para "absurdamente bom, injusto de tão bom". Sobe a energia na cor 3 |
| 3,85–4,20 | "…eita porra!" | Reação de espanto (funciona como efeito sonoro vocal) |
| 4,55–6,10 | "Aí todo mundo vai parar pra ver a porra do seu projeto." | Promessa de resultado (parar o scroll) |
| 6,50 | "Carai." | Reação curta, fecha o ato 1 |
| 6,70–7,80 | "Verde com bege fica bom, pô." | Corte de take em 6,65 s. Mesma métrica do ato 1 |
| 8,00–9,10 | "Mas se você joga um vermelho pecadinho…" | "Pecadinho" = provocante, "pecaminoso" |
| 9,65–11,30 | "…aí eu vou ter que sair daqui pra atenção ser toda sua." | Piada: o acento rouba a atenção até do apresentador |
| 11,60–12,10 | "Pô, tchau, valeu." | Finge ir embora (humor físico) |
| 12,30–13,70 | "Azul com branco: normal demais, né?" | Corte de take em 12,20 s. Inverte a lógica: o par base agora é "comum" |
| 13,85–15,30 | "Agora, se tu joga um verde sacanetions…" | "Sacanetions" = "sacana" com sufixo de brincadeira (bordão do criador) |
| 16,10–16,35 | "…os parceiro…" | Vocativo ("parceiros"), dito rindo |
| 16,90–17,35 | "…eita porra!" | Reação repetida (callback do ato 1) |
| 17,80–19,00 | "Aí, irmão, não tem muito o que fazer:" | A legenda escreve "irmão" (o ASR ouviu "mano") |
| 19,20–20,40 | "todo mundo vai ver a porra do teu projeto." | Repete a promessa do ato 1 (rima estrutural) |
| 20,65–21,70 | "Sim, eu já falei com você…" | Novo plano, mais fechado, camisa estampada: começo do fechamento/CTA, cortado pela gravação [VERIFICAR o resto] |

Contagem: 97 palavras em 21,8 s de fala = **4,45 palavras/s**; 1ª palavra no 1º frame do Reel (0,10 s); nenhuma pausa > 350 ms.

## 3. Todos os textos na tela
**Legenda palavra a palavra** (uma palavra por vez, troca seca, sem animação; minúsculas; branco #FFFFFF; sem contorno nem sombra visíveis; sans geométrica Bold, provável Montserrat Bold [VERIFICAR]; ~92 px de corpo (x-height ~49 px); centrada em X ≈ 403 px (37,3 %) — centro da área livre à esquerda dos cartões — com linha de base em Y ≈ 351 px (18,3 %)). Tempo de entrada de cada palavra entre parênteses; uma palavra sai quando a próxima entra; "∅" = quadro sem legenda.

| Entra (s) | Sai (s) | Texto exato | Tipo | Tipografia | Cor (hex) | Posição (% x,y) | Tamanho (px @1080×1920) | Animação entrada/saída (ms) |
|---|---|---|---|---|---|---|---|---|
| 0,10 | 3,75 | rosa (0,10) · sacana (0,45) · com (0,90) · bege (1,10) · fica (1,55) · bom (1,70) · pô (1,90) · agora (2,15) · se (2,30) · tu (2,40) · joga (2,60) · um (2,75) · azul (2,95) · covarde (3,30) · ∅ (3,75) | legenda | Bold, minúsculas | #FFFFFF | 37,3 · 17 | ~92 (corpo) | corte seco 0 / 0 |
| 3,85 | 6,65 | eita (3,85) · porra (4,20) · aí (4,55) · todo (4,75) · mundo (4,90) · vai (5,00) · parar (5,10) · pra (5,30) · ver (5,45) · a (5,50) · porra (5,65) · do (5,85) · seu (5,95) · projeto (6,10) · ∅ (6,40) · carai (6,50) · ∅ (6,65) | legenda | idem | #FFFFFF | 37,3 · 17 | ~92 | 0 / 0 |
| 6,70 | 9,50 | verde (6,70) · com (7,00) · bege (7,20) · fica (7,50) · bom (7,65) · pô (7,80) · mas (8,00) · se (8,20) · você (8,30) · joga (8,50) · um (8,65) · vermelho (8,80) · pecadinho (9,10) · ∅ (9,50) | legenda | idem | #FFFFFF | 37,3 · 17 | ~92 | 0 / 0 |
| 9,65 | 12,20 | aí (9,65) · eu (9,75) · vou (9,85) · ter (9,95) · que (10,00) · sair (10,05) · daqui (10,15) · pra (10,40) · atenção (10,55) · ser (10,80) · toda (11,10) · sua (11,30) · ∅ (11,50) · pô (11,60) · tchau (11,80) · valeu (12,10) · ∅ (12,20) | legenda | idem | #FFFFFF | 37,3 · 17 | ~92 | 0 / 0 |
| 12,30 | 16,80 | azul (12,30) · com (12,60) · branco (12,80) · ∅ (13,10) · normal (13,15) · demais (13,45) · né (13,70) · agora (13,85) · se (14,00) · tu (14,15) · joga (14,30) · um (14,55) · verde (14,75) · sacanetions (15,30) · os (16,10) · parceiro (16,35) · ∅ (16,80) | legenda | idem | #FFFFFF | 37,3 · 17 | ~92 | 0 / 0 |
| 16,90 | 20,60 | eita (16,90) · porra (17,35) · ∅ (17,70) · aí (17,80) · irmão (18,05) · não (18,35) · tem (18,50) · muito (18,60) · o (18,70) · que (18,80) · fazer (18,90) · ∅ (19,00) · todo (19,20) · mundo (19,35) · vai (19,50) · ver (19,60) · a (19,70) · porra (19,90) · do (20,10) · teu (20,25) · projeto (20,40) | legenda | idem | #FFFFFF | 37,3 · 17 | ~92 | 0 / 0 |
| 20,65 | 21,80 | sim (20,65) · eu (21,00) · já (21,20) · falei (21,35) · com (21,55) · você (21,70) · ∅ (21,80) | legenda (plano final) | idem | #FFFFFF | **49,8 · ~66** (desce para o centro-baixo) | ~92 | 0 / 0 |
| 0,10 · 6,65 · 12,20 | 6,65 · 12,20 · 20,60 | Cartão 1: **#FC3B7F** · **#018D3E** · **#0131CD** | rótulo hex | sans Bold tipo Inter/SF, maiúsculas, ~17 px (altura de caixa ~12 px) [VERIFICAR] | branco no saturado | 77,4 · 16,6 (P3: 18,8) | cartão 212×276 | corte seco |
| 1,10 · 7,20 · 12,75 | idem | Cartão 2: **#FEF1CF** · **#FDF7E6** · **#FFFFFF** | rótulo hex | idem | #111111 aprox. no claro | 77,4 · 33,4 | 212×276 | corte seco |
| 2,80 · 8,75 · 14,60 | idem | Cartão 3: **#0032A8** · **#E71506** · **#B9FC01** | rótulo hex | idem | branco (no lima fica quase ilegível) | 77,4 · 49,0 | 212×276 | corte seco |
| 1,10 | 6,65 | Site "OUTLOUD": logo OUTLOUD; menu "NEW DROP · SHOP · STORIES · ABOUT · BAG 0 · [SHOP DROP 01]"; display "OUTLOUD" em pixel/bitmap creme; "WEAR IT LIKE YOU MEAN IT."; corpo mono "Streetwear for taking up space, speaking first, and staying unmistakably you."; botão "SHOP THE DROP"; "VIEW LOOKBOOK" | texto dentro do exemplo (imagem) | display bitmap + condensada + mono | creme ~#FEF1CF sobre #FC3B7F | painel (50 · 70) | painel 832×464 | corte seco |
| 7,20 | 12,20 | "BOLDNOVA DISPLAY FONT" · "BOLD NOVA SANS" (3 linhas, ultra-black arredondada, entrelinha apertada) | texto do exemplo | display ultra-black | creme sobre verde | painel | 832×464 | corte seco |
| 12,75 | 20,60 | "BASE CLUB" · pílulas "About Club · My stats · Tokenomic · Airdrop" · "Connect wallet" · "#CLUB SOCIALFI PEOPLE" · selo giratório "GET STARTED FOR FREE"; no acento: "pearl.eth 293,562 points", "baseclub.eth 23,422 points" | texto do exemplo | extra-bold + UI | branco sobre azul; acento lima | painel | 832×464 | corte seco |

## 4. Linha do tempo shot a shot
| # | Início–fim (s) | Duração | O que se vê | Texto | Movimento | Transição de saída | Som |
|---|---|---|---|---|---|---|---|
| 0 | 0,00–0,10 | 0,10 | Prévia da barra de busca (fora do Reel) | — | — | corte | — |
| 1 | 0,10–1,10 | 1,00 | Plano médio (cabeça no terço superior, ombros no meio); cartão #FC3B7F no topo direito; painel inferior **todo rosa chapado** | rosa · sacana · com | gesto: aponta o cartão (0,45–0,70) | troca seca (cartão 2 + exemplo) | voz + batida |
| 2 | 1,10–2,80 | 1,70 | + cartão #FEF1CF; painel vira o site OUTLOUD (rosa + creme) | bege · fica · bom · pô · agora… | mãos abertas | troca seca (cartão 3 + intruso) | idem |
| 3 | 2,80–6,65 | 3,85 | + cartão #0032A8; no painel entra a **modelo de camisa azul "OUTLOUD" sentada na frente do letreiro** | azul · covarde · eita porra… carai | reação de espanto, recua o corpo | **corte de take** | idem |
| 4 | 6,65–7,20 | 0,55 | Novo take (mesmo enquadramento); cartão #018D3E; painel verde chapado | verde · com | — | troca seca | idem |
| 5 | 7,20–8,75 | 1,55 | + cartão #FDF7E6; painel "BOLDNOVA / BOLD NOVA SANS" creme no verde | bege · fica · bom · pô · mas… | — | troca seca | idem |
| 6 | 8,75–12,20 | 3,45 | + cartão #E71506; **dois tomates fotorrealistas** sobre as letras | vermelho · pecadinho · aí eu vou ter que sair… tchau valeu | finge sair de quadro (11,6–12,1) | **corte de take** | idem |
| 7 | 12,20–12,75 | 0,55 | Novo take; cartão #0131CD; painel azul chapado | azul · com | — | troca seca | idem |
| 8 | 12,75–14,60 | 1,85 | + cartão #FFFFFF; painel "BASE CLUB" (#CLUB SOCIALFI PEOPLE, grade) | branco · normal · demais · né… | — | troca seca | idem |
| 9 | 14,60–20,60 | 6,00 | + cartão #B9FC01; painel ganha "#" lima, setas/rabiscos lima desenhados à mão, selo lima e cards de vidro de perfil sobrepondo o título | verde · sacanetions · os parceiro · eita porra · aí irmão… | gestos largos, risada | **corte de take** | idem |
| 10 | 20,60–21,95 | 1,35+ | Plano mais fechado, camisa estampada marrom, **sem cartões nem painel** | sim · eu · já · falei · com · você | fala para a câmera | (fim da gravação) | idem |

## 5. O gancho (0–3 s) a cada 100 ms
![V02 · gancho 0–3 s a cada 100 ms](../../assets/referencias-videos/V02/V02-gancho.jpg)

| Fatia (s) | O que acontece | Por que segura |
|---|---|---|
| 0,10 | **1º frame já completo**: rosto, cartão #FC3B7F, painel inteiro rosa, legenda "rosa" — e a voz já está falando | nada de intro, logo ou respiração: o assunto (uma cor) aparece no mesmo frame em que é dito |
| 0,20–0,40 | rosa chapado ocupa ~25 % do quadro; o rosto e os óculos são o único elemento escuro-brilhante | bloco de cor saturada gigante é anômalo no feed escuro |
| 0,45–0,80 | "sacana"; ele aponta o dedo para o cartão | gíria + gesto = personalidade em menos de 1 s |
| 0,90–1,00 | "com" | criação de expectativa ("com o quê?") |
| 1,10 | **troca seca**: entra o cartão #FEF1CF e o painel vira o site OUTLOUD | 1ª recompensa visual a 1,0 s do início |
| 1,20–2,10 | "fica bom, pô" — o espectador lê o site (muito detalhe pequeno = vontade de pausar) | densidade de informação recompensa a releitura |
| 2,15–2,75 | "agora, se tu joga um" — virada de frase | *loop* aberto: promete um terceiro elemento |
| 2,80 | **troca seca**: cartão #0032A8 + modelo de azul sentada na frente do letreiro | 2ª recompensa visual a 2,7 s; a imagem muda de "site" para "peça de campanha" |
| 2,95–3,00 | "azul" | fala e imagem coincidem (≤ 150 ms) |

Tempo até a 1ª palavra: **0,00 s do Reel**. Tempo até o 1º texto: **0,00 s**. Eventos visuais nos primeiros 3 s: 3 trocas de layout + 14 palavras = ~5,7 eventos/s.

## 6. Design
### 6.1 Paleta medida
**Tela · tinta · acento** (máscara HSB a cada 0,25 s, sem a interface do IG; % da área útil)

| Camada | Hex | % da tela |
|---|---|---|
| Tela | o próprio ambiente: cortina #08090D (mediana dos escuros #0C0E10) | 36 % |
| Tinta | legenda #FFFFFF | ~1 % (os brancos somam 3,7 % com o cartão branco do ato 3) |
| Acento | **não há acento fixo**: a cor viva é o conteúdo da aula (painel + cartões) | **23,8 %** em média com painel (máx. 32,8 %); 0,15 % no plano final |

> **Exceção registrada:** V02 é uma AULA de cor; os ~24 % saturados são o assunto. No visual padrão, que vem dos vídeos de **motion puro** (V03, V09, V10, V11, V04B; mundos M1–M6 em [combos-de-cor.json](../combos-de-cor.json)), a tela é neutra e o acento ocupa só 0,5–5 % da tela (até ~10 % em cena de interface).

**Paleta do quadro (o "palco")**

| Hex | Papel | % aprox. |
|---|---|---|
| #08090D | cortina preta plissada (fundo) | ~45 % |
| pele/roupa escura | pessoa (camiseta preta/escura, óculos pretos com detalhes redondos) | ~25 % |
| cor do ato | painel inferior (cor 1 chapada → exemplo) | ~22 % |
| cores dos cartões | coluna direita | ~8 % |
| #FFFFFF | legenda | < 1 % |

**As 3 paletas ensinadas (ordem de cima para baixo nos cartões)**

| Ato | Cartão 1 (dominante) | Cartão 2 (neutro) | Cartão 3 (intruso) | Entradas (s) | HSB dos 3 | Δ matiz dominante × intruso | Contrastes WCAG |
|---|---|---|---|---|---|---|---|
| P1 | **#FC3B7F** rosa (medido #EC1973) | **#FEF1CF** bege (#FCEFCC) | **#0032A8** azul (#052999) | 0,10 · 1,10 · 2,80 | 339°/77/99 · 43°/19/100 · 222°/100/66 | **−117°** | bege × rosa 3,08 · azul × rosa 3,00 |
| P2 | **#018D3E** verde (#0E9436) | **#FDF7E6** bege (#FAF7E4) | **#E71506** vermelho (#D30009) | 6,65 · 7,20 · 8,75 | 146°/99/55 · 44°/9/99 · 4°/97/91 | **−142°** | bege × verde 4,02 · **vermelho × verde 1,08** (vibra) |
| P3 | **#0131CD** azul (#0625BE) | **#FFFFFF** branco | **#B9FC01** lima (#B7FF09) | 12,20 · 12,75 · 14,60 | 226°/100/80 · 0°/0/100 · 76°/100/99 | **−150°** | branco × azul 9,04 · lima × azul 7,32 |

**Leitura da lógica (o "método" implícito):** (1) dominante muito saturada (S ≥ 77 %); (2) neutro **quente** quase branco (S 0–19 %, B 99–100 %) — nunca cinza; (3) intruso com S 97–100 % e matiz a **−117° a −150°** da dominante, sempre no mesmo sentido (anti-horário: rosa 339° → azul 222°; verde 146° → vermelho 4°; azul 226° → lima 76°), fora do complementar exato de 180°, que fica "de livro"; (4) o intruso entra **por último e pequeno** (≤ 15 % da área do painel), como objeto/pessoa/adesivo, nunca como fundo.

### 6.2 Tipografia
| Estilo | Classe · peso · caixa | Tracking | Tamanho | Cor · efeitos | Fonte provável |
|---|---|---|---|---|---|
| Legenda | sans geométrica · Bold · minúsculas | 0 | ~92 px (x-height ~49 px) | #FFFFFF · sem contorno/sombra (a cortina preta garante 19:1) | Montserrat Bold [VERIFICAR] |
| Rótulo hex | sans grotesca · Bold · maiúsculas | +2 % | ~17 px | branco em saturado, quase preto em claro | Inter/SF Pro [VERIFICAR] |
| Textos dos exemplos | display bitmap (OUTLOUD), ultra-black arredondada (BOLDNOVA), extra-bold grotesca (BASE CLUB), mono | — | dentro do painel | — | fontes das peças originais (não copiar) |

### 6.3 Layout e grid
- **Três zonas fixas no canvas 1080×1920:** (A) faixa da legenda, Y 280–380, centrada em X 403; (B) coluna de cartões, X 730–942, Y 180–1078; (C) painel 16:9, X 124–956 × Y 1118–1582 (832×464, centrado em X 540).
- A pessoa ocupa a coluna esquerda/centro (rosto em X ~250–600, Y ~330–700); os cartões "invadem" o lado direito do rosto, o painel corta o peito.
- Cartões: 212×276 px (≈ 3:4), raio ~12 px, Y 180–456 / 502–780 / 802–1078 → **vãos irregulares 46 e 22 px** (no ato 3 o 1º cartão desce para Y 225–498). Imperfeição de edição manual, não de grid.
- Hierarquia: painel (cor em massa) > rosto > cartões > legenda (a legenda é a menor massa, mas a mais contrastante).

### 6.4 Elementos gráficos
| Elemento | Spec |
|---|---|
| Cartão hex | retângulo 212×276, raio ~12, cor chapada, rótulo hex centrado; sem sombra, sem borda |
| Painel de prova | 832×464 (16:9), cantos retos [VERIFICAR], mostra 3 estados: cor 1 chapada → exemplo real → exemplo + intruso |
| Intruso P1 | pessoa recortada (modelo com camisa azul "OUTLOUD") sentada **na frente** do letreiro (texto atrás do sujeito) |
| Intruso P2 | 2 tomates fotorrealistas sobre as letras (objeto do mundo real numa peça tipográfica) |
| Intruso P3 | "#" lima, setas/rabiscos lima desenhados à mão, selo circular lima, cards de vidro (glassmorphism) com avatar e pontos |
| Ícones nos exemplos | estrela de 4 pontas, elipse orbital em linha fina, smiley, cursor (P1) |

### 6.5 Fundo, luz, textura e profundidade
- Fundo: cortina plissada preta (#08090D) com dobras verticais levemente iluminadas; cadeira gamer preta atrás.
- Luz: frontal suave e difusa (reflexos retangulares nas lentes [VERIFICAR: ring light/softbox]); sem luz de recorte colorida.
- Câmera estática (tripé), sem zoom digital; nenhuma correção de cor perceptível; sem grão, sem vinheta.
- Profundidade: 3 planos chapados (pessoa → cartões/painel colados por cima → legenda). Toda a "profundidade" está **dentro** dos exemplos (texto atrás da modelo; tomates sobre letras; vidro sobre título).

## 7. Movimento (medido)
### 7.1 Ritmo
| Métrica | Valor |
|---|---|
| Duração analisada | 21,85 s (Reel 0:27) |
| Trocas (cortes + trocas de layout) | 9 depois do início do Reel (6 trocas de layout em 1,10 · 2,80 · 7,20 · 8,75 · 12,75 · 14,60 + 3 cortes de take em 6,65 · 12,20 · 20,60) → **~24,7 trocas/min**. O detector automático pegou só 7 eventos (19,1/min): ele não viu as 3 entradas de intruso (2,80 · 8,75 · 14,60), que mudam pouca área |
| Shot médio entre trocas | ~2,2 s em 10 trechos (mediana 1,6 s; mínimo 0,55 s; máximo 6,0 s) |
| % do tempo com movimento | 44,3 % (só gestos da pessoa) |
| Maior trecho parado | 0,25 s |
| Palavras/s | 4,45 |
| Eventos visuais/s | ~4,9 (palavras + cartões + painéis) |
| Maior intervalo sem evento novo | ~0,80 s ("sacanetions", 15,30–16,10) |

### 7.2 Transições
![V02 · trocas frame a frame (ato 1 e entrada do ato 2)](../../assets/referencias-videos/V02/V02-transicoes.jpg)
![V02 · trocas frame a frame (atos 2 e 3 e corte final)](../../assets/referencias-videos/V02/V02-transicoes-2.jpg)

| Tempo (s) | Tipo | Mecânica frame a frame | ms |
|---|---|---|---|
| 0,10 | corte seco (início) | frame N: prévia escura · frame N+1: layout completo P1 | 0 |
| 1,10 · 7,20 · 12,75 | troca seca de 2 camadas | cartão 2 aparece **e** painel troca de cor chapada para exemplo no mesmo frame | 0 |
| 2,80 · 8,75 · 14,60 | troca seca de 2 camadas | cartão 3 aparece **e** o exemplo ganha o intruso no mesmo frame | 0 |
| 6,65 · 12,20 | corte de take | troca o take do criador + cartão 1 do novo ato + painel chapado da nova cor | 0 |
| 20,60 | corte de take | plano mais fechado, sem overlays | 0 |

Nenhuma fusão, máscara, blur ou deslize: **100 % cortes secos**, verificados a 60 fps.

### 7.3 Animação de texto
Nenhuma. A legenda troca palavra a palavra em corte seco (sem fade, escala, blur ou bounce). O ritmo vem da cadência da fala (média de 0,23 s por palavra; "sacanetions" fica 0,80 s).

### 7.4 Câmera e elementos
Câmera fixa. Nenhum elemento gráfico se move: cartões e painel são *cutouts* estáticos que aparecem/desaparecem. O único movimento é o corpo do criador (aponta, ri, se afasta, finge ir embora em 11,6–12,1 s).

### 7.5 Sincronia fala × texto × corte × som
- Cada **troca visual** acontece **+40 a +160 ms depois** do início da palavra de cor (Whisper: rosa 0,00 · bege 0,94 · azul 2,76 · verde 6,58 · bege 7,06 · vermelho 8,68 · azul 12,12 · branco 12,62 · verde 14,54).
- A **legenda** atrasa 0–200 ms em relação ao áudio (média ~+130 ms).
- Cortes de take caem **em silêncio entre frases** (6,65 e 12,20 s), nunca no meio de palavra.
- Não há SFX nas trocas (RMS e agudos medidos ±150 ms em cada troca: nada); as reações "eita porra"/"carai" fazem o papel de *impacto*.

## 8. Som
| Item | Medida |
|---|---|
| Loudness integrado | −17,0 LUFS · LRA 1,2 LU (voz comprimida, plana) |
| Silêncios | nenhum > 300 ms |
| Música | batida de fundo constante, ~98 BPM estimado por autocorrelação dos graves [VERIFICAR]; rótulo do Instagram "…ози, whyslow · dudka beat" [VERIFICAR] |
| SFX | nenhum detectado |
| Voz | perto do microfone, seca (sem reverberação), alta energia, risadas e reações como pontuação |

## 9. O que o vídeo ENSINA
Formato: **RV-V02-n · regra · como aplicar · como checar** (frase original → tradução da gíria → regra objetiva).

1. **RV-V02-1 · 00:00–00:06** — "Rosa sacana com bege fica bom, pô. Agora, se tu joga um azul covarde, eita porra, aí todo mundo vai parar pra ver a porra do seu projeto."
   - *Gíria traduzida:* "sacana" = ousada/vibrante; "covarde" = bom demais, injusto; "parar pra ver" = parar o scroll.
   - **Regra:** par base = 1 dominante saturada + 1 neutro claro **quente**; o que faz parar é o 3º elemento: um acento saturado fora do par.
   - **Como aplicar:** monte toda peça como [dominante 60 %] + [neutro 30 %] + [intruso 10 %]; o intruso entra por último na timeline.
   - **Como checar:** dominante S ≥ 75 %; neutro S ≤ 20 % e B ≥ 97 %; intruso S ≥ 95 %; área do intruso ≤ 15 %.
   - **Aplicação na OpenMind:** regra-base do [Método Criativo](../04-metodo-criativo.md) e do sistema de paletas do [DNA Visual](../01-dna-visual.md).
2. **RV-V02-2 · 00:06–00:12** — "Verde com bege fica bom, pô. Mas se você joga um vermelho pecadinho, aí eu vou ter que sair daqui pra atenção ser toda sua."
   - *Gíria:* "pecadinho" = provocante; "a atenção ser toda sua" = o acento rouba o foco de tudo.
   - **Regra:** o intruso pode até "vibrar" contra a dominante (vermelho × verde = contraste 1,08) **desde que seja objeto/imagem, nunca texto**.
   - **Como aplicar:** acentos de contraste baixo só em formas grandes (foto, sticker, forma); texto sempre no neutro sobre a dominante (≥ 4,5:1).
   - **Como checar:** todo texto ≥ 4,5:1 contra o fundo; acento com contraste < 3:1 só em elementos não textuais.
   - **Aplicação:** [Tipografia e Texto](../03-tipografia-e-texto.md) · [Padrão "nada simples"](../08-padrao-nada-simples.md).
3. **RV-V02-3 · 00:12–00:21** — "Azul com branco: normal demais, né? Agora, se tu joga um verde sacanetions… aí, irmão, não tem muito o que fazer: todo mundo vai ver a porra do teu projeto."
   - *Gíria:* "normal demais" = comum, sem personalidade; "sacanetions" = versão exagerada de "sacana".
   - **Regra:** saturada + branco puro é "seguro/corporativo"; a personalidade vem de um acento **ácido** (lima, H 70–90°, S 100 %, B ≥ 95 %).
   - **Como aplicar:** em peças "azul + branco" (o padrão de quase toda marca de tecnologia) sempre adicione um acento ácido em ≤ 10 %.
   - **Como checar:** o quadro tem ao menos 1 cor fora da família da dominante (Δ matiz ≥ 115°).
   - **Aplicação:** ponte direta com a marca OpenMind (azul + branco) → [Tradução OpenMind](../07-traducao-openmind.md).
4. **RV-V02-4 · mostrado (2,80 · 8,75 · 14,60 s)** — o acento nunca vem como fundo: vem como **intruso que quebra o grid** (pessoa na frente do letreiro; tomates sobre as letras; rabiscos e cards de vidro sobre o título).
   - **Regra:** o acento é carregado por um objeto que **sobrepõe** a tipografia ou o grid.
   - **Como aplicar:** em cada peça, 1 objeto na cor de acento cruza o título (texto atrás do sujeito, adesivo, rabisco, objeto real).
   - **Como checar:** existe pelo menos 1 sobreposição objeto × título por cena.
   - **Aplicação:** [Biblioteca de Elementos](../09-biblioteca-de-elementos.md).
5. **RV-V02-5 · mostrado (toda a peça)** — a paleta é mostrada **com o código hex escrito** ao lado do exemplo.
   - **Regra:** conteúdo "de salvar" mostra o dado copiável (hex, número, nome).
   - **Como aplicar:** sempre que ensinar cor, mostrar o hex legível ≥ 1,5 s.
   - **Como checar:** o vídeo pausado em qualquer ponto do ato mostra os códigos usados; meta de salvamentos ÷ curtidas ≥ 0,3 (este: 0,68).
   - **Aplicação:** [Dicas de Viralização](../06-dicas-de-viralizacao.md) · [KPIs](../../11-laboratorio/01-kpis-e-metas.md).
6. **RV-V02-6 · mostrado** — imagem obedece à fala: cada cor dita entra na tela ≤ 160 ms depois.
   - **Regra:** sincronia fala → imagem ≤ 160 ms (o olho confirma o que o ouvido acabou de ouvir).
   - **Como aplicar:** marcar no roteiro a palavra-gatilho de cada troca.
   - **Como checar:** diferença entre o início da palavra (ASR) e o frame da troca entre 0 e +160 ms.
   - **Aplicação:** [Arquitetura de Retenção](../../04-motor-viral/04-arquitetura-de-retencao.md).
7. **RV-V02-7 · mostrado** — 3 atos com **a mesma métrica** (cor + cor → "agora se tu joga" → reação → promessa).
   - **Regra:** repetição de estrutura ensina o padrão; a variação fica só no conteúdo (cores e exemplos).
   - **Como aplicar:** roteiros-lista com 3 itens de ~6 s cada e frase-molde fixa.
   - **Como checar:** os 3 atos têm duração dentro de ±20 % entre si.
   - **Aplicação:** [Template de Roteiro](../../05-roteiro-e-copy/01-template-de-roteiro.md).
8. **RV-V02-8 · legenda do post** — "NA PEGADA SACANETIONS! Segue o… mais" (CTA de seguir no texto do post; o vídeo não pede nada na tela).
   - **Regra:** CTA de seguir vai na legenda do post; a tela fica 100 % conteúdo.
   - **Como checar:** nenhum card de CTA nos primeiros 90 % do vídeo.
   - **Aplicação:** [Funil Reel → venda](../../10-vendas/01-funil-reel-para-venda.md).

## 10. Por que funciona (análise viral)
- **Gancho de cor pura:** o 1º frame tem um bloco rosa de ~25 % do quadro num feed escuro; a fala começa no frame 1. Não há como "entrar no meio".
- **Promessa útil + prova imediata:** cada afirmação é provada em ≤ 1,7 s com uma peça real; a pessoa aprende sem esforço e **salva** (81,1 mil salvamentos).
- **Padrão de 3 com variação:** previsível o bastante para relaxar, novo o bastante para segurar (3 paletas diferentes).
- **Personalidade:** gírias, palavrões leves, risadas e o "tchau, valeu" transformam aula em entretenimento; as reações fazem o papel de SFX.
- **Densidade:** ~4,9 eventos visuais/s sem nenhuma animação — o ritmo vem do corte, não de efeitos.
- **Compartilhamento:** 24,6 mil envios: é o tipo de vídeo que designers mandam para colegas ("olha essa combinação").

### 10.1 Por que parece feito por humano (anti-cara-de-IA)
**Sinais de mão humana nesta peça**
1. Pessoa real, fala espontânea, gírias regionais e palavrões leves ("eita porra", "carai"), risada fora de hora.
2. Humor físico: "pô, tchau, valeu" e o fingimento de sair de quadro.
3. Imperfeições de edição: vãos de 46 e 22 px entre cartões; o 1º cartão do ato 3 desalinhado (desce 45 px); rótulo branco quase ilegível sobre o lima.
4. Legenda com atraso variável (0–200 ms) e erros corrigidos à mão ("irmão" no lugar do que o ASR ouviu).
5. Exemplos são peças reais e detalhadas (sites com microcopy, foto de campanha, tomates fotográficos), não ilustrações genéricas.
6. Música da biblioteca do Instagram (tendência), não trilha "épica" de banco.
7. Assimetria: legenda fora do centro (37 %), rosto deslocado, painel cortando o peito.

**Erros que uma IA cometeria ao imitar**
- Centralizar tudo e espaçar os cartões com grid perfeito (perde o "feito à mão").
- Animar cada cartão com bounce/fade (o original é seco; animação aqui vira ruído e "template").
- Usar complementar exato (180°) ou paletas de gerador (pastéis), em vez de dominante forte + neutro quente + intruso a −117° a −150° da dominante.
- Fazer exemplos falsos com texto embaralhado ("lorem", letras derretidas) — denuncia na hora.
- Voz neutra/robótica sem reação; legenda "karaokê" colorida em todas as palavras.
- Colocar o acento como fundo ou em texto, quando ele deve ser objeto intruso.

## 11. Especificação técnica de replicação (como foi feito)
1. **Canvas** 1080×1920, 30 fps (o original é Reel 9:16 a 30 fps [VERIFICAR]); duração ~27 s.
2. **Camadas, de baixo para cima:** (1) vídeo do criador em plano médio fixo, cortina preta; (2) painel 832×464 em X 124 · Y 1118; (3) coluna de cartões 212×276 em X 730 (Y 180 / 502 / 802); (4) legenda de 1 palavra, branco, Bold ~92 px, centrada em X 403, baseline Y 351.
3. **Ato (repetir 3×, ~6 s cada):**
   - t0 (palavra "cor 1"): corte seco → cartão 1 (cor 1, rótulo hex) + painel inteiro na cor 1.
   - t0 + ~1,0 s (palavra "cor 2"): cartão 2 (neutro quente) + painel vira a peça de exemplo nas cores 1 + 2.
   - t0 + ~2,7 s (palavra "intruso"): cartão 3 + a peça ganha o objeto intruso na cor 3, sobrepondo o título.
   - fim do ato: reação vocal; corte de take em silêncio.
4. **Sem animação:** in/out points secos; nenhuma transição.
5. **Fechamento:** plano mais fechado, sem overlays, legenda desce para Y ~66 %, fala de CTA.
6. **Áudio:** voz a −17 LUFS, música baixa constante (~98 BPM), sem SFX.

**Checklist "para ficar igual"**
- [ ] 1º frame já com cor chapada + fala + legenda
- [ ] cartões 212×276, raio 12, hex legível (≥ 17 px), vãos levemente irregulares
- [ ] cada troca ≤ 160 ms depois da palavra
- [ ] 3 atos de ~6 s com frase-molde idêntica
- [ ] intruso sempre sobrepõe a tipografia do exemplo
- [ ] zero animação; ~5 eventos visuais/s

### 11.1 Efeitos de After Effects identificados
| Efeito / técnica provável no AE | Tempo | Evidência visual | Parâmetros estimados | Como replicar em código (CSS/Canvas/WebGL) |
|---|---|---|---|---|
| Cortes por marcador (Split Layer / in-out points em *markers* da fala) | 0,10 · 1,10 · 2,80 · 6,65 · 7,20 · 8,75 · 12,20 · 12,75 · 14,60 · 20,60 | mudança completa em 1 frame (60 fps) | 0 ms; offset +40–160 ms após a palavra | `visible = t >= tOn && t < tOff` por camada, com `tOn = palavra.start + 0.10` |
| Shape Layer retângulo arredondado + Text (cartão hex) | 0,10–20,60 | bordas limpas, raio constante, sem sombra | 212×276, Roundness 12, Fill = hex, texto 17 px Bold | `<div style="width:212px;height:276px;border-radius:12px;background:#FC3B7F">` + label centrado |
| Hold keyframes (troca de imagem do painel) | 1,10 · 2,80 etc. | o painel troca de estado sem interpolação | Toggle Hold Keyframe | `img.src = estado[i]` por intervalo; sem `transition` |
| Legenda automática 1 palavra (Source Text com hold) | toda a peça | 1 palavra por vez, troca seca | Bold 92 px, branco, sem stroke | array `[{w,t0,t1}]` → `textContent` por frame |
| Texto atrás do sujeito (Roto Brush 2 + track matte) — **dentro do exemplo** | 2,80–6,65 | a modelo está na frente do "OUTLOUD" | recorte de pessoa; letreiro na camada de baixo | 3 camadas: fundo → texto → PNG recortado (matting) por cima |
| Composição de objeto real (tomates) sobre tipo — dentro do exemplo | 8,75–12,20 | sombra de contato e luz coerentes | 2 PNGs com sombra suave | `drop-shadow(0 12px 18px rgba(0,0,0,.35))` em PNG recortado |
| Rabisco à mão / selo giratório — dentro do exemplo | 14,60–20,60 | setas lima com traço irregular; selo circular com texto em arco | traço ~10 px, pontas redondas | SVG `path` com `stroke-linecap: round`; texto em `textPath` circular |

## 12. Versão OpenMind
> **Como ler esta seção.** O V02 tem uma pessoa na tela, então ele ensina **conteúdo**: 3 atos com a mesma métrica (cor + cor → "agora joga…" → impacto → promessa), hex escrito para copiar, intruso que quebra o grid e imagem que obedece à fala em ≤ 160 ms. O **visual** da versão OpenMind vem do mundo **M3 · Preto & Branco com Brilho** (medido no V09). No ato 3 a peça fecha no combo **C07 · Brilho Azul** ([combos-de-cor.json](../combos-de-cor.json)). Não há talking head nem cortina: o branco chapado mostra as cores da aula sem contaminação, e o preto é onde **o intruso nasce como luz**. Produto, peças e números da OpenMind ficam como `[PREENCHER: …]`; propostas criativas, como `[VALIDAR]`.
>
> **Exceção de aula.** O V02 é uma AULA de cor. As cores da aula são **conteúdo**: os cartões e a peça podem somar até ~30 % da tela. Em cada ato, o "acento" do M3 é o próprio intruso. Cada intruso fica entre **−117° e −150°** da dominante, no sentido anti-horário da roda (o áureo é −137,5°).

### 12.1 Conceitos
1. **"Três cores, um intruso"** (principal) · **M3**, com o ato 3 em **C07** [VALIDAR].
   - Em cada ato, a dominante e o neutro batem como cartões no branco e a peça [PREENCHER] aparece.
   - Corte para o preto: o intruso nasce como **objeto de luz**. Ato 1: esfera. Ato 2: pílula de luz. Ato 3: a **✦** no azul da marca.
   - Volta ao branco com o intruso cruzando o título da peça.
   - **Ponte com a marca:** no ato 3 a regra explica por que o azul da logo funciona como intruso de um vermelho-tijolo (#114BC2, Δ −146,7°).
2. **"Quiz do intruso"** · **M2 + C05 Halo Azul** [VALIDAR].
   - No escuro com horizonte azul, 3 candidatos a intruso aparecem como cartões de vidro: "qual destes?".
   - A resposta abre na tela clara com halo azul, com a conta do ângulo escrita.
   - Pergunta → comentário → resposta no vídeo seguinte.
3. **"Paleta do nicho"** (série) · **M4 + C09 Gradiente Gelo** [VALIDAR]. Cada episódio pega um nicho [PREENCHER: nichos de clientes da OpenMind]: dominante + neutro + intruso aplicados num anúncio desse nicho, com frase em 2 pesos e print card.

> Três conceitos, três mundos (M3, M2 e M4): nada de três vídeos de cor com a mesma cara.

### 12.2 Roteiro em beats (conceito 1 · 24,6 s · 30 fps)
| Beat | Tempo (s) | Locução [VALIDAR] | Tela (M3) |
|---|---|---|---|
| 1 | 0,00–1,10 | "Violeta com creme…" | **Branco.** O cartão #5B25B8 bate (T02); o cartão #FFF5E0 entra 50 px mais baixo. "**violeta** + creme" (a palavra "violeta" em #5B25B8) |
| 2 | 1,10–2,60 | "…fica bonito." | **Branco.** A peça 1 [PREENCHER] em violeta + creme, com 3 pastilhas de hex embaixo |
| 3 | 2,60–3,80 | "Agora joga um verde-esmeralda…" | **Preto.** Uma esfera de luz #05E662 sobe com glow. "#05E662" e "−117°" |
| 4 | 3,80–6,20 | "…e ninguém passa batido." | **Branco.** A peça 1 com a esfera cruzando o título. "ninguém passa batido." gigante, atravessando o quadro e cortado pelas bordas |
| 5 | 6,20–7,40 | "Petróleo com papel…" | **Branco.** O cartão #006373 bate; o cartão #FCF7E8 entra. "**petróleo** + papel" |
| 6 | 7,40–8,80 | "…elegante." | **Branco.** A peça 2 [PREENCHER] |
| 7 | 8,80–10,00 | "Mas um âmbar aceso…" | **Preto.** Uma pílula de luz #FCD505 com glow. "#FCD505" e "−138°" |
| 8 | 10,00–12,20 | "…e a peça fala sozinha." | **Branco.** A peça 2 com a pílula sobre o título. "fala sozinha." gigante |
| 9 | 12,20–13,40 | "Tijolo com branco…" | **Branco.** O cartão #C72914 bate; o cartão #FFFFFF entra (filete de 2 px). "**tijolo** + branco" |
| 10 | 13,40–14,60 | "…bonito, mas previsível." | **Branco.** A peça 3 [PREENCHER] |
| 11 | 14,60–16,40 | "Agora joga o azul da OpenMind…" | **Preto.** A **✦** #3178E6 nasce com glow #4F93F5 (a única ✦ do vídeo). "#114BC2" e "−147°" |
| 12 | 16,40–18,80 | "…pronto: todo mundo olha." | **Branco.** A peça 3 com rabiscos e setas à mão em #114BC2 sobre o título. "todo mundo olha." gigante |
| 13 | 18,80–21,80 | "A regra: gira a principal de 117 a 150 graus pra trás na roda. Esse é o teu intruso." | **Branco.** Cartão-resumo com as 3 paletas em colunas, os hex e os ângulos. É o quadro para pausar e salvar |
| 14 | 21,80–23,00 | "Salva pra usar no próximo projeto." [VALIDAR CTA] | **Preto.** Anel de luz #4F93F5 se desenha com check; "salva." |
| 15 | 23,00–24,60 | (respiro) | **End card M0** (logo; a ✦ já foi usada no ato 3) |

A locução tem 67 palavras em cerca de 23 s, ou seja, ≈ 2,9 palavras/s (a referência fala 4,45/s). A métrica dos 3 atos se repete; o **objeto-intruso muda** a cada ato.

### 12.3 Mapeamento: técnica do V02 → mundo M3
| Técnica medida no V02 | Na OpenMind (motion puro, M3) | Camada |
|---|---|---|
| Cortina preta #08090D + pessoa (36 % da tela) | **Branco chapado #FFFFFF** nas cenas de cor (lê os hex sem contaminação) + **preto #010101** só no nascimento do intruso | Tela |
| Cartões hex 212×276 em coluna, um por cor falada | Cartões 400×540 que batem (T02) com o hex escrito; o 2º entra 50 px mais baixo (irregularidade de propósito) | Cartões |
| Painel de baixo: cor chapada → peça → peça + intruso | Peça em tela (estado A) → o intruso nasce no preto → a peça volta com o intruso (estado B) | Prova |
| Intruso que quebra o grid (modelo, tomates, rabiscos, cards de vidro) | Objeto 3D de luz (esfera, pílula, ✦) que cruza o título da peça; no ato 3, rabiscos feitos à mão em #114BC2 | Intruso |
| Legenda Montserrat Bold 92 px minúscula, uma palavra por vez | Palavra-chave colorida no branco (regra do M3: 1 palavra colorida) + letras gigantes que atravessam o quadro | Texto |
| Reação "eita porra" como impacto vocal | O intruso **estoura em luz** (glow 1 → 3× em 120 ms) + SFX grave | Impacto |
| Troca ≤ 160 ms depois da palavra | Igual (0 a +160 ms) | Sincronia |
| 3 atos com a mesma métrica | Igual, mas com o objeto-intruso diferente em cada ato | Estrutura |
| CTA só no texto do post | Anel de luz com check + "salva." no preto | CTA |
| — | End card M0 | Ponte |

**Tela · tinta · acento (M3 + aula) e contraste**
| Camada | Hex | Uso | % do tempo / da tela | Contraste |
|---|---|---|---|---|
| Tela clara | #FFFFFF chapado | cartões, peças, resumo | ~72 % do tempo | — |
| Tela escura | #010101 + glow do intruso (elipse 34 % × 20 %, cor a 50 %) | nascimento do intruso, CTA | ~22 % do tempo | — |
| Tinta | #08090A no branco · #F2FAF2 no preto | palavras, hex, letras gigantes | 2–12 % (letras gigantes) | 19,93 · 19,61 |
| Acento (= intruso do ato) | #05E662 · #FCD505 · ✦ #3178E6 com glow #4F93F5 | objeto de luz + Δ escrito | 2–6 % nas cenas pretas (objeto + glow) | no preto: 12,43 · 14,57 · #4F93F5 6,78 |
| Cores da aula | dominante + neutro dos cartões e das peças | prova | até ~30 % nas cenas de peça | palavra colorida no branco: #5B25B8 8,74 · #006373 6,93 · #C72914 5,59; neutro × dominante 8,07 · 6,47 · 5,59 |
| Intruso na peça | o mesmo do ato (ato 3: pintura #114BC2) | objeto sobre o título | ≤ 15 % da peça | nunca texto (o #114BC2 sobre o tijolo dá 1,3:1 e **vibra de propósito**, como o tomate × verde da referência) |
| Ponte | ato 3 = o azul da marca · end card M0 | — | — | — |

Δ de matiz dominante → intruso (regra de −117° a −150°; áureo −137,5°):
- ato 1 = **−117,2°**;
- ato 2 = **−137,8°**;
- ato 3 = **−146,7°** na pintura #114BC2; a ✦ em #3178E6 fica em −150,6°, no limite.

Regras do mundo que valem aqui:
- Toda a luz mora no preto; o branco é chapado (sem sombra, sem gradiente).
- No máximo 2 cores vivas por quadro (dominante + intruso).
- O M3 pode inverter a proporção, mas aqui o branco domina porque é aula de cor.

### 12.4 🧠 Prompt técnico de produção (copiar e colar)
```text
PAPEL
Você é diretor(a) de motion da ÓRBITA (OpenMind). Você produz uma AULA DE COR EM MOTION PURO (nenhuma
pessoa na tela) no mundo M3 "Preto & Branco com Brilho" (medido no V09). O CONTEÚDO vem da técnica do
V02: 3 atos com a mesma métrica, hex escrito para copiar, intruso que quebra o grid, troca ≤ 160 ms
depois da palavra. Este prompt vem DEPOIS de OM-00 e OM-06. Em conflito: proibições > este prompt >
OM-06 > OM-00.

PREENCHA ANTES (se faltar, PARE e pergunte; não invente)
- PEÇA_1, PEÇA_2, PEÇA_3: [PREENCHER: 3 peças reais (post, embalagem, site) com direito de uso].
  Cada uma em 2 estados: A = dominante + neutro; B = A + o intruso sobre o título.
- RABISCOS DO ATO 3: [PREENCHER: traços feitos à mão por um designer (tablet), exportados em SVG].
- LOCUÇÃO: [PREENCHER: voz própria aprovada ou locutor contratado; nunca clonar uma voz de referência].
- CTA: [PREENCHER; proposta: "salva pra usar no próximo projeto"].

OBJETIVO
Ensinar a regra do intruso (dominante + neutro + intruso a −117°…−150° na roda) em ~23 s, em 3 atos
iguais na métrica e diferentes no objeto.
- Cada cor dita aparece em ≤ 160 ms.
- O intruso nasce como LUZ no preto e volta ao branco quebrando o grid da peça.
- O espectador pode pausar no resumo e copiar todos os hex.

FORMATO E RENDER
- 1080×1920, 30 fps, 24,6 s (738 frames).
- HTML/CSS + SVG (rabiscos, anel) + 3 objetos 3D pré-renderizados (esfera, pílula, ✦) como sequência
  PNG com alpha, com o glow feito em CSS (não "assado" no PNG).
- Tudo é função pura de t em window.SCENE.frame(t). Sem CSS transitions, sem requestAnimationFrame.
- Captura: Playwright, deviceScaleFactor 2 → 2160×3840.
- Encode: ffmpeg libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart. Entrega 1080×1920 (lanczos).
- Fontes locais: Montserrat 600/700/800 (tabular-nums nos hex).

MUNDO M3 (hex exatos; exceção de aula registrada)
- Tela clara: #FFFFFF chapado. Nenhuma sombra, gradiente ou textura no branco.
- Tela escura: background: radial-gradient(34% 20% at 50% 50%, COR_DO_INTRUSO a 50 %, transparent 72%),
  #010101. COR_DO_INTRUSO = rgba(5,230,98,.5) no ato 1 · rgba(252,213,5,.5) no ato 2 ·
  rgba(79,147,245,.5) no ato 3 e no CTA.
- Tinta: #08090A no branco · #F2FAF2 no preto.
- Cores da aula (intruso = dominante − 117° a − 150° na roda HSB, sentido anti-horário):
  ATO 1: dominante #5B25B8 (H 262°) · neutro #FFF5E0 · intruso #05E662 (H 144,8°; Δ −117,2°)
  ATO 2: dominante #006373 (H 188,3°) · neutro #FCF7E8 · intruso #FCD505 (H 50,5°; Δ −137,8°)
  ATO 3: dominante #C72914 (H 7°) · neutro #FFFFFF · intruso #114BC2 (azul da logo; Δ −146,7°);
         o objeto de luz é a ✦ #3178E6 (Δ −150,6°) com glow #4F93F5.
- Texto sobre cor: sempre no neutro do ato (8,07 · 6,47 · 5,59:1). O intruso NUNCA é texto na peça
  nem fundo.
- No máximo 2 cores vivas por quadro: dominante + intruso.

TIPOGRAFIA (Montserrat; no branco, 1 palavra colorida por quadro)
- Linha-chave: 800, 96 px, tracking −2 %, y 330. Só o nome da dominante vai na cor dela
  ("violeta" #5B25B8 8,74:1 · "petróleo" #006373 6,93:1 · "tijolo" #C72914 5,59:1);
  "+ creme / + papel / + branco" vai em tinta.
- Hex nos cartões: 700, 30 px, tabular-nums, tracking +2 %. Branco no cartão escuro ou saturado;
  #08090A no cartão claro.
- No preto: hex 700, 40 px, #F2FAF2, y 1240. Δ ("−117°") 800, 140 px, na cor do intruso
  (#05E662 · #FCD505 · #4F93F5), y 1400.
- Letras gigantes: 800, 300 px, tracking −4 %, #08090A, maiores que o quadro (cortadas pelas bordas).
- Resumo: Δ 800 72 px · regra 800 44 px · hex 600 26 px.
- CTA: "salva." 800, 200 px, #F2FAF2.
- Sem legenda corrida.

ELEMENTOS (px no canvas 1080×1920)
- Cartão dominante: 400×540, raio 24, x 100–500 · y 470–1010. Hex no canto inferior esquerdo
  (padding 28).
- Cartão neutro: 400×540, raio 24, x 520–920 · y 520–1060 (50 px mais baixo: imperfeição
  intencional). Se o neutro for claro, filete de 2 px rgba(8,9,10,.10).
- Peça: 760×950, raio 24, x 160–920 · y 300–1250, sem sombra (filete de 2 px a 10 % se a borda for
  clara). Embaixo, 3 pastilhas 96×96 (raio 16), y 1300–1396, com o hex embaixo de cada uma.
- Intruso 3D (no preto), centro (540, 860):
  ato 1 = esfera Ø 380 #05E662 brilhante, com realce no topo;
  ato 2 = pílula de luz 560×150 #FCD505;
  ato 3 = ✦ de 4 pontas, 320 px, #3178E6 em material de vidro (reflexo interno #A4CEFC).
- Intruso na peça (estado B): o MESMO objeto recortado, cruzando o título e cobrindo 20–40 % da altura
  das letras; sombra de contato drop-shadow(0 12px 18px rgba(0,0,0,.35)) DENTRO da peça.
  No ato 3: os rabiscos SVG (traço 6 px #114BC2, pontas redondas) + 2 setas à mão, sem ✦.
- Resumo: 3 colunas (x 120–340 · 430–650 · 740–940). Cada coluna tem dominante 200×200, neutro 200×120
  e intruso Ø 120. O Δ fica embaixo e o hex ao lado de cada pastilha.
  Regra em cima (y 330): "intruso = principal − 117° a − 150°".
- Anel do CTA: Ø 360, traço 14 px #4F93F5, glow 0 0 40px rgba(79,147,245,.45); check 14 px
  #F2FAF2 dentro.
- End card M0: radial-gradient(42% 26% at 50% 44%, rgba(79,147,245,.36), transparent 72%), #05080F.
  Logo oficial com 460 px de largura em (540, 880). Sem ✦: ela já apareceu no ato 3.

LAYOUT E ZONAS SEGURAS
- Zona crítica x 60–940 · y 250–1500. As letras gigantes podem sair pelas bordas: é o efeito.
  Elas ficam em y 1300–1500 (abaixo da peça), nunca sobre os hex.
- Nada essencial em y > 1500 (base do app).

LINGUAGEM DE MOVIMENTO (números)
- Trocas de cena: corte seco, 0 a +160 ms depois da palavra-gatilho (use os tempos reais da locução).
- Cartão dominante (T02): escala 1,7 → 1 em spring.ui (f 2,3 Hz · ζ 0,45), blur de movimento 20 → 0 px
  em 4 frames.
- Cartão neutro: 180 ms depois, entra 120 px pela direita em spring.ui.
- Peça (estado A): entra por corte; dentro dela, nada se mexe.
- Intruso no preto: sobe de y +300 até o centro em spring.heavy (f 1,0 Hz · ζ 0,65). O glow cresce de
  0 a 50 % em 300 ms e depois "respira" ±5 % a 1,2 Hz. Rotação lenta de 0 a 8° no hold.
  A ✦ gira 45° uma única vez (360 ms).
- Estouro (fim de cada beat preto): o glow escala 1 → 3× e a opacidade vai a 100 % em 120 ms →
  corte para o branco (estado B).
- Letras gigantes: entram pela direita já em movimento; x vai de +600 a −900 px em 1,4 s (linear), com
  blur horizontal de 18 px.
- Resumo: as pastilhas pulam em spring.ui com stagger 60 ms, coluna a coluna; o Δ conta no odômetro
  (T03) até o valor.
- Anel: desenha de 0 a 360° em 400 ms (ease-out-cubic); o check se desenha 250 ms depois.
- Proibido: fade entre cenas, slide de template, glitch, partículas, sombra no branco.

CENA A CENA (tempos-alvo; prenda à locução real)
- 0,00: branco; o cartão #5B25B8 bate no frame 0. "violeta" em #5B25B8 + "+ creme".
- 0,55: o cartão #FFF5E0 entra.
- 1,10: CORTE → PEÇA_1 (A) + pastilhas.
- 2,60: CORTE → preto, glow verde; a esfera sobe; "#05E662" em 2,80; "−117°" em 2,95.
- 3,68: estouro.
- 3,80: CORTE → PEÇA_1 (B); "ninguém passa batido." atravessa entre 4,10 e 5,50.
- 6,20: CORTE → branco: cartão #006373 + "petróleo + papel"; 6,75: cartão #FCF7E8.
- 7,40: CORTE → PEÇA_2 (A).
- 8,80: CORTE → preto, glow âmbar; a pílula sobe; "#FCD505" e "−138°"; 9,88: estouro.
- 10,00: CORTE → PEÇA_2 (B); "fala sozinha." atravessa entre 10,40 e 11,80.
- 12,20: CORTE → branco: cartão #C72914 + "tijolo + branco"; 12,75: cartão #FFFFFF com filete.
- 13,40: CORTE → PEÇA_3 (A).
- 14,60: CORTE → preto, glow azul; a ✦ sobe e gira 45°; "#114BC2" e "−147°"; 16,28: estouro.
- 16,40: CORTE → PEÇA_3 (B): os rabiscos se desenham (stroke-dashoffset, 500 ms no total, com traços
  em ordem de mão); "todo mundo olha." atravessa entre 17,00 e 18,40.
- 18,80: CORTE → resumo: a regra entra em 18,90; as colunas pulam de 19,30 a 20,10; os Δ contam até
  20,60.
- 21,80: CORTE → preto: o anel se desenha; o check entra em 22,45; "salva." bate em 22,30.
- 23,00: CORTE → end card M0; a logo pousa em spring.heavy; segurar até 24,60.

LOCUÇÃO E SOM
- Locução [PREENCHER: voz]: viva, com sorriso na voz; a métrica igual nos 3 atos ("X com Y… agora
  joga…").
- Mix conforme as specs de render: ~−14 LUFS [VERIFICAR], true peak ≤ −1 dBTP. Música 100–110 BPM,
  12–14 dB abaixo da voz.
- SFX (−28 a −32 LUFS), e mais nenhum:
  "pop" seco em cada cartão que bate;
  "whoomp" grave (subgrave ~60 Hz, 300 ms) em cada intruso que nasce;
  "shimmer" de 400 ms só na ✦;
  "clique" no check do anel.

ANTI-CARA-DE-IA (obrigatório)
- O 2º cartão entra 50 px mais baixo; os rabiscos do ato 3 são traço humano de verdade, não um path
  perfeito.
- As peças são reais [PREENCHER]; os hex são reais e copiáveis; a conta do ângulo está certa e pode ser
  conferida.
- O objeto-intruso muda a cada ato (esfera → pílula → ✦): o padrão se repete na métrica, não no
  desenho.
- O timing segue a voz real (respirações mantidas), não uma grade fixa.

PROCESSO
FASE 1 — Bíblia: paletas e Δ conferidos por script, peças nos 2 estados, locução gravada e tabela de
         palavras-gatilho.
FASE 2 — Style frames: 6 quadros (0,3 · 2,9 · 4,5 · 15,0 · 17,2 · 20,5 s). PARE e espere aprovação
         (Gate 2).
FASE 3 — Implementação, captura e encode.
FASE 4 — QC e entrega.

QC (metas numéricas; reprovar se falhar)
- Atraso fala → troca entre 0 e +160 ms em todas as trocas; ≥ 14 trocas de layout.
- Eventos visuais ≥ 3,5/s; maior trecho sem evento ≤ 0,9 s; locução de 2,6 a 3,2 palavras/s.
- Tempo de tela: branco ≥ 60 %; preto ≥ 4 respiros (3 intrusos + CTA); M0 só no fim.
- Cor:
  Δ de cada intruso entre −117° e −150°, conferido pela conta HSB e não no olho;
  ≤ 2 cores vivas por quadro;
  azul OpenMind só no ato 3, no anel do CTA e no end card.
- Contraste: palavra colorida ≥ 4,5:1; hex ≥ 4,5:1; nenhum texto no intruso.
- O resumo fica ≥ 2,5 s parado o suficiente para print (só os Δ se mexem).
- ffprobe ok; loudness conforme as specs; Scorecard ≥ 85; Padrão "nada simples" aprovado.

ENTREGÁVEIS
- master_2160.mp4 e entrega_1080.mp4
- 6 style frames
- folha de contato a cada 0,4 s
- JSON de tempos e JSON das paletas (hex, HSB e Δ)
- legenda do post com os 9 hex escritos

PROIBIÇÕES
- Nada de pessoa, talking head ou "apresentador gerado".
- Não usar rosto, voz, bordões ("sacana", "sacanetions", "eita porra"), música nem as peças do criador
  de referência.
- Não inventar clientes, números ou resultados.
- Não colocar sombra ou gradiente no branco.
- Não usar a ✦ mais de 1 vez. Não usar a Orbe como protagonista.
```

### 12.5 Botões de variação
Os botões de **cor** mudam só acento (aqui, o ângulo do intruso: gira só a matiz, mantendo S e B do intruso original), tela, brilho e textura, nunca "uma paleta nova inteira". Os outros botões mudam objeto, tipografia, layout, transição e ritmo. **A cada novo vídeo, mude pelo menos 4 botões.**

| Botão | Opção A (padrão) | Opção B | Opção C |
|---|---|---|---|
| Acento = ângulo do intruso (mesmas dominantes) | escalada −117,2° · −137,8° · −146,7° (#05E662 · #FCD505 · #114BC2) | todos no áureo −137,5° (#05E616 · #FCD605 · #1130C2; o ato 2 quase não muda porque já está em −137,8°; no ato 3 deixa de ser o azul da logo) | todos no extremo −150° (#23E605 · #FCA305 · #1155C2), mais "choque" |
| Tela | branco 72 % · preto 22 % (aula) | preto dominante (65 %, fiel ao V09), com o branco só nas peças e no resumo | branco 90 %: o preto só aparece nos 3 nascimentos de intruso (0,8 s cada) |
| Brilho | glow do intruso a 50 % no preto (M3) | halo duplo: glow + anel fino de luz de 2 px em volta do objeto | sem glow: o objeto chapado, só com sombra de contato dentro da peça |
| Textura | lisa (V09) | grão 2 % (estático, seed fixa) só no preto | reflexo especular forte no objeto 3D (vidro) |
| Objeto-intruso | esfera → pílula → ✦ | ícones 3D do nicho na cor do intruso [PREENCHER: ex. xícara, tesoura, chave] | a inicial do nome da cor em 3D ("E", "Â", ✦) |
| Tipografia | Montserrat 800 | Inter Tight 800 + Instrument Serif Italic no nome da cor | Anton maiúscula |
| Layout | cartões lado a lado + peça grande | assimétrico: cartões empilhados à esquerda, peça à direita | cartões em leque sobre a peça |
| Transição | corte seco + estouro de luz | flash branco de 2 frames em cada intruso | luz que varre o quadro (T05 wipe com borda brilhante) do preto para o branco |
| Ritmo | 3 atos de ~6 s | 2 atos + quiz "qual é o intruso?" (resposta no próximo vídeo) | 1 ato longo com 3 intrusos testados e 1 escolhido |

**3 combinações prontas**
1. **"Laboratório de luz"** (fiel ao V09): escalada + preto dominante + glow 50 % + lisa + esfera/pílula/✦ + Montserrat + cartões lado a lado + corte seco com estouro + 3 atos.
2. **"Ateliê branco"**: áureo + branco 90 % + sem glow + grão 2 % + ícones do nicho + Instrument Serif + assimétrico + luz que varre + 1 ato longo.
3. **"Quiz do intruso"**: extremo −150° + branco 72/preto 22 + halo duplo + reflexo de vidro + inicial em 3D + Anton + leque + flash branco + 2 atos + quiz.

## 13. Frames-chave
![Visão geral a cada 0,5 s](../../assets/referencias-videos/V02/V02-visao-geral.jpg)
*Visão geral (0,10–21,60 s): repare na repetição da métrica nos 3 atos e no plano final sem overlays.*

![Painel: cor chapada → exemplo → exemplo + intruso](../../assets/referencias-videos/V02/V02-zoom-paineis.jpg)
*Os 9 estados do painel: em cada linha, cor 1 chapada → peça nas cores 1 + 2 → peça + intruso.*

![As 3 colunas de cartões hex](../../assets/referencias-videos/V02/V02-zoom-paletas.jpg)
*P1 #FC3B7F/#FEF1CF/#0032A8 · P2 #018D3E/#FDF7E6/#E71506 · P3 #0131CD/#FFFFFF/#B9FC01; repare no vão irregular e no rótulo ilegível sobre o lima.*

| | | |
|---|---|---|
| ![0,40 s](../../assets/referencias-videos/V02/V02-kf-00.40s.jpg) | ![1,60 s](../../assets/referencias-videos/V02/V02-kf-01.60s.jpg) | ![3,40 s](../../assets/referencias-videos/V02/V02-kf-03.40s.jpg) |
| **0,40 s** — 1º estado: cartão rosa + painel rosa chapado + "sacana" | **1,60 s** — bege entra; site OUTLOUD (creme sobre rosa) | **3,40 s** — intruso azul: modelo sentada na frente do letreiro |
| ![6,90 s](../../assets/referencias-videos/V02/V02-kf-06.90s.jpg) | ![7,80 s](../../assets/referencias-videos/V02/V02-kf-07.80s.jpg) | ![9,30 s](../../assets/referencias-videos/V02/V02-kf-09.30s.jpg) |
| **6,90 s** — novo take, painel verde chapado | **7,80 s** — BOLDNOVA creme sobre verde | **9,30 s** — tomates vermelhos sobre as letras (contraste 1,08 que vibra) |
| ![12,40 s](../../assets/referencias-videos/V02/V02-kf-12.40s.jpg) | ![13,40 s](../../assets/referencias-videos/V02/V02-kf-13.40s.jpg) | ![15,50 s](../../assets/referencias-videos/V02/V02-kf-15.50s.jpg) |
| **12,40 s** — ato 3: azul chapado | **13,40 s** — BASE CLUB branco sobre azul ("normal demais") | **15,50 s** — lima ácido: "#", rabiscos, selo e cards de vidro |
| ![21,00 s](../../assets/referencias-videos/V02/V02-kf-21.00s.jpg) | | |
| **21,00 s** — plano final mais fechado, sem overlays, legenda no centro-baixo | | |

## 14. O que NÃO copiar
- O criador (@jorgedaweb): rosto, óculos-assinatura, voz, cadeira/cortina como "cenário dele", bordões ("sacana", "sacanetions", "covarde", "pecadinho", "eita porra", "carai", "os parceiro").
- A música da biblioteca usada no Reel.
- As peças de exemplo (OUTLOUD, BOLDNOVA, BASE CLUB, a modelo, as fotos): são trabalhos de terceiros; levamos só a lógica "intruso sobre o título".
- As paletas exatas como "paleta OpenMind": elas servem para entender a lógica; as nossas estão na seção 12.
- O **formato talking head** (pessoa, cadeira, cortina, legenda gigante ao lado do rosto): na OpenMind a aula vira **motion puro** no mundo M3, com o branco para ler as cores e o preto para o intruso nascer como luz (ver 12.1).
- Levamos **só a técnica**: 3 atos com métrica fixa, sincronia fala → troca ≤ 160 ms, cartões hex copiáveis, intruso que quebra o grid, intruso entre −117° e −150° da dominante, corte seco.

---
### ✅ Critério de pronto
- [x] Transcrição e textos conferidos frame a frame
- [x] Medidas (cores, tamanhos, tempos) registradas
- [ ] Prompt técnico OpenMind usado em 1 produção [PREENCHER: ID OM-R###]
- [ ] Aprendizados levados ao DNA (docs 01–09 do módulo 14)
