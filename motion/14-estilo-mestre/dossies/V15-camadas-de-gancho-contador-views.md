# 🎨 V15 — Camadas de gancho com contador de views ("de 100 a 10,2 mi")

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** dossiê completo do vídeo de referência V15 (FONTE-004): o que ele diz, como foi construído frame a frame e como a IA reproduz esse padrão para a OpenMind.
> **Depende de:** [Registro de Fontes](../../12-referencias/00-registro-de-fontes.md) · [OM-00](../../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · **Alimenta:** [DNA Visual](../01-dna-visual.md) · [DNA de Movimento](../02-dna-de-movimento.md) · [Método Criativo](../04-metodo-criativo.md) · [OM-06](../../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

---

> **Como ler este dossiê.** Medido nos 407 frames (1 a cada 50 ms). Posições em % do quadro do Reel e tamanhos em px num canvas 1080×1920, com a conversão de aspect-fill `x_canvas = 96 + 1,5·x_tela` e `y_canvas = 1,5·y_tela` `[VERIFICAR]`. O V15 é o oposto do V07: **quase zero animação**. A força está no **roteiro em camadas** e num **sistema de 3 sobreposições de UI** (rótulo da camada, contador de views e legenda) que muda a cada take. É o melhor exemplo do lote de como **ensinar mostrando**: o vídeo é a própria demonstração da regra.

## 0. Ficha técnica

| Campo | Valor |
|---|---|
| ID · fonte | V15 · FONTE-004 |
| Arquivo original (não versionado) | `6e8057c8-ScreenRecording_12-18-2026_10-46-25_1.mp4` (6,7 MB, gravação de tela do app do Instagram) |
| Gravado em | 2026-12-18 |
| Duração · resolução · fps | 20,35 s · gravação 592×1280 a ~60 fps (VFR, média 59,95) · Reel 9:16 em aspect-fill · fps nativo provável 30 `[VERIFICAR]` |
| Frames analisados (1 a cada 50 ms) | 407 |
| Reels contidos | 1 · A: 0,00–20,35 s |
| Criador(es) visível(is) | @robertmckeaveney (crédito público) |
| Idioma e tipo de áudio | voz dublada por IA em PT-BR ("Traduzido com IA"); legendas e rótulos na tela em inglês (original); cama tonal contínua de fundo `[VERIFICAR]` |
| Sinais de desempenho visíveis | 89,1 mil curtidas · 558 comentários · 1.850 republicações · 21,1 mil envios · 66,3 mil salvamentos. Legenda: "Bom gancho = adicionando camadas para… mais". Salvamentos ≈ 74 % das curtidas e envios ≈ 24 %: conteúdo-ferramenta, guardado e repassado. Comentários baixos (0,6 %), porque **não há CTA de comentário** |
| Arquétipo | Aula-demonstração talking head com sobreposição de UI ("o vídeo é o exemplo"): 6 takes, um por camada, com jump cuts |
| Tema | Como construir um gancho por camadas: valor → afirmação ousada → resultado → número → credibilidade → "vira seguidor". Cada camada multiplica as views por ≈ 10 (100 → 10,2 mi, valores ilustrativos do vídeo) |

## 1. Em uma frase

A mesma frase de gancho é regravada 6 vezes, cada vez com **uma camada a mais**. Um rótulo no topo nomeia a camada, um contador de views sobe ×10 a cada versão e uma legenda de 1–3 palavras acompanha a fala. A última camada é a piada e o CTA ao mesmo tempo: "a coisa que você pode fazer nos próximos 2 segundos é seguir o melhor marqueteiro do mundo", com o cartão do perfil aparecendo na tela.

## 2. Transcrição integral

Fala = dublagem por IA em PT-BR (Whisper large-v3-turbo, 80 palavras). Silêncio de 0 a 0,51 s (teaser mudo): **1ª palavra em ≈ 0,51 s** (o Whisper marca 0,00). Fala até 20,12 s = **3,98 palavras/s**, sem pausas > 350 ms dentro das frases. Entre os takes há micro-silêncios de 50–150 ms. O texto da tela é o original em inglês.

| Tempo (s) | Fala (dublagem PT-BR, fiel) | Legendas na tela (EN, original) | Tradução PT-BR das legendas | Observação |
|---|---|---|---|---|
| 0,00–0,45 | *(silêncio)* | hooks and | ganchos e | teaser: frame do take da camada 4 (1M) |
| 0,51–1,60 | "Como criar um bom gancho?" | How to make a · good hook. | Como fazer um · bom gancho. | camada 0: tema/valor |
| 1,76–3,30 | "Essa é a melhor forma de criar um bom gancho." | This is the · best way to · make a good · hook. | Essa é a · melhor forma de · fazer um bom · gancho. | camada 1: + afirmação ousada (superlativo) |
| 3,80–5,80 | "Essa é a melhor forma de criar um gancho que ninguém pula." | This is the · best way to · make a hook · people never · scroll past. | Essa é a · melhor forma de · fazer um gancho · que as pessoas nunca · pulam. | camada 2: + resultado/payoff |
| 6,48–9,00 | "Essas são as 3 melhores formas de criar um gancho que ninguém pula." | These are the · 3 best ways · to make a · hook people · never scroll · past. | Essas são as · 3 melhores formas · de fazer um · gancho que as pessoas · nunca · pulam. | camada 3: + número |
| 9,60–13,76 | "Eu testei 30 ganchos, e essas são as 3 coisas que tornam um gancho impossível de pular." | I tested 30 · hooks and · these are the · 3 things that · make a hook · impossible to · scroll past. | Eu testei 30 · ganchos e · essas são as · 3 coisas que · tornam um gancho · impossível de · pular. | camada 4: + credibilidade; o resultado fica mais forte ("impossível") |
| 14,30–19,86 | "Tem uma coisa que você pode fazer nos próximos 2 segundos para criar ganchos melhores, e é seguir o melhor marqueteiro do mundo." | There's one · thing you can · do in the · next 2 · seconds to · make better · hooks, and · that's · following the · best marketer · in the world. | Tem uma · coisa que você pode · fazer nos · próximos 2 · segundos para · fazer ganchos · melhores, e · isso é · seguir o · melhor marqueteiro · do mundo. | camada 5: + urgência de tempo + CTA de seguir disfarçado de dica; aponta para cima em 18,9–19,6 s |

## 3. Todos os textos na tela

51 itens: 7 estados de rótulo, 7 de contador, 36 blocos de legenda (+ 3 vazios) e 1 cartão de perfil. **Tipografia única** (classe geométrica bold: Montserrat Bold/ExtraBold ou Poppins Bold `[VERIFICAR]`), branca #FCFAFA com **contorno preto de ≈ 4–5 px** e sombra curta. **Nenhuma animação de entrada:** tudo troca a seco (0 ms). "Caixa" = altura da bbox em px @1080×1920.

**3a. Rótulo da camada e contador (topo)**

| Entra (s) | Sai (s) | Texto exato | Tipo | Tipografia | Cor (hex) | Posição (% x,y) | Tamanho (px @1080×1920) | Animação (ms) |
|---|---|---|---|---|---|---|---|---|
| 0,00 | 0,45 | credibility + numbered / claim + payoff | rótulo (teaser) | geométrica bold, caixa-baixa, contorno preto | #FCFAFA / contorno #000 | (49,9; 23,1) | bloco 738×117 (2 linhas) | já na tela; troca seca |
| 0,00 | 0,45 | 👁 1M | contador (teaser) | idem, menor | #FCF9FB sobre miniatura verde | (49,8; 29,7) | dígitos 27 de altura; miniatura ≈ 204×86 | idem |
| 0,45 | 1,65 | Basic value hook | rótulo, camada 0 | idem | #FCFAFA | (49,9; 24,6) | caixa 42, largura 543 | 0 ms (no jump cut) |
| 0,45 | 1,65 | 👁 100 | contador | idem | branco sobre miniatura cinza-escura | (49,8; 29,7) | 134×27 (texto) | 0 ms |
| 1,65 | 3,35 | adding bold claim | rótulo, camada 1 | idem | #FCFAFA | (50,0; 24,7) | caixa 42 (52 com descendente), ≈ 560 | 0 ms |
| 1,65 | 3,35 | 👁 1,003 | contador | idem | branco sobre miniatura marrom | (49,8; 29,7) | ≈ 160×27 | 0 ms |
| 3,35 | 6,45 | bold claim + payoff | rótulo, camada 2 | idem | #FDF8F9 | (50,0; 24,9) | caixa 52, largura 618 | 0 ms |
| 3,35 | 6,45 | 👁 10.2K | contador | idem | branco sobre miniatura azul-marinho | (49,8; 29,7) | ≈ 165×27 | 0 ms |
| 6,45 | 9,85 | numbered claim / + payoff | rótulo, camada 3 (2 linhas) | idem | #FCFAFA | (50,0; 23,1) | bloco ≈ 560×117 | 0 ms; o bloco cresce **para cima** (base fixa em y ≈ 502 px) |
| 6,45 | 9,85 | 👁 108K | contador | idem | branco sobre miniatura azul-escura | (49,8; 29,7) | ≈ 165×27 | 0 ms |
| 9,85 | 14,60 | credibility + numbered / claim + payoff | rótulo, camada 4 | idem | #FBF9F8 | (49,9; 23,1) | bloco 738×117 | 0 ms |
| 9,85 | 14,60 | 👁 1M | contador | idem | branco sobre miniatura verde (folhagem) | (49,8; 29,7) | ≈ 120×27 | 0 ms |
| 14,60 | 20,35 | turns you into / a follower 🫡 | rótulo, camada 5 | idem + emoji colorido **cortado ao meio** | #FBF9FA | (49,9; 23,0) | bloco 448×105 | 0 ms |
| 14,60 | 20,35 | 👁 10.2M | contador | idem | branco sobre miniatura de teclado de notebook | (49,7; 29,7) | 177×27 | 0 ms |
| 18,70 | 20,35 | (cartão do perfil do criador: avatar, @, nome, 72 posts · 563K followers · 75 following, bio com cargo) | prova de autoridade (print de UI) | SF Pro (UI do Instagram) | fundo #101015, texto branco, selo azul | x 318–939, y 98–398 px (≈ topo, centro-direita) | ≈ 620×300 | entra a seco (0 ms), sem moldura nem sombra |

**3b. Legenda central (1–3 palavras, inglês original)**: centro em (49,9; 58,3–58,6) %, caixa ≈ 42 px (52 com descendente), largura de 343 a 480 px, mesma tipografia com contorno. Troca seca.

| Entra (s) | Sai (s) | Texto exato | Entra (s) | Sai (s) | Texto exato |
|---|---|---|---|---|---|
| 0,00 | 0,45 | hooks and *(teaser)* | 10,00 | 10,80 | I tested 30 |
| 0,45 | 1,05 | How to make a | 10,80 | 11,40 | hooks and |
| 1,05 | 1,65 | good hook. | 11,40 | 11,85 | these are the |
| 1,65 | 2,15 | This is the | 11,85 | 12,55 | 3 things that |
| 2,15 | 2,55 | best way to | 12,55 | 13,00 | make a hook |
| 2,55 | 3,00 | make a good | 13,00 | 13,85 | impossible to |
| 3,00 | 3,35 | hook. | 13,85 | 14,65 | scroll past. *(atravessa o corte)* |
| 3,35 | 3,95 | This is the | 14,65 | 14,70 | *(vazio)* |
| 3,95 | 4,35 | best way to | 14,70 | 15,30 | There's one |
| 4,35 | 4,80 | make a hook | 15,30 | 15,75 | thing you can |
| 4,80 | 5,40 | people never | 15,75 | 16,15 | do in the |
| 5,40 | 6,45 | scroll past. *(maior permanência: 1,05 s)* | 16,15 | 16,55 | next 2 |
| 6,45 | 6,55 | *(vazio)* | 16,55 | 17,15 | seconds to |
| 6,55 | 7,00 | These are the | 17,15 | 17,50 | make better |
| 7,00 | 7,70 | 3 best ways | 17,50 | 18,55 | hooks, and |
| 7,70 | 8,15 | to make a | 18,55 | 18,70 | that's |
| 8,15 | 8,50 | hook people | 18,70 | 19,20 | following the |
| 8,50 | 9,15 | never scroll | 19,20 | 19,75 | best marketer |
| 9,15 | 9,85 | past. | 19,75 | 20,35 | in the world. |
| 9,85 | 10,00 | *(vazio)* | | | |

**Regras que saem das tabelas:**
1. **Três camadas de leitura fixas na mesma coluna central:** o que é (rótulo, y ≈ 23–25 %) → quanto rende (contador, y ≈ 30 %) → o que se fala (legenda, y ≈ 58 %). O olho desce numa linha vertical só.
2. **O rótulo é escrito como anotação** ("adding bold claim", "bold claim + payoff"), em caixa-baixa e com sinais de "+": parece fórmula de caderno, não título de marketing.
3. **O contador não é um número digitado:** é o selo de views do próprio Instagram (olho + número) sobre um **recorte de miniatura de Reel**, e a miniatura é diferente a cada nível. Isso dá cara de "print real".
4. **A legenda nunca passa de 3 palavras nem de ≈ 16 caracteres** e troca a cada 0,15–1,05 s (média 0,56 s).

## 4. Linha do tempo shot a shot

6 jump cuts (o detector automático só pegou o de 0,45 s, porque o fundo é o mesmo). **Os takes ficam mais longos a cada camada** (escada: 1,20 → 1,70 → 3,10 → 3,40 → 4,75 → 5,75 s), porque cada frase ganha palavras.

| # | Início–fim (s) | Duração | O que se vê | Texto | Movimento | Transição de saída | Som |
|---|---|---|---|---|---|---|---|
| 0 | 0,00–0,45 | 0,45 | **Teaser:** trecho do take 4 (camada "credibility…", 1M); o criador gesticula com as mãos | rótulo da camada 4 + 👁 1M + "hooks and" | gesto | jump cut seco | **silêncio** |
| 1 | 0,45–1,65 | 1,20 | Plano médio-curto: o criador numa poltrona bordô; parede de concreto, ripas de madeira, cortina escura, árvore com pisca-pisca quente à esquerda | Basic value hook · 👁 100 | câmera fixa; mãos com um objeto pequeno preto em cada uma (provável microfone sem fio) `[VERIFICAR]` | jump cut | voz entra em 0,51 |
| 2 | 1,65–3,35 | 1,70 | Mesmo enquadramento, outra pose | adding bold claim · 👁 1,003 | fixa | jump cut | micro-silêncio ≈ 100 ms no corte |
| 3 | 3,35–6,45 | 3,10 | idem | bold claim + payoff · 👁 10.2K | fixa | jump cut | pausa de 0,68 s entre as frases (5,80–6,48) |
| 4 | 6,45–9,85 | 3,40 | idem, enquadramento levemente mais fechado `[VERIFICAR]` | numbered claim + payoff · 👁 108K | fixa | jump cut | — |
| 5 | 9,85–14,60 | 4,75 | idem | credibility + numbered claim + payoff · 👁 1M | fixa | jump cut | — |
| 6 | 14,60–20,35 | 5,75 | idem; em 18,70 entra o **cartão do perfil** no topo; em 18,9–19,6 o criador **aponta para cima**, para o cartão | turns you into a follower 🫡 · 👁 10.2M | gesto de apontar | fim (loop) | voz até 19,86 |

## 5. O gancho (0–3 s) a cada 100 ms

![Gancho de 0 a 3 s do V15, a cada 100 ms](../../assets/referencias-videos/V15/V15-gancho.jpg)

| Fatia (s) | O que acontece |
|---|---|
| 0,0–0,1 | **Teaser mudo:** o quadro já mostra a fórmula completa ("credibility + numbered claim + payoff") e 👁 1M. É a promessa do fim colocada no frame 0. |
| 0,1–0,2 | Igual; as mãos se mexem (é vídeo, não foto). |
| 0,2–0,3 | Igual. |
| 0,3–0,4 | Igual. |
| 0,4–0,5 | **Jump cut (0,45):** "Basic value hook" + 👁 100 + "How to make a". O número cai de 1M para 100, e o espectador sente a distância. |
| 0,5–0,6 | Voz entra (0,51): "Como…". |
| 0,6–0,7 | "…criar…". |
| 0,7–0,8 | Segura. |
| 0,8–0,9 | "…um bom…". |
| 0,9–1,0 | Segura. |
| 1,0–1,1 | Legenda → "good hook." (1,05). |
| 1,1–1,2 | "gancho?" (1,18). |
| 1,2–1,3 | Segura (a pergunta paira). |
| 1,3–1,4 | Segura. |
| 1,4–1,5 | Segura. |
| 1,5–1,6 | Segura. |
| 1,6–1,7 | **Jump cut (1,65):** "adding bold claim" + 👁 **1,003** + "This is the". Primeira recompensa: o número multiplicou por 10. |
| 1,7–1,8 | Voz: "Essa…" (1,76). |
| 1,8–1,9 | "…é a…". |
| 1,9–2,0 | "…melhor…". |
| 2,0–2,1 | Segura. |
| 2,1–2,2 | Legenda → "best way to" (2,15). |
| 2,2–2,3 | "…forma…". |
| 2,3–2,4 | Segura. |
| 2,4–2,5 | Segura. |
| 2,5–2,6 | Legenda → "make a good" (2,55). |
| 2,6–2,7 | "…de criar…". |
| 2,7–2,8 | Segura. |
| 2,8–2,9 | "…um bom…". |
| 2,9–3,0 | Legenda → "hook." (3,00). |

**O que para o polegar:** (1) o frame 0 já contém **a fórmula e o número grande** (1M), uma promessa legível em 0,0 s; (2) o tombo para "100" em 0,45 s cria uma **escada a subir** ("como sai de 100 para 1M?"); (3) a primeira multiplicação (×10) chega em **1,65 s**, dentro dos 3 s; (4) é rosto em plano médio-curto, falando direto e sem enrolação.
**Tempo até a 1ª palavra:** 0,51 s · **até o 1º texto:** 0,00 s (rótulo + contador + legenda do teaser). Eventos visuais em 0–3 s: 12 (teaser, 2 cortes, 2 rótulos, 2 contadores, 5 legendas; trocas simultâneas contadas separadamente) = 4/s. Momentos de mudança: 5 (0,45 · 1,05 · 1,65 · 2,15 · 2,55) ≈ 1,7/s. O V15 compensa a baixa densidade com a **escada numérica**.

## 6. Design

### 6.1 Paleta medida

Medição automática nos 407 frames: luma média 87,5, saturação média 0,278 (baixa), 3,9 % dos pixels em acento quente.

| Hex | Papel | % aprox. |
|---|---|---|
| #7D6557 · #9C8272 | parede de concreto quente (fundo principal) | 21,5 + 17,9 |
| #1B171E · #14131D | azul-marinho quase preto da camisa listrada, cortina | 20,1 |
| #352A29 · #56423C | sombras quentes, poltrona | 17,9 + 12,3 |
| #C0AB97 | faixas creme da camisa, luz da parede | 10,3 |
| #3D1E22 | poltrona bordô | — |
| #A2703A | ripas de madeira (direita) | — |
| #586039 | árvore com pisca-pisca (esquerda) | — |
| #673D37 | pele em sombra | — |
| #8D5844 · #A16E4B · #A9804D | acentos quentes (madeira, luzes) | 3,9 |

Cores gráficas:

| Hex | Onde | Papel |
|---|---|---|
| #FCFAFA (≈ #FFFFFF) | rótulo, contador, legenda | texto único |
| #000000 (contorno 4–5 px) + sombra curta | todo texto | legibilidade sobre qualquer fundo |
| miniaturas: cinza-escuro → marrom → azul-marinho → azul-escuro → verde-folhagem #484727 → teclado de notebook | atrás do contador | **a única variação de cor gráfica do vídeo**: muda a cada nível, como recompensa |
| #101015 + branco + selo azul do Instagram | cartão do perfil | prova (UI real) |
| amarelo do emoji 🫡 | fim do rótulo 5 | único acento saturado |

**Lógica de cor:** **a cor vem 100 % do cenário real** (concreto quente, madeira, bordô, marinho, luzinhas quentes). As sobreposições são **neutras** (branco com contorno preto) para não competir com o rosto e para parecer "interface". A única cor gráfica que muda é a da miniatura do contador, um detalhe sutil de "evolução". Contraste: o branco #FCFAFA sobre a parede #79695A dá 5,1:1 mesmo sem contorno, e o contorno preto garante leitura sobre a faixa creme da camisa.

### 6.2 Tipografia

| Estilo | Classe e fonte provável `[VERIFICAR]` | Peso · caixa · tracking | Tamanho (px @1080×1920) | Cor | Efeitos | Papel |
|---|---|---|---|---|---|---|
| **Rótulo da camada** | geométrica (Montserrat ExtraBold / Poppins Bold) | Bold–ExtraBold · caixa-baixa (só "Basic" capitalizado) · tracking 0 | altura de caixa 42 (≈ 60 px de corpo); 1 ou 2 linhas; largura 448–738 | #FCFAFA | contorno preto ≈ 4–5 px + sombra curta | nome da camada, como anotação com "+" |
| **Contador** | mesma família | Bold · algarismos com separador americano (1,003 · 10.2K · 108K · 1M · 10.2M) | dígitos 27 de altura (≈ 38 px de corpo) | branco | ícone de olho à esquerda; miniatura de vídeo atrás (≈ 204×86 px) | métrica de resultado |
| **Legenda** | mesma família | Bold–ExtraBold · caixa mista com pontuação final ("hook.", "past.") | altura de caixa 42 (≈ 60 px de corpo); 1 linha; 343–480 px | #FCFAFA | contorno preto ≈ 4–5 px | fala, 1–3 palavras |
| **Emoji** | Apple Color Emoji | — | ≈ 60 px | cores do emoji | **cortado ao meio na vertical** (falha do editor) | tom de humor |
| **Cartão de perfil** | SF Pro (UI do Instagram) | — | @ ≈ 36 px; contadores ≈ 22 px | branco sobre #101015 | nenhum | prova |

**Regra tipográfica:** **uma família, um peso, uma cor, um contorno** em todas as camadas de texto. A hierarquia vem da **posição** (topo = conceito, meio = métrica, peito = fala), não do tamanho: rótulo e legenda têm a mesma altura de caixa (42 px).

### 6.3 Layout e grid

- **Coluna central única** (todos os textos centrados em x ≈ 50 %).
- **Zonas (y):** cartão de perfil 5–21 % (só no fim) · rótulo 20–26 % (base fixa em y ≈ 494–504 px; quando tem 2 linhas, cresce para cima) · contador 27,5–32 % (logo acima do cabelo) · **cabeça 30–48 %** · legenda 57–60 % (no peito, sobre a faixa creme da camisa).
- **O rótulo e o contador ficam "em cima da cabeça", como um balão de pensamento ou placar.** A legenda fica no peito: a leitura vai de cima para baixo e passa pelo rosto.
- **Zonas seguras:** rótulo (y 386–504) e legenda (y 1090–1160) ficam dentro. O cartão de perfil (y 98–398) invade a zona do topo (0–250 px). Nós não copiamos isso.
- **Margens:** o texto mais largo (738 px) deixa 171 px de cada lado.

### 6.4 Elementos gráficos

| # | Elemento | Spec medida | Tempos |
|---|---|---|---|
| E1 | Rótulo da camada | texto branco com contorno, 1–2 linhas, centrado, base em y ≈ 500 px | troca em 0,45 · 1,65 · 3,35 · 6,45 · 9,85 · 14,60 |
| E2 | **Contador de views "de grade"** | ícone de olho + número branco sobre um **recorte de miniatura de Reel** (≈ 204×86 px, cantos retos), igual ao selo de views da grade de perfil do Instagram; miniatura diferente por nível | idem |
| E3 | Legenda de 1–3 palavras | texto branco com contorno, centrado em y ≈ 1120 px | 36 trocas |
| E4 | Cartão de perfil (print) | cabeçalho de perfil do Instagram: avatar, @ com selo, nome, posts/seguidores/seguindo, bio; ≈ 620×300 px; sem moldura | 18,70–20,35 |
| E5 | Emoji 🫡 | depois de "a follower", cortado ao meio | 14,60–20,35 |

### 6.5 Fundo, luz, textura e profundidade

- **Cenário real** de sala/escritório à noite: parede de concreto quente, ripas de madeira, cortina escura, **árvore com pisca-pisca quente desfocada** (bokeh à esquerda), spots de teto acesos, poltrona bordô de espaldar alto que emoldura o corpo.
- **Luz:** frontal suave (rosto bem exposto, sombras leves), luzes práticas quentes no fundo. Profundidade de campo média (fundo levemente suave).
- **Figurino:** camisa de rúgbi listrada azul-marinho e creme. As listras horizontais dão textura e fazem a faixa creme servir de "fundo" para a legenda no peito.
- **Camadas:** cenário → pessoa → textos (nada atrás da pessoa, nenhum grafismo de profundidade). É um vídeo **plano** de propósito: parece gravado no celular e editado rápido.

## 7. Movimento (medido)

### 7.1 Ritmo

| Métrica | Valor |
|---|---|
| Duração | 20,35 s |
| Cortes | 6 jump cuts (0,45 · 1,65 · 3,35 · 6,45 · 9,85 · 14,60) → **17,7/min** (o detector automático só achou 1: o fundo não muda) |
| Duração dos takes | 0,45 · 1,20 · 1,70 · 3,10 · 3,40 · 4,75 · 5,75 s (média 2,91 s; **cada take é mais longo que o anterior**) |
| % do tempo em movimento | 32,5 % (só gestos) |
| Maior trecho sem novidade | **1,05 s** (5,40–6,45: "scroll past." na pausa entre frases) |
| Itens de texto | 51 (2,5/s) |
| Eventos visuais (contados separadamente) | 58 → 2,85/s · momentos de mudança ≈ 40 → 2,0/s |
| Legenda | 36 blocos; permanência média de 0,56 s (0,15–1,05 s) |
| Palavras por segundo (dublagem) | 3,98 |
| 1ª palavra · 1º texto | 0,51 s · 0,00 s |

### 7.2 Transições

| Tempo (s) | Tipo | Mecânica frame a frame (50 ms) | Duração |
|---|---|---|---|
| 0,45 | Jump cut (teaser → take 1) | f(0,40): take 4 com rótulo 4 / f(0,45): take 1 com rótulo 0; rótulo, contador e legenda trocam no mesmo frame do corte | 0 ms |
| 1,65 · 3,35 | Jump cut entre takes | troca do take + rótulo + contador no mesmo frame; a legenda já vem com o 1º bloco da frase nova | 0 ms |
| 6,45 · 9,85 · 14,60 | Jump cut + **respiro de legenda** | rótulo e contador trocam no corte; a legenda fica **vazia por 2–3 frames** (100–150 ms) antes do 1º bloco | 0 ms + 100–150 ms vazio |
| 18,70 | Entrada seca do cartão de perfil | aparece inteiro num frame, sem animação | 0 ms |

![Jump cuts: frame antes e depois de cada corte](../../assets/referencias-videos/V15/V15-transicoes.jpg)

![Os 6 níveis do contador: miniatura diferente por nível](../../assets/referencias-videos/V15/V15-transicoes-2.jpg)

### 7.3 Animação de texto

**Nenhuma.** Rótulo, contador, legenda e cartão entram e saem por **troca seca (0 ms)**: nada de escala, blur, deslocamento ou quique. É uma escolha de estilo: o vídeo se apresenta como "nota de aula + print de tela", e o movimento fica por conta da **progressão do conteúdo** (o número subindo) e dos **gestos**. Para replicar, resista a animar: a secura é o charme.

### 7.4 Câmera e elementos

- Câmera fixa (celular ou câmera em tripé), plano médio-curto, rosto centrado. Entre os takes, o enquadramento varia levemente (≈ ±5 %), e o jump cut vira um mini punch-in natural `[VERIFICAR]`.
- Gestos: mãos à altura do peito, sempre em movimento (contando, abrindo); em 18,9–19,6 s ele **aponta para cima**, para o cartão de perfil que acabou de entrar. Pessoa e grafismo interagem.

### 7.5 Sincronia fala × texto × corte × som

- **1 camada = 1 take = 1 frase.** O corte acontece no fim de cada frase e o rótulo muda **no mesmo frame** do corte.
- Na dublagem PT, o rótulo chega entre 450 ms antes (3,35 vs 3,80) e 250 ms depois (9,85 vs 9,60) da frase, porque a sincronia original era com a voz em inglês. **Para nós: rótulo e corte no mesmo frame, e a 1ª palavra da frase em até 150 ms depois.**
- A legenda segue a fala bloco a bloco (originalmente em inglês). Os 3 "vazios" de 100–150 ms marcam a virada de camada.
- O cartão de perfil entra em "following the" (18,70) e o gesto de apontar vem logo depois (18,9): **o gráfico prova a frase na hora em que ela é dita.**

## 8. Som

- **Loudness:** −13,8 LUFS integrado, LRA de 1,6 LU (muito comprimido).
- **Silêncio inicial:** 0–0,51 s (o teaser é mudo, como no V07).
- **Micro-silêncios** de 50–150 ms em cada jump cut (faixas verticais escuras no espectrograma em ≈ 1,7 · 3,5 · 6,4 · 9,6 · 14,3 · 18,5 s).
- **Cama tonal:** uma linha contínua em ≈ 1,1 kHz com harmônicos, presente sob a voz (provável pad/música bem baixa, ou artefato da dublagem) `[VERIFICAR]`.
- **SFX:** nenhum audível nas trocas de camada `[VERIFICAR]`.
- **Voz:** dublagem por IA em PT, 3,98 palavras/s, energia crescente a cada camada (no original).
- **Para a OpenMind:** voz humana; proposta de **"escada sonora"**: um clique de UI a cada nível, subindo 2 semitons por nível [VALIDAR].

## 9. O que o vídeo ENSINA

A aula inteira é uma fórmula de gancho em camadas (RV-12 do [Livro de Regras Virais](../../04-motor-viral/06-livro-de-regras-virais.md)). Cada camada vira uma regra objetiva abaixo, no formato **RV-V15-n · regra · como aplicar · como checar**.

1. **RV-V15-1 · 00:00 · (mostrado) teaser mudo com a camada mais forte**
   - **Regra:** abra com 0,3–0,5 s do momento mais forte (a fórmula completa + o número maior), sem som, e corte para o começo da escada.
   - **Como aplicar:** copie 0,45 s do take da penúltima camada (com rótulo e contador) para o frame 0.
   - **Como checar:** o frame 0 tem a promessa legível (texto + número) e o frame de 0,5 s mostra o "nível 1"?
   - **Aplicação na OpenMind:** abrir com o nível 5 do medidor (§12) e cair para o nível 1. Vive em [Arquitetura de Retenção](../../04-motor-viral/04-arquitetura-de-retencao.md).
   - **Liga com:** RV-17 ⛔ (nunca um quadro vazio) · RV-11 ⛔ (entendido em 3 s).
2. **RV-V15-2 · 00:00–00:01 · "How to make a good hook." / "Como criar um bom gancho?" · camada 0 = valor básico**
   - **Regra:** a base do gancho é o **tema em forma de pergunta ou "como fazer"**. Sozinha, rende pouco (o vídeo dá 100 views).
   - **Como aplicar:** escreva a frase-tema em ≤ 6 palavras.
   - **Como checar:** a frase diz o assunto sem adjetivo?
   - **Aplicação na OpenMind:** "Como responder clientes no WhatsApp?" (exemplo do Livro, [VALIDAR] com a oferta real). Vive em [Banco de Ganchos](../../04-motor-viral/03-banco-de-ganchos.md).
   - **Liga com:** RV-12 (camada 1: tema ou pergunta).
3. **RV-V15-3 · 00:01–00:03 · "This is the best way to make a good hook." · camada 1 = afirmação ousada**
   - **Regra:** some um **superlativo/afirmação ousada** ("a melhor forma"). No vídeo, ×10 (1.003).
   - **Como aplicar:** "Esse é o melhor/o único/o mais rápido jeito de…".
   - **Como checar:** existe 1 palavra de afirmação forte (melhor, único, mais rápido, errado)?
   - **Aplicação na OpenMind:** "Esse é o melhor jeito de responder clientes no WhatsApp" [VALIDAR]. A afirmação precisa ser defensável. Vive em [Banco de Ganchos](../../04-motor-viral/03-banco-de-ganchos.md).
   - **Liga com:** RV-12 (camada 2: superlativo).
4. **RV-V15-4 · 00:03–00:06 · "…people never scroll past." · camada 2 = payoff (resultado desejado)**
   - **Regra:** some **o resultado que a pessoa quer**, na língua dela ("que ninguém pula"). No vídeo, ×10 (10,2 mil).
   - **Como aplicar:** termine a frase com "…que [resultado concreto]" ou "…sem [dor]".
   - **Como checar:** a frase responde "e daí?" com um resultado visível?
   - **Aplicação na OpenMind:** "…sem perder nenhum cliente" [VALIDAR]. Vive em [Template de Roteiro](../../05-roteiro-e-copy/01-template-de-roteiro.md).
   - **Liga com:** RV-12 (camada 3: resultado ou negação) · RV-15.
5. **RV-V15-5 · 00:06–00:09 · "These are the 3 best ways…" · camada 3 = número**
   - **Regra:** some **um número pequeno e contável** ("as 3 melhores formas"). Ele vira promessa de estrutura e de duração. No vídeo, ×10 (108 mil).
   - **Como aplicar:** use 3, 4 ou 5 e **entregue exatamente esse número**.
   - **Como checar:** número dito = número de itens entregues (RV-16 ⛔).
   - **Aplicação na OpenMind:** "As 3 formas de…" + entregar as 3. Vive em [Biblioteca de Formatos](../../04-motor-viral/02-biblioteca-de-formatos.md).
   - **Liga com:** RV-16 ⛔ · RV-20 ⛔.
6. **RV-V15-6 · 00:09–00:14 · "I tested 30 hooks and these are the 3 things that make a hook impossible to scroll past." · camada 4 = credibilidade**
   - **Regra:** some **prova de esforço/experiência** ("testei 30") e **intensifique o resultado** ("impossível de pular"). No vídeo, ×10 (1 mi).
   - **Como aplicar:** "Testei/analisei/atendi [N real]…" antes da promessa.
   - **Como checar:** o número da credibilidade é **real e registrado** (RV-27 ⛔). Sem dado, troque por outra camada (nunca invente).
   - **Aplicação na OpenMind:** "Analisamos [PREENCHER: nº real] conversas e…". Vive em [Funil Reel → Venda](../../10-vendas/01-funil-reel-para-venda.md).
   - **Liga com:** RV-12 (camada 5: prova) · RV-27 ⛔.
7. **RV-V15-7 · 00:14–00:20 · "There's one thing you can do in the next 2 seconds… following the best marketer in the world." · camada 5 = urgência + CTA de seguir disfarçado**
   - **Regra:** a última camada **corta o tempo** ("nos próximos 2 segundos") e transforma o CTA de seguir na última dica, com humor e autoconfiança. A prova (cartão do perfil) entra na hora da frase.
   - **Como aplicar:** "Tem uma coisa que você pode fazer em [tempo curto] para [resultado]: [ação de seguir/salvar]".
   - **Como checar:** o CTA tem benefício explícito e tempo curto? A prova visual entra em ≤ 200 ms da frase?
   - **Aplicação na OpenMind:** "…é seguir quem posta isso toda semana" + cartão do perfil oficial da OpenMind [VALIDAR: tom de autoelogio]. Vive em [CTAs no Funil](../../10-vendas/01-funil-reel-para-venda.md).
   - **Liga com:** RV-62 (CTA de seguir disfarçado de dica) · RV-60 ⛔.
8. **RV-V15-8 · (mostrado) o vídeo é a demonstração da própria regra (metalinguagem)**
   - **Regra:** ensine **mostrando o antes e o depois dentro do próprio vídeo**; o formato é o exemplo.
   - **Como aplicar:** grave a mesma ideia em N versões crescentes e deixe o público ver a evolução.
   - **Como checar:** dá para entender a lição só vendo, sem ouvir?
   - **Aplicação na OpenMind:** "a mesma resposta de atendimento em 5 versões" [VALIDAR]. Vive em [Método Criativo](../04-metodo-criativo.md).
   - **Liga com:** RV-25 (antes × depois).
9. **RV-V15-9 · (mostrado) escada numérica ×10 (100 → 1.003 → 10,2 mil → 108 mil → 1 mi → 10,2 mi)**
   - **Regra:** uma **métrica visível que cresce** a cada passo é recompensa e antecipação ("até onde vai?").
   - **Como aplicar:** um indicador fixo que sobe por nível. **Na OpenMind, sem número inventado:** medidor de níveis (1/6 → 6/6) ou métrica real [PREENCHER].
   - **Como checar:** o indicador muda em todo corte e nunca mostra número sem fonte.
   - **Aplicação na OpenMind:** medidor de 6 segmentos (§12). Vive em [Biblioteca de Elementos](../09-biblioteca-de-elementos.md).
   - **Liga com:** RV-27 ⛔ · RV-21 ⛔.
10. **RV-V15-10 · (mostrado) rótulo-âncora no topo que nomeia a camada**
    - **Regra:** um título curto e fixo diz **em que etapa estamos**; quem entra no meio entende.
    - **Como aplicar:** rótulo de 2–6 palavras no topo, troca só na mudança de etapa.
    - **Como checar:** quem começa a ver no segundo 10 entende o assunto?
    - **Aplicação na OpenMind:** rótulos "gancho básico" → "+ afirmação" → … Vive em [Texto Cinético](../../03-motion-system/02-texto-cinetico-e-legendas.md).
    - **Liga com:** RV-18 (título-âncora fixo enquanto o corpo muda).
11. **RV-V15-11 · (mostrado) cada versão é um take separado (jump cut como estrutura)**
    - **Regra:** em demonstrações de evolução, **o corte é a mudança de versão**; não esconda o corte.
    - **Como aplicar:** grave cada camada como take próprio, com o mesmo enquadramento, e corte seco.
    - **Como checar:** número de cortes = número de versões.
    - **Aplicação na OpenMind:** captação em 6 takes (§12.4). Vive em [DNA de Movimento](../02-dna-de-movimento.md).
    - **Liga com:** RV-24 (alterne modelos de edição).
12. **RV-V15-12 · (mostrado) legenda de 1–3 palavras no peito**
    - **Regra:** legenda curta (≤ 16 caracteres), centrada em y ≈ 58 %, trocando a cada ≈ 0,55 s.
    - **Como aplicar:** quebre por unidade de sentido ("best way to" / "make a good" / "hook.").
    - **Como checar:** nenhum bloco tem mais de 3 palavras; nenhum fica mais de 1,1 s.
    - **Aplicação na OpenMind:** legendas Inter Tight Bold com contorno (§12.4). Vive em [Texto Cinético](../../03-motion-system/02-texto-cinetico-e-legendas.md).
    - **Liga com:** RV-31 ⛔ (entende-se sem som) · RV-23.
13. **RV-V15-13 · 00:18 · (mostrado) prova de autoridade por UI real no momento do claim**
    - **Regra:** quando a fala reivindica autoridade, mostre **a prova em UI real** (perfil, painel) naquele instante.
    - **Como aplicar:** print do cabeçalho do perfil (avatar, @, seguidores reais) entrando na palavra-chave.
    - **Como checar:** o print é real, atual e legível no celular?
    - **Aplicação na OpenMind:** print do perfil oficial [PREENCHER: dados reais]. Vive em [Funil Reel → Venda](../../10-vendas/01-funil-reel-para-venda.md).
    - **Liga com:** RV-27 ⛔ · RV-52 ⛔ (só a nossa marca).
14. **RV-V15-14 · 00:19 · (mostrado) gesto que aponta para o grafismo**
    - **Regra:** a pessoa **interage com o elemento gráfico** (aponta, olha, toca), e pessoa e overlay viram uma cena só.
    - **Como aplicar:** combine na captação: "em 'seguir', aponte para cima e para a esquerda".
    - **Como checar:** o gesto acontece até 300 ms depois da entrada do elemento.
    - **Aplicação na OpenMind:** apontar para o cartão de perfil ou para o medidor. Vive em [Método Criativo](../04-metodo-criativo.md).
    - **Liga com:** RV-26.
15. **RV-V15-15 · (mostrado) vídeo curto: 20 s para uma lição completa**
    - **Regra:** a duração é o mínimo que entrega a promessa; aqui, 6 camadas em 20 s.
    - **Como aplicar:** corte tudo que não for camada.
    - **Como checar:** existe alguma frase que não acrescenta camada? Corte.
    - **Aplicação na OpenMind:** moldes de 18–22 s para aulas de fórmula. Vive em [Algoritmo do Instagram](../../04-motor-viral/05-algoritmo-instagram.md).
    - **Liga com:** RV-70 ⛔.
16. **RV-V15-16 · (mostrado) a legenda do post resume a fórmula ("Bom gancho = adicionando camadas…")**
    - **Regra:** a legenda do post repete a tese em forma de equação, com a palavra-chave do tema.
    - **Como aplicar:** "[Tema] = [fórmula]" na 1ª linha da legenda.
    - **Como checar:** a palavra-chave aparece na fala, na tela e na legenda (3 lugares).
    - **Aplicação na OpenMind:** "Resposta boa = [camadas]…" [VALIDAR]. Vive em [Calendário e Publicação](../../09-distribuicao/01-calendario-editorial.md).
    - **Liga com:** RV-72 (palavra-chave em 3 lugares).

## 10. Por que funciona (análise viral)

1. **Promessa de fórmula + prova numérica:** o público ganha uma receita aplicável hoje (salvamento: 66,3 mil = 74 % das curtidas) e quer mostrá-la a alguém (21,1 mil envios).
2. **Escada de recompensa:** a cada 1,2–5,8 s o número multiplica por 10, um "level up" que segura até o fim. O espectador quer ver o último nível.
3. **Clareza total:** uma coluna, um estilo de texto, frases que repetem a anterior com uma coisa a mais. A carga cognitiva é mínima: a pessoa só precisa notar **a diferença**.
4. **Final-piada:** a última camada é o próprio criador ("o melhor marqueteiro do mundo"). O humor gera simpatia e o CTA de seguir chega como recompensa, não como pedido.
5. **Autenticidade de bastidor:** takes simples, sala real e prints de UI parecem conhecimento de quem faz, não peça de agência.

### 10.1 Por que parece feito por humano (anti-cara-de-IA)

| # | Sinal | Onde (s) | Por que lê como humano |
|---|---|---|---|
| H1 | Takes reais com jump cuts e poses diferentes (as mãos "pulam") | todos os cortes | ninguém esconde que regravou; a imperfeição é estrutura |
| H2 | Gestos naturais, contando e apontando | todo o vídeo | corpo vivo, não avatar |
| H3 | Contador feito com **recortes de miniaturas reais** da grade do Instagram (cada nível com outra imagem) | 0,45–20,35 | artefato real de plataforma; uma IA desenharia um odômetro genérico |
| H4 | **Emoji cortado ao meio** no rótulo final | 14,60–20,35 | falha de editor que ninguém corrigiu, típica de pessoa |
| H5 | Rótulos em caixa-baixa, com "+", como anotação de caderno | topo | voz de criador, não de marca |
| H6 | Cenário doméstico real (árvore com pisca-pisca, poltrona, concreto) | fundo | vida real, época do ano |
| H7 | Print do perfil real, sem moldura nem animação | 18,70 | colado às pressas, honesto |
| H8 | Legenda em bloco vazio por 2–3 frames na virada | 6,45 · 9,85 · 14,60 | ritmo manual de corte |

**Erros que uma IA cometeria ao imitar o V15:**
1. Animar o contador com rolagem de odômetro neon e "partículas" (o original é seco).
2. **Inventar números de views/resultados** para a OpenMind e apresentá-los como reais (proibido: RV-27 ⛔).
3. Gravar um take único e simular as versões com legendas, ou usar avatar ou voz sintética.
4. Legenda de karaokê colorido com 6–8 palavras por bloco.
5. Rótulos em Title Case de marketing ("The Ultimate Hook Formula™").
6. Centralizar com perfeição e "limpar" tudo: sem gesto, sem jump cut, sem print.
7. Fundo de estúdio genérico ou fundo gerado.

## 11. Especificação técnica de replicação (como foi feito)

**Canvas e base:** 1080×1920, 30 fps `[VERIFICAR]`, 20,35 s. Captação provavelmente com celular em tripé, plano médio-curto, luz frontal suave; edição de corte simples (classe CapCut/Premiere: legendas automáticas, texto com contorno) `[VERIFICAR]`.

**Camadas (de baixo para cima):** 1) take do talking head; 2) miniatura de Reel recortada (≈ 204×86 px, centro (545; 571)); 3) ícone de olho + número; 4) rótulo; 5) legenda; 6) cartão de perfil (só no fim).

| Beat (s) | Take | Rótulo (texto · px · pos.) | Contador | Legenda | Entrada/saída |
|---|---|---|---|---|---|
| 0,00–0,45 | trecho do take 5 | "credibility + numbered / claim + payoff" · 2 linhas · base y 502 | 👁 1M sobre miniatura verde | "hooks and" | seco |
| 0,45–1,65 | take 1 | "Basic value hook" · caixa 42 · (539; 472) | 👁 100 | 2 blocos | seco |
| 1,65–3,35 | take 2 | "adding bold claim" | 👁 1,003 | 4 blocos | seco |
| 3,35–6,45 | take 3 | "bold claim + payoff" · (540; 478) | 👁 10.2K | 5 blocos | seco |
| 6,45–9,85 | take 4 | "numbered claim / + payoff" | 👁 108K | vazio 100 ms + 6 blocos | seco |
| 9,85–14,60 | take 5 | "credibility + numbered / claim + payoff" · (538; 444) · 738×117 | 👁 1M | vazio 150 ms + 7 blocos | seco |
| 14,60–20,35 | take 6 | "turns you into / a follower 🫡" · (539; 441) | 👁 10.2M | vazio 50 ms + 11 blocos | seco; cartão de perfil a seco em 18,70 (x 318–939, y 98–398) |

**Texto:** família geométrica bold, ≈ 60 px de corpo (caixa 42), #FCFAFA, contorno externo preto de 4–5 px (no AE: Layer Styles → Stroke, Outside), sombra curta (0 2 4 px, 40 %). Contador: ≈ 38 px de corpo.

**Checklist "para ficar igual" (técnica):**
- [ ] 6 takes, um por camada, mesmo enquadramento; jump cut seco no fim de cada frase.
- [ ] Rótulo + contador trocam **no frame do corte**; legenda de 1–3 palavras troca a cada ≈ 0,55 s.
- [ ] Uma família, um estilo (branco + contorno preto), coluna central.
- [ ] Teaser mudo de 0,45 s com a camada mais forte no frame 0.
- [ ] Prova em UI real (cartão do perfil) entrando na frase do claim + gesto de apontar.
- [ ] Nenhuma animação de texto.

### 11.1 Efeitos de After Effects identificados

O V15 quase não usa efeito; o "efeito" é a montagem. Provavelmente foi editado num editor de corte (CapCut/Premiere) `[VERIFICAR]`. Abaixo, o equivalente no AE e em código.

| # | Efeito / técnica provável | Tempo (s) | Evidência visual | Parâmetros estimados | Como replicar em código (números) |
|---|---|---|---|---|---|
| AE1 | **Split Layer / edição por camadas** (jump cuts) | 0,45 · 1,65 · 3,35 · 6,45 · 9,85 · 14,60 | pose muda de um frame para o outro; fundo igual | cortes em frame exato, sem transição | sequência de takes: `frameIndex → take` por tabela; `img.src = take_k/frame_(i − início_k)` |
| AE2 | **Texto + Layer Styles: Stroke (Outside) + Drop Shadow** | todo texto | contorno preto uniforme de ≈ 4–5 px e sombra curta | Stroke 4,5 px #000; Drop Shadow distância 2, tamanho 4, 40 % | `-webkit-text-stroke: 9px #000; paint-order: stroke fill;` (o traço é centrado: 9 px ≈ 4,5 px para fora) + `text-shadow: 0 2px 4px rgba(0,0,0,.4)` |
| AE3 | **Legendas automáticas** (Transcribe/Captions) com quebra de 1–3 palavras | 0,45–20,35 | blocos curtos com pontuação | máx. 16 caracteres por bloco; 1 linha | array `[{t0,t1,txt}]` gerado da transcrição; quebra por ≤ 3 palavras/≤ 16 caracteres; troca por `t` |
| AE4 | **Precomp com máscara retangular** (miniatura recortada + selo de views) | contador | recorte retangular de uma miniatura diferente por nível, ícone de olho | máscara ≈ 204×86 px, feather 0 | `div` 204×86 com `background-image` (miniatura real) + `object-fit: cover` + ícone SVG de olho 28 px + texto 38 px |
| AE5 | **Hold keyframes** (Toggle Hold) no valor do contador | trocas | o número salta, sem rolagem | interpolação "hold" | `valor = tabela[nível(t)]` sem interpolação |
| AE6 | **Camada de imagem (print)** sem animação | 18,70 | cartão do perfil aparece inteiro | opacidade 100 % a seco | `display` por `t ≥ 18,70`; sem transição |
| AE7 | **Emoji como glifo dentro da caixa de texto, recortado pela bbox** (falha) | 14,60–20,35 | metade direita do 🫡 sumiu | — | **não reproduzir a falha**; na OpenMind, a estrela de 4 pontas inteira entra no lugar do emoji |
| AE8 | **Corte de áudio com micro-gap** | cortes | 50–150 ms de silêncio no espectrograma | — | concatenar trechos de voz com gap de 2–4 frames; fade de 10 ms em cada ponta para evitar estalos |

## 12. Versão OpenMind

> **Regra desta seção:** paleta própria por vídeo, com ponte para a OpenMind; Orbe fora; **nenhum número inventado**. No V15 o contador é ilustrativo. Na OpenMind ele vira um **medidor de níveis** (1/6 → 6/6), que não afirma resultado, ou mostra uma métrica real com fonte [PREENCHER].

### 12.1 Conceitos

1. **"Escada de camadas: responder clientes" (ideia principal, 20 s).** A mesma frase de gancho em 6 takes, cada um com uma camada a mais: "Como responder clientes no WhatsApp?" → "o melhor jeito…" → "…sem perder nenhuma venda" → "os 3 melhores jeitos…" → "analisamos [PREENCHER: nº real] conversas…" → "tem uma coisa que você pode fazer nos próximos 2 segundos…: seguir a OpenMind". O tema segue o exemplo do [Livro de Regras Virais](../../04-motor-viral/06-livro-de-regras-virais.md) [VALIDAR com a oferta real].
2. **"Camadas na tela, sem rosto" (variação sem porta-voz, 18 s).** Uma frase sendo editada ao vivo num documento (UI de editor de texto em papel): a cada camada, palavras são inseridas com cursor e o medidor sobe. Para quando não houver gravação. Paleta B (§12.5).
3. **"A escada ao contrário" (subtração, 20 s)** [VALIDAR]. Começa com o gancho de 6 camadas e tira uma por take; o medidor cai até "1/6" e o rótulo pergunta "ainda pararia?". O loop leva de volta ao topo. Paleta C (§12.5).

### 12.2 Roteiro em beats da ideia principal

| Camada | Tempo (s) | Rótulo (topo) | Medidor | Fala (PT-BR) [VALIDAR] | Palavra da camada (menta) |
|---|---|---|---|---|---|
| teaser | 0,00–0,45 | prova + número + resultado | 5/6 | *(mudo: trecho do take 5)* | — |
| 0 | 0,45–1,65 | gancho básico | 1/6 | "Como responder clientes no WhatsApp?" | — |
| 1 | 1,65–3,35 | + afirmação ousada | 2/6 | "Esse é o melhor jeito de responder clientes no WhatsApp." | melhor |
| 2 | 3,35–6,45 | afirmação + resultado | 3/6 | "Esse é o melhor jeito de responder clientes sem perder nenhuma venda." | nenhuma venda |
| 3 | 6,45–9,85 | número + resultado | 4/6 | "Esses são os 3 melhores jeitos de responder clientes sem perder nenhuma venda." | 3 |
| 4 | 9,85–14,60 | prova + número + resultado | 5/6 | "Analisamos [PREENCHER: nº real] conversas, e essas são as 3 coisas que fazem o cliente responder na hora." | [nº real] |
| 5 | 14,60–20,30 | vira seguidor ✦ | 6/6 (azul OpenMind + estrela) | "Tem uma coisa que você pode fazer nos próximos 2 segundos pra responder melhor: seguir a OpenMind." | seguir |

Sem número real para a camada 4: troque por experiência real ("Em [PREENCHER: tempo] atendendo [PREENCHER: nicho]…") ou pule a credibilidade e use urgência. **Nunca invente.**

### 12.3 Mapeamento de estilo: referência → OpenMind

| Referência (V15) | OpenMind (molde "Escada de Camadas", paleta "Grafite & Menta") | Token / spec |
|---|---|---|
| Cenário real quente (concreto, madeira, pisca-pisca) | escritório real da OpenMind à noite, parede escura texturizada, 2 práticos quentes | [PREENCHER: local] |
| Texto branco + contorno preto | branco + contorno grafite-tinta | #FFFFFF + stroke 9 px #0B0D10 (19,5:1) |
| Fonte geométrica bold (Montserrat-like) | Inter Tight Bold 64 px | caixa ≈ 46 px |
| Rótulo em caixa-baixa com "+" | idem, em PT; o "+" em menta | #5CF2B8 |
| Contador de views (👁 + número sobre miniatura) | **medidor de 6 segmentos** em pílula grafite | pílula #0B0D10 a 72 %; segmento aceso #5CF2B8 (11,7:1 sobre #1C1F24) |
| 10,2 mi (último nível) | segmento 6 + estrela de 4 pontas em azul OpenMind | om.glow #4F93F5 (5,4:1) · om.ice #A4CEFC (10,1:1) |
| Emoji 🫡 cortado | estrela de 4 pontas inteira | SVG 40 px |
| Legenda branca de 1–3 palavras | idem; a palavra nova da camada em menta | #5CF2B8 |
| Cartão do perfil do criador | print do **perfil oficial da OpenMind** com dados reais | [PREENCHER] |
| Zero animação | zero animação no texto; **só** o segmento novo pisca 2 frames | #FFFFFF → #5CF2B8 |
| Sem SFX | escada sonora: 1 clique por nível, +2 semitons por nível [VALIDAR] | −20 dB |
| Orbe | ausente | — |

### 12.4 🧠 Prompt técnico de produção (copiar e colar)

```text
=== PROMPT · MOLDE V15 → OPENMIND · "ESCADA DE CAMADAS" · TALKING HEAD EM 6 TAKES + UI DE NÍVEL · PALETA "GRAFITE & MENTA" ===
(Cole DEPOIS do OM-00 · Camada de Marca e do OM-06 · Camada Estilo Mestre. Este molde tem paleta própria por decisão do dono; specs de entrega, zonas seguras e tokens de mola do OM-00 continuam valendo.)

0. PAPEL E MISSÃO
Você é editor e diretor de Reels educativos. Produza um Reel 9:16 de 20,3 s em que a MESMA frase de gancho é regravada 6 vezes, cada uma com UMA camada a mais (valor → afirmação ousada → resultado → número → prova → vira seguidor). Um rótulo no topo nomeia a camada, um medidor de 6 segmentos sobe um nível a cada take e uma legenda de 1–3 palavras acompanha a fala. O vídeo É a demonstração da regra.
Estética: seca, honesta, "nota de aula + print de tela". A força está no roteiro e na escada, não em efeitos. NÃO anime texto (é o charme do molde). Zero cara de IA.

1. ENTRADAS OBRIGATÓRIAS (sem elas, PARE e pergunte)
1.1 Tema e frase-base aprovados no Gate 1: [PREENCHER] (exemplo do Livro: "Como responder clientes no WhatsApp?" [VALIDAR com a oferta real]).
1.2 As 6 frases finais, uma por camada (tabela §12.2), com a palavra da camada marcada.
1.3 Dado REAL para a camada de prova: [PREENCHER: número + fonte]. Sem dado, use experiência real ou pule a camada (nunca invente).
1.4 Porta-voz: [PREENCHER: nome e cargo]. Print atual do perfil oficial da OpenMind (avatar, @, contadores reais): [PREENCHER].
1.5 Trilha (opcional) licenciada: [PREENCHER], pad suave sem batida.

2. FORMATO E PIPELINE DE RENDER (DETERMINÍSTICO)
2.1 Entrega 1080×1920 (9:16), master 2160×3840, 30 fps constantes, 20,3 s = 609 frames (0–608).
2.2 Uma página HTML com window.SCENE = { duration: 20.3, frame: async (t) => {...} }. Estado = função pura de t. PROIBIDO Date.now(), performance.now(), Math.random(), CSS transitions/animations com relógio, <video>.currentTime.
2.3 Takes: converta cada take para JPG 30 fps (ffmpeg -i take_k.mov -vf fps=30,scale=2160:-2 -q:v 2 take_k_%05d.jpg). Tabela de montagem: teaser = take5[início_5 + 3,10 s … +3,55 s]; depois take1, take2, … take6, cada um cortado no fim da frase. Frame do canvas → (take, índice) por tabela.
2.4 Render: Playwright + Chromium já instalados (require('playwright'); chromium.launch() sem opções; NÃO reinstale). Viewport 1080×1920, deviceScaleFactor 2; para cada i: await page.evaluate(t => window.SCENE.frame(t), i/30) e screenshot PNG.
2.5 Encode: ffmpeg -framerate 30 -i f%05d.png -i mix.wav -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 320k -shortest om-r###_master_2160x3840.mp4 ; entrega: scale=1080:1920:flags=lanczos, mesmos parâmetros → om-r###_1080x1920.mp4.
2.6 Fontes: Inter Tight NÃO está instalada: baixe (07-producao/03-stack-e-setup.md) e carregue por @font-face; aguarde document.fonts.ready. Inter (instalada) para a palavra "força" do medidor.
2.7 Tempo estimado sem GPU: ≈ 0,5–1 s por frame ⇒ 5–10 min [VERIFICAR]. Avise no início.

3. CAPTAÇÃO
3.1 Set: escritório real da OpenMind à noite [PREENCHER]; parede escura texturizada (concreto, tijolo pintado de grafite ou ripado escuro); 2 luzes práticas quentes (2700 K) desfocadas no fundo; 1 elemento real da época ou do lugar [PREENCHER]; poltrona ou cadeira de espaldar alto escura emoldurando o corpo.
3.2 Câmera: celular ou câmera em tripé na altura dos olhos, 4K 30p, lente de 24–28 mm equivalentes no celular (ou 35 mm na câmera), foco travado no rosto, exposição travada. NÃO mexa no tripé entre os takes.
3.3 Enquadramento: plano médio-curto, rosto centrado, olhos em y ≈ 40 % (768 px), topo do cabelo em y ≈ 30 % (576 px): o medidor encosta no topo do cabelo, como no original.
3.4 Luz: chave frontal suave (janela ou softbox grande a 30°), rosto exposto sem estourar, fundo 1,5–2 stops abaixo.
3.5 Figurino: camisa com textura horizontal (listras largas grafite/off-white ou tricô grafite), sem logos.
3.6 Performance: 6 takes, um por camada. Energia crescente: take 1 neutro; take 3 confiante; take 5 sério e firme; take 6 com sorriso e, na palavra "seguir", **apontar para cima e para a esquerda** (onde o cartão do perfil vai entrar). Mãos sempre ativas à altura do peito (contar "3" com os dedos no take 4). Fale 3,8–4,0 palavras/s, sem pausas dentro da frase. Grave 3 versões de cada take.
3.7 Voz: humana, sem dublagem; lapela ou shotgun; nada de voz sintética.

4. DIREÇÃO DE ARTE · PALETA "GRAFITE & MENTA" [VALIDAR] (60/30/10 + texto + ponte)
4.1 60 % grafite: #1C1F24 (set, roupa) e #0B0D10 (pílula do medidor, contornos).
4.2 30 % neutros reais do set: concreto/madeira (#8A8178, #6B4E3A, aprox.), vindos da locação, sem tingir.
4.3 10 % menta #5CF2B8: segmentos acesos do medidor, o "+" dos rótulos, a palavra da camada na legenda.
4.4 Texto: #FFFFFF com contorno #0B0D10.
4.5 PONTE OPENMIND: nível 6 inteiro (os 6 segmentos) em om.glow #4F93F5 + estrela de 4 pontas (núcleo om.ice #A4CEFC, halo #4F93F5 a 40 %); cartão do perfil OFICIAL da OpenMind no fim. Nada de Orbe, anel, gradiente azul→roxo ou neon.
4.6 Contrastes: #FFFFFF/#1C1F24 16,5:1 · #5CF2B8/#1C1F24 11,7:1 · #4F93F5/#1C1F24 5,4:1 · #A4CEFC/#1C1F24 10,1:1 · #FFFFFF/#0B0D10 19,5:1.
4.7 Correção de cor dos takes: neutra e quente, igual nos 6 takes (mesma LUT), saturação −10 %.

5. TIPOGRAFIA (px @1080×1920)
5.1 Rótulo: Inter Tight Bold, 64 px de corpo (caixa ≈ 46 px), caixa-baixa, tracking 0, centrado em x 540, BASE FIXA em y 500 (com 2 linhas, cresce para cima; entrelinha 1,05), largura máx. 760 px. Cor #FFFFFF; "+" em #5CF2B8. Contorno: -webkit-text-stroke 9px #0B0D10; paint-order: stroke fill; text-shadow 0 2px 4px rgba(0,0,0,.4).
5.2 Legenda: Inter Tight Bold 64 px (caixa ≈ 46 px), caixa mista, 1 linha, ≤ 3 palavras e ≤ 16 caracteres, centrada em (540; 1120), mesmo contorno. A palavra da camada em #5CF2B8.
5.3 Medidor: pílula 300×76 px, centro (540; 575), border-radius 38 px, fundo rgba(11,13,16,.72), borda 1 px rgba(255,255,255,.12). À esquerda: "força" em Inter Medium 26 px #FFFFFF a 80 %. À direita: 6 segmentos 22×30 px, gap 6 px, raio 4 px; apagado rgba(255,255,255,.14); aceso #5CF2B8; no nível 6, todos em #4F93F5 + estrela 40 px colada à direita da pílula.
5.4 Cartão do perfil: print real 620×280 px, cantos 24 px, centrado em x 540, y 262–542.
5.5 PT-BR: acentos dentro do contorno; sem hífen; "OpenMind" sempre assim; sem emoji (a estrela substitui).

6. LINGUAGEM DE MOVIMENTO
6.1 Texto: troca SECA (0 ms) em rótulo, legenda e cartão. Sem escala, blur ou quique.
6.2 Única micro-animação: o segmento que acende no corte pisca 2 frames (#FFFFFF no frame do corte → #5CF2B8 no seguinte). No nível 6, os 6 segmentos viram #4F93F5 em cascata, 1 por frame (6 frames), e a estrela entra com escala 0,6 → 1,0 pela mola de UI (f = 2,3 Hz, ζ = 0,45) [VALIDAR].
6.3 Jump cut seco entre takes; rótulo e medidor trocam NO MESMO FRAME do corte. Nos cortes 6,45 · 9,85 · 14,60, a legenda fica vazia por 3 frames (100 ms) antes do 1º bloco.
6.4 Câmera: fixa. Opcional: punch-in digital de 1,06× nos takes 4 e 6 (corte de escala), para variar o enquadramento como no original.
6.5 Cartão do perfil (18,70): entra a seco; no MESMO frame, o rótulo some e o medidor desce para y 600 (colado sob o cartão).

7. LINHA DO TEMPO (20,3 s · 609 frames)
0,00–0,45 · Teaser mudo: take 5 (trecho de 0,45 s), rótulo "prova + número + resultado" (2 linhas), medidor 5/6, legenda "conversas e".
0,45 · Corte → take 1. Rótulo "gancho básico". Medidor 1/6. Legenda: "Como responder" (0,45) · "clientes no" (0,95) · "WhatsApp?" (1,30). Voz começa em 0,50.
1,65 · Corte → take 2. Rótulo "+ afirmação ousada". Medidor 2/6. Legenda: "Esse é o" · "melhor jeito" (menta em "melhor") · "de responder" · "clientes no" · "WhatsApp." (blocos de ≈ 0,35–0,45 s, sincronizados com a voz).
3,35 · Corte → take 3. "afirmação + resultado". 3/6. Legenda até "sem perder" · "nenhuma venda." (menta). Maior respiro permitido: ≤ 1,0 s no fim da frase.
6,45 · Corte → take 4 (punch-in 1,06×). "número + resultado" (2 linhas). 4/6. 3 frames sem legenda, depois "Esses são os" · "3 melhores" ("3" em menta) · "jeitos de" · …
9,85 · Corte → take 5. "prova + número + resultado" (2 linhas). 5/6. 3 frames vazios; "Analisamos" · "[nº real]" (menta) · "conversas e" · "essas são as" · "3 coisas que" · "fazem o cliente" · "responder" · "na hora."
14,60 · Corte → take 6 (punch-in 1,06×). Rótulo "vira seguidor" + estrela. Medidor 6/6 em cascata azul (14,60–14,80). 3 frames vazios; "Tem uma" · "coisa que você" · "pode fazer nos" · "próximos 2" · "segundos pra" · "responder" · "melhor:" · "seguir a" ("seguir" em menta) · "OpenMind."
18,70 · Cartão do perfil oficial entra a seco (y 262–542); o rótulo some; o medidor desce para y 600. 18,80–19,50: o porta-voz aponta para o cartão.
19,90–20,30 · Último bloco na tela; fim seco (loop para o teaser).

8. SOM
8.1 Voz −14 LUFS integrado, true peak −1 dBTP; cortes de voz com gap de 2–4 frames e fade de 10 ms em cada ponta.
8.2 Teaser 0–0,45 s em SILÊNCIO total.
8.3 Escada sonora [VALIDAR]: clique de UI curto (≤ 80 ms) a −20 dB em cada corte (1,65 · 3,35 · 6,45 · 9,85 · 14,60), nas notas C5, D5, E5, F#5, G#5; no nível 6, brilho cristalino de 300 ms a −18 dB.
8.4 Cartão (18,70): "pop" suave a −22 dB.
8.5 Pad opcional a −28 dB, sem batida.

9. LEGENDAS: a legenda de 1–3 palavras É a legenda. Gere também o .srt. Legenda do post: "[Tema] = camadas: …" com a palavra-chave do tema [PREENCHER].

10. ZONAS SEGURAS: texto fora de y < 250, y > 1500, x < 60, x > 940. O cartão do perfil começa em y 262 (não em 98, como no original).

11. PROCESSO E GATES
11.1 Gate 1: as 6 frases + palavra da camada + fonte do dado da camada 4. PARE.
11.2 Gate 2: 7 style frames 1080×1920 (teaser e camadas 0, 1, 2, 3, 4 e 5 com o cartão) usando frames reais dos takes, mais a prancha de paleta e contraste. PARE e espere aprovação.
11.3 Montagem: tabela de cortes com frame exato; preview 540×960 para conferir a sincronia legenda-voz (±2 frames).
11.4 Gate 3: Scorecard ≥ 85 + Padrão "nada simples" + checklist anti-IA + QC.

12. ENTREGÁVEIS
master 2160×3840 e 1080×1920 (H.264, yuv420p, +faststart, AAC 320 kbps); capa 1080×1920 (frame do nível 5, rótulo legível no recorte 3:4); .srt; legenda do post; ficha de produção; projeto (HTML, takes, tabela de cortes, script de render, mix.wav); relatório de QC.

13. QC · METAS NUMÉRICAS
Duração 19–21 s · 6 cortes (1 por camada) · rótulo e medidor mudam no frame exato do corte · 30–40 blocos de legenda, nenhum com > 3 palavras ou > 16 caracteres · maior trecho sem novidade ≤ 1,0 s · palavras/s 3,6–4,1 · 1ª palavra ≤ 0,55 s · teaser de 0,45 s mudo · rótulo legível no frame de 0,5 s · zero número sem fonte · zero texto fora das zonas seguras · loudness −14 LUFS ±1 · anti-repetição em relação aos 6 últimos posts.

14. PROIBIÇÕES
Números de views/resultados inventados; odômetro animado; neon; partículas; karaokê colorido; mais de 3 palavras por legenda; voz sintética ou avatar; take único fingindo versões; emoji; Orbe; texto do criador de referência (inglês, "best marketer in the world", @ dele, print dele); Date.now(), Math.random(), <video>.currentTime; reinstalar Playwright.
=== FIM DO PROMPT ===
```

### 12.5 Botões de variação

Dois vídeos deste molde têm de mudar **≥ 4 botões**, incluindo **paleta** e **tipo de medidor** (RV-43 ⛔).

| Botão | Opções |
|---|---|
| Paleta | Grafite & Menta · Papel & Carimbo · Placar LED · (nova pelo método 60/30/10) |
| Medidor | segmentos · carimbos empilhados · placar de dígitos · termômetro vertical · barra de bateria |
| Rótulo | anotação caixa-baixa · tira de papel serifada · letreiro de LED |
| Legenda | branca com contorno · tinta sobre tira de papel · branca sobre faixa escura |
| Set | escritório noturno · sala clara de janela · carro parado · bancada de trabalho |
| Layout | coluna central · **espelhado** (rótulo e medidor à esquerda, rosto à direita) · placar ocupando o topo |
| Nº de camadas | 5 · 6 · 7 |
| Camada final | seguir · salvar · comentar (só em vídeo de conversão, RV-61) |
| Ritmo | 20 s · 15 s (camadas 0 e 1 fundidas) |
| Som | escada de cliques · carimbos · buzina de placar |

**Combinação A · "Grafite & Menta" (padrão, §12.4):** 60 % #1C1F24 · 30 % neutros reais do set · 10 % #5CF2B8 · texto #FFFFFF com contorno #0B0D10 · ponte: nível 6 em om.glow #4F93F5 + estrela + cartão oficial. Inter Tight Bold. Escritório noturno, coluna central, 6 camadas, escada de cliques.

**Combinação B · "Papel & Carimbo" (conceito 2, sem rosto, ou rosto em sala clara):**
- Paleta: 60 % papel #F2EEE6 · 30 % kraft #D9CBB3 · 10 % vermelho-carimbo #C8102E (5,1:1 sobre o papel) · texto tinta #111111 (16,3:1; 11,8:1 sobre o kraft).
- Ponte: o carimbo final "SEGUIR" em om.royal #114BC2 (6,5:1) com a estrela de 4 pontas no selo.
- Tipografia: rótulo em Instrument Serif Italic 64 px tinta; carimbos em Inter Tight Black 44 px caixa-alta; legenda em Inter Tight Bold 60 px tinta sobre tira de papel (sem contorno, rotação ±1,5°).
- Medidor: carimbos empilhados à esquerda ("+ OUSADIA", "+ RESULTADO", "+ NÚMERO", "+ PROVA"). Cada carimbo bate com tremida de 2 frames (±6 px) e rotação −6° a +6° (seed).
- Layout: espelhado (carimbos à esquerda, rosto ou documento à direita). Som: carimbo + papel. Ritmo 18 s.

**Combinação C · "Placar LED" (conceito 3, a escada ao contrário):**
- Paleta: 60 % preto-placar #0B0B0C · 30 % painel #1E1E22 · 10 % âmbar-LED #FFB000 (10,7:1 sobre #0B0B0C; 9,1:1 sobre #1E1E22) · texto #F5F5F5 (18,0:1).
- Ponte: no nível 6 (ou no recomeço do loop), os dígitos viram om.glow #4F93F5 (6,4:1) e a estrela de 4 pontas acende como "troféu" do placar.
- Tipografia: rótulo em Anton 72 px caixa-alta âmbar com máscara de pontos de LED (radial-gradient de 6 px); medidor "CAMADA 3/6" em Anton 96 px; legenda em Inter Tight Bold 60 px #F5F5F5 sobre faixa #1E1E22.
- Layout: placar no topo, com 80 % da largura (x 108–972, y 270–520); rosto abaixo. Set escuro, recorte de luz fria. Som: tique de placar por nível e buzina curta no último [VALIDAR]. Ritmo 20 s.

## 13. Frames-chave

![Visão geral do V15](../../assets/referencias-videos/V15/V15-visao-geral.jpg)
*Visão geral (0–20 s): mesmo cenário o tempo todo; só rótulo, contador e legenda mudam. Note o teaser em 0,0 s com a camada "1M".*

![Gancho 0–3 s a cada 100 ms](../../assets/referencias-videos/V15/V15-gancho.jpg)
*0,0–3,0 s: teaser mudo (1M) → tombo para 100 em 0,45 s → 1.003 em 1,65 s.*

![0,20 s: teaser](../../assets/referencias-videos/V15/V15-kf-00.20s.jpg)
*0,20 s: o frame 0 já tem a fórmula completa e o 1M: promessa legível antes da 1ª palavra.*

![1,00 s: camada 0](../../assets/referencias-videos/V15/V15-kf-01.00s.jpg)
*1,00 s: "Basic value hook" · 👁 100. Coluna central: rótulo → contador → rosto → legenda.*

![2,50 s: camada 1](../../assets/referencias-videos/V15/V15-kf-02.50s.jpg)
*2,50 s: "adding bold claim" · 1.003. Outro take, outra pose (jump cut).*

![5,00 s: camada 2](../../assets/referencias-videos/V15/V15-kf-05.00s.jpg)
*5,00 s: "bold claim + payoff" · 10,2 mil. A legenda "people never" fica na faixa creme da camisa.*

![8,00 s: camada 3](../../assets/referencias-videos/V15/V15-kf-08.00s.jpg)
*8,00 s: "numbered claim + payoff" em 2 linhas (cresce para cima) · 108 mil.*

![12,00 s: camada 4](../../assets/referencias-videos/V15/V15-kf-12.00s.jpg)
*12,00 s: "credibility + numbered claim + payoff" · 1 mi sobre miniatura verde.*

![17,00 s: camada 5](../../assets/referencias-videos/V15/V15-kf-17.00s.jpg)
*17,00 s: "turns you into a follower" + emoji · 10,2 mi sobre miniatura de teclado.*

![19,30 s: cartão do perfil e gesto](../../assets/referencias-videos/V15/V15-kf-19.30s.jpg)
*19,30 s: o cartão do perfil entra no topo e o criador aponta para ele: a prova na hora do claim.*

![Jump cuts](../../assets/referencias-videos/V15/V15-transicoes.jpg)
*Pares antes/depois de cada corte (0,40/0,45 … 14,55/14,60): pose muda, rótulo e contador trocam no mesmo frame.*

![Os 6 contadores](../../assets/referencias-videos/V15/V15-transicoes-2.jpg)
*Contador em 1,0 · 2,5 · 5,0 · 8,0 · 12,0 · 17,0 s: a miniatura atrás do número muda a cada nível.*

![Zoom do rótulo e do contador](../../assets/referencias-videos/V15/V15-zoom-rotulo-contador.jpg)
*12,00 s: geométrica bold branca com contorno preto de ≈ 4–5 px; contador com olho sobre recorte de miniatura.*

![Zoom das legendas](../../assets/referencias-videos/V15/V15-zoom-legendas.jpg)
*12 blocos de legenda: sempre 1–3 palavras, centrados, mesmo estilo do rótulo.*

![Zoom do emoji cortado](../../assets/referencias-videos/V15/V15-zoom-emoji-cortado.jpg)
*17,00 s: o 🫡 aparece cortado ao meio, um sinal de edição humana (não copiar a falha; usar a estrela).*

## 14. O que NÃO copiar

- Rosto, voz, nome e @ do criador; o print do perfil dele e a marca citada na bio; a roupa com brasão; a sala dele.
- A frase-piada "the best marketer in the world" (autoelogio dele). Na OpenMind, o tom de autoconfiança precisa ser validado [VALIDAR].
- **Os números de views (100 → 10,2 mi):** são ilustrativos do criador. Nunca mostrar números sem fonte.
- O emoji cortado (falha) e o cartão invadindo a zona segura do topo.
- A dublagem por IA.

---
### ✅ Critério de pronto
- [x] Transcrição e textos conferidos frame a frame
- [x] Medidas (cores, tamanhos, tempos) registradas
- [ ] Prompt técnico OpenMind usado em 1 produção [PREENCHER: ID OM-R###]
- [ ] Aprendizados levados ao DNA (docs 01–09 do módulo 14)
