# 🎨 Sistema de Cores

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Ensinar a IA (e qualquer pessoa da equipe) a usar cor **no estilo medido das referências**: tela clara neutra, cor só onde algo acontece, um acento escolhido pelo assunto, mundos que mudam com a história. É a documentação de [`combos-de-cor.json`](combos-de-cor.json) (v3.0), a biblioteca que o motor e os prompts leem.
> **Depende de:** [Dossiês](README.md#os-16-dossies) (cor medida em todos os 16 vídeos) · [Brand Bible](../02-marca-visual/01-brand-bible.md) (tokens `om.*`) · [Decisão D-022](../00-comando/05-decisoes-e-changelog.md) · **Alimenta:** [DNA Visual](01-dna-visual.md) · [Anti-repetição](11-motor-anti-repeticao.md) · [Anti-cara-de-IA](12-anti-cara-de-ia.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · [Motor](../ferramentas/motor/README.md) · [Auditoria](../ferramentas/auditoria/README.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. A regra-mãe (nas palavras do dono)

> **"Fundo branco e cores conforme o que acontece."**

Na prática, isso vira três frases que a IA nunca esquece:
1. **A tela é neutra.** Clara na maior parte do tempo (gelo, branco, creme). Quando escurece, o escuro é **tingido pela história** e nunca é preto absoluto.
2. **A cor é um evento.** Ela aparece numa palavra, num objeto, num botão, numa luz, porque **algo aconteceu**: uma perda, uma venda, um clique, uma virada.
3. **Um acento por vídeo, escolhido pelo assunto.** Ele ocupa entre 0,3 % e 4,5 % da tela. Uma segunda cor (semântica) só entra quando o conteúdo pede: vermelho para perda, verde para ganho.

### 0.1 Por que a biblioteca antiga foi aposentada (D-022)
- A biblioteca de **28 paletas** "60/30/10" e os combos v1/v2 pintavam o fundo de cor e trocavam a paleta inteira a cada vídeo.
- As referências fazem o **contrário**: o fundo quase nunca tem cor, e a variedade vem do **mundo** (claro, escuro tingido, gradiente, palco) e do **assunto** (qual acento).
- O dono reprovou os combos antigos e pediu o estilo das referências.
- `paletas.json` foi retirado. As ferramentas de cálculo continuam em [`ferramentas/cores/paleta.py`](../ferramentas/cores/paleta.py): regra áurea, contraste e medição de cobertura.

---

## 1. Os 3 números de toda tela: TELA · TINTA · ACENTO

Medidos nos quadros de cada referência (máscara de cor a cada 0,25 s, sem a interface do Instagram):

| Vídeo | Tela (o que ocupa o fundo) | Tinta | Acento e % da tela | Momento cheio |
|---|---|---|---|---|
| **V11** | gelo `#ECEDED–#F3F3F3` (~80 % do tempo) + mundos curtos: perda `#280005`, navy `#020729–#060E32` | navy `#03061B` / branco | azul `#2157C3`: **média 4,5 %, mediana 3,2 %**; vermelho = perda; verde = venda | não |
| **V03** | escura `#0C0C0C` (a procura) → clara quente `#F3E3DE` com halo rosado (a resposta) | `#F2F2F2` / `#0E0908` | vermelho `#EE2D2D`: **2,6 %** | não |
| **V09** | `#FFFFFF` ↔ `#000000` (30/70 % do tempo) | `#0A0A0C` / `#FFFFFF` | verde `#41D352`: **mediana 0,3 %** | **reveal 15 %** (1×) |
| **V10** | clara lilás `#E6DDF1` com gradiente no canto · escura `#070412` · cinza `#959496` nos mergulhos | `#110F12` / `#F6EBFF` | violeta `#593CEC`: **mediana 0,37 %** | **violeta 90–95 %** nos 3 s finais (1×) |
| **V04A** | estúdio `#0F0F0F` com spot | `#F4F4F4` | lima `#DFFF12`: **1,2 %** | não |
| **V04B** | creme `#E9E1D5` ↔ navy `#101C2C` a cada batida | `#131418` / `#F4EDE2` | ouro `#C29B58` só na palavra final | não |
| **V06** | estúdio branco `#EEEEEE` | `#100F0F` | vermelho `#D1001C`: **1,95 %** | não |
| **V14** | papel `#F9F9F9` (66 %) | `#0E0D0E` | azul `#2C62ED`: **0–4,6 %**, só nos momentos "do sistema"; caneta vermelha ≤ 1,5 % | não |
| **V16** | parede quente `#DEBB9C` + jaqueta `#1C1715` | creme `#FFF6E9` | vermelho-sangue `#920D04`: **3,07 %**, pico 12,7 % no clímax | caixa de payoff (1×) |
| **V07** | escuro quente `#0C0B0C` + papel | `#FCF9F6` | amarelo `#F9E40C`: **1,84 %**, pico 10,75 % na palavra do clímax | não |
| **V13** | escritório neutro `#938C87` | preto em caixa branca | **um semântico por vez**: verde = regra, vermelho = negação, amarelo = dinheiro/tempo | não |
| **Perfil antigo (anti-ref.)** | azul cheio | branco | **o mesmo azul em 83–88 % da tela** | sempre (= nunca significa nada) |

**Leitura:** em todos os vídeos que funcionam, o acento é **raro**, ocupando 0,3–4,5 % da tela na média. Ele só fica grande num momento: o clímax ou o reveal. No perfil antigo, ele é o fundo.

---

## 2. As 12 leis de cor (consolidadas dos 16 vídeos)

| # | Lei | Número |
|---|---|---|
| C-01 | **Tela neutra + tinta + 1 acento**, escolhido pelo **assunto** | nada de fundo colorido "de designer" |
| C-02 | **O acento ocupa pouco** | 0,3–4,5 % da tela na média; até ~10–23 % só quando ele **é** a interface (pílula, cartão do produto) |
| C-03 | **No máximo 1 momento cheio por vídeo**, e ele é o reveal da solução ou da marca | V09 15 %; V10 90–95 %; V16 12,7 % |
| C-04 | **No máximo 2 cores vivas por quadro**: o acento + 1 semântica pequena | a cor de conteúdo (emoji, foto, print) não conta |
| C-05 | **A cor segue a história** | dor = escuro tingido; explicação/solução = claro; ganho = verde; alerta = vermelho; CTA = acento; reveal = cheio |
| C-06 | **Tela clara na maior parte do tempo** | ≥ 50 % (M3 e M6 podem inverter, com ≥ 2 respiros claros) |
| C-07 | **O escuro puxa para o matiz da cena** | perda `#0C0000`/`rgb(17,5,8)`; sistema `#071533`/`rgb(6,9,22)`; violeta `#070412` |
| C-08 | **O branco pode ser neutro; o preto nunca é 0** | preto puro ≤ 0,5 % da tela (G2 da auditoria) |
| C-09 | **Luz em vez de mais cor** | halo, glow, feixe ou anel do acento a 10–35 %, nunca mais área pintada |
| C-10 | **Semântica fixa** | vermelho = perda, erro, demora, alerta · verde = ganho, venda, confirmado · azul = produto, interface, clique · amarelo = marca-texto ou objeto, nunca texto no branco |
| C-11 | **A forma carrega o sentido quando a cor está fixa** | V16: ✓, ✗, risco e coração no mesmo vermelho |
| C-12 | **O pico de cor é o clímax** | a palavra que muda tudo recebe o acento em tamanho grande, uma vez |

---

## 3. Os 8 acentos: qual cor para qual assunto

| Acento | Preenchimento | Texto no claro | No escuro | Claro (luz) | Escuro tingido | Assuntos | Medido em |
|---|---|---|---|---|---|---|---|
| **Azul OpenMind** | `#3178E6` | `#114BC2` | `#4F93F5` | `#A4CEFC` | `#071533` | produto, IA, solução, clique, tecnologia, confiança, "como funciona" | V11 `#2157C3` |
| **Vermelho Dor** | `#E00011` | `#C8102E` | `#EE2D2D` | `#F2B8AD` | `#0C0000` | dor, perda, concorrente, erro, urgência, "pare de" | V11 `#DB0A24`, V03 |
| **Verde Venda** | `#25D366` | `#0B8A3C` | `#41D352` | `#CDF3D9` | `#050806` | venda, fechar, dinheiro, confirmado, mensagem respondida | V11, V09 |
| **Violeta Marca** | `#593CEC` | `#593CEC` | `#7159EB` | `#D7B9F5` | `#070412` | marca, marketing, visibilidade (no máximo 1 a cada 8 posts) | V10 |
| **Lima Palco** | `#DFFF12` | — (nunca texto no claro) | `#DFFF12` | `#F4FFB8` | `#0B0B0C` | energia, valor × preço, ousadia (**só no escuro**) | V04A |
| **Ouro** | `#C29B58` | `#8A6A2E` | `#C29B58` | `#EAE4D6` | `#101C2C` | premium, manifesto, valores | V04B |
| **Amarelo Alívio** | `#F4D817` | — | `#F4D817` | `#FFF4B0` | `#0B0A02` | alívio, ideia (só objeto, emoji ou marca-texto **atrás** de texto preto) | V09 |
| **Turquesa Você** | `#22D7D0` | — | `#22D7D0` | `#B3F5F3` | `#021212` | só a palavra "você" gigante (≥ 120 px, peso 800) | V09 |

**Constantes de marca (valem em qualquer acento):**
- a ✦ aparece **1×** por vídeo, em `om.blue #3178E6`;
- o cursor é sempre `#3178E6` com contorno claro;
- o end card é o M0 (Vidro OpenMind, logo oficial com alpha).

---

## 4. Os 7 mundos (o ambiente de cor de cada cena)

> Um **mundo** é o ambiente medido de uma referência: telas clara e escura, tinta, luz e elementos típicos. A IA escolhe o mundo pelo **formato** e pelo que **não foi usado nos últimos posts** ([Anti-repetição](11-motor-anti-repeticao.md)).

| Mundo | Referência | Tela clara | Tela escura | Luz | Tempo claro × escuro | Elementos típicos |
|---|---|---|---|---|---|---|
| **M1 · Gelo** | V11 | `#F3F3F3` com grade de pontos (tinta a 8 %) e vinheta até `#DCDCDC` | tingida pelo assunto: perda `#0C0000`, sistema navy `#071533` | ponto de luz branco atrás do texto; glow num canto do escuro | 75 × 25 | grade de pontos, objetos 3D, pílula, janela de chat de vidro fosco, cursor |
| **M2 · Halo** | V03 | branco quente `#F3E6E4` com halo do acento num canto (~35 %) | `#121619` com arco de horizonte do acento na base | halo e horizonte | 40 × 60 (procura escura → resposta clara) | barra de busca de vidro, caixa de seleção, chip com selo, leque de cards |
| **M3 · Preto & Branco com Brilho** | V09 | `#FFFFFF` | `#0A0A0B` com glow do acento no centro (o V09 usa `#010101`; a OpenMind levanta o preto para passar no G2) | bloom do acento | 30 × 70 (brancos como respiro) | objetos/emojis 3D com brilho próprio, anel de luz, linha de luz |
| **M4 · Gradiente de Marca** | V10 | `#F6F5F6` com gradiente diagonal do acento claro | `#070412` (tingido) com feixe de luz do acento | feixe e gradiente | 55 × 30 × 10 cheio | mergulho para cinza como assinatura, frase de 2 pesos, reveal cheio |
| **M5 · Tipográfico Creme & Navy** | V04B | creme `#EAE4D6` | navy `#101C2C` | nenhuma (cor chapada + grão de papel a 3 %) | troca a cada batida | 1 palavra gigante por batida, pontuação desenhada |
| **M6 · Palco** | V04A (híbrido: aqui o palco recebe um **objeto**) | — | `#0B0B0C` com spot radial `#2C2C2C → #060606` | spot de palco, sombra no chão | escuro (≥ 2 respiros claros) | objeto-herói, cintilâncias no acento, palavra atrás do objeto, serifa itálica |
| **M0 · Vidro OpenMind** | logo oficial | `#F4F8FF` com luz `om.ice` no topo | `om.void #05080F` com glow `om.glow` | glow atrás do Orbe | — | Orbe, anel orbital, ✦ (**end card de todo vídeo**; vídeo inteiro só 1 a cada 6 posts) |

---

## 5. Os 12 combos (mundo × acento)

| Combo | Mundo | Acento | Quando usar | Fiel a |
|---|---|---|---|---|
| **C01 · Gelo Azul** | M1 | azul | produto, IA, tutorial, "como funciona"; **a casa da OpenMind** | V11 |
| **C02 · Gelo Alerta** | M1 | vermelho | erro, perda, "pare de…", concorrente | V11 (perda) |
| **C03 · Gelo Verde** | M1 | verde | vendas, resultado, atendimento que fecha | V11 (venda) |
| **C04 · Halo Vermelho** | M2 | vermelho | busca → solução, anúncio de interface fiel ao V03 | V03 |
| **C05 · Halo Azul** | M2 | azul | busca → OpenMind como resposta | V03 adaptado |
| **C06 · Brilho Verde** | M3 | verde | anúncio de nicho (atendimento, agenda cheia) | V09 |
| **C07 · Brilho Azul** | M3 | azul | anúncio de nicho com o produto como herói | V09 adaptado |
| **C08 · Gradiente Violeta** | M4 | violeta | marketing, marca, agência (raro: ≤ 1 a cada 8 posts) | V10 |
| **C09 · Gradiente Gelo** | M4 | azul | anúncio local ou de produto com reveal cheio em `om.blue` | V10 adaptado |
| **C10 · Creme & Ouro** | M5 | ouro | manifesto, valores, abertura tipográfica | V04B |
| **C11 · Palco Lima** | M6 | lima | opinião forte, valor × preço, "não é X, é Y" | V04A |
| **C12 · Vidro OpenMind** | M0 | azul | end card de todo vídeo; vídeo inteiro só 1 a cada 6 posts | logo |

Conferência automática dos 12 (contraste de texto e de acento, limites de uso):

```bash
python3 -I motion/ferramentas/cores/paleta.py validar --todas   # os 12 precisam sair ✓
python3 -I motion/ferramentas/cores/paleta.py tabela              # tabela com os hex e as razões de contraste
python3 -I motion/ferramentas/cores/paleta.py folha               # folha técnica em assets/estilo-mestre/combos/_combos.jpg
```

A folha técnica mostra só legibilidade (título, acento, painel de apoio, pílula). **Não é referência de estética**: o visual de cada mundo está na [folha dos mundos das referências](01-dna-visual.md).

---

## 6. A cor segue o roteiro (mapa de batidas → cor)

| Batida do roteiro | Tela | Cor | Exemplo medido | Exemplo OM-R000 |
|---|---|---|---|---|
| Gancho / pergunta | clara | tinta + 1 palavra no acento ou no semântico da dor | V11 "demora" vermelho no gelo | "Repetir…" vermelho no gelo |
| Dor / consequência | **escura tingida** (vermelho) | vermelho no texto-chave; luz vermelha em gaussianas | V11 perda `#280005` | "Todo santo dia." no mundo vermelho `rgb(17,5,8)` |
| Virada / contraste | **corte para claro** (no drop da música) | volta à tinta neutra | V11 7,12 s | "E se isso rodasse sozinho?" no gelo |
| Produto funcionando | clara | acento **como interface** (pílula, botão: até ~10–20 %) | V11 pílula de busca | pílula azul com digitação |
| Mecanismo | escura **navy** ou clara | acento em pílulas/cartões; a última em verde | V11 navy + pílulas | — |
| Ganho | clara | **verde** pequeno, com extrusão | V11 "nenhuma venda" | — |
| Reveal / marca | clara ou cheia (1×) | acento cheio **uma vez** ou o Orbe | V10 violeta 95 % | Orbe oficial + ✦ |
| CTA | clara | botão no acento + cursor `om.blue` | V11 "Saiba mais" | pílula "Saiba mais" + clique |

---

## 7. Contraste (o que pode e o que não pode)

**Regras:**
1. Texto que carrega sentido: **≥ 4,5:1**.
2. **3:1** só para texto **grande e bold**: ≥ 60 px em peso ≥ 700, ou ≥ 120 px com sombra/extrusão.
3. Abaixo de 3:1: só como **forma** (objeto, marca-texto, brilho), nunca como texto que precisa ser lido.

**Valores conferidos:**

| Par | Contraste | Uso |
|---|---|---|
| `#114BC2` sobre `#FFFFFF` / `#F3F3F3` | 7,48 / 6,74 | texto azul no claro |
| `#4F93F5` sobre `#010101` / `#071533` | 6,78 / 5,86 | texto azul no escuro |
| `#C8102E` sobre `#F3F3F3` | 5,3 | texto vermelho no claro |
| `#EE2D2D` sobre `#010101` | 5,02 | texto vermelho no escuro |
| `#41D352` sobre `#010101` | 10,6 | texto verde no escuro |
| `#0B8A3C` sobre `#F3F3F3` | ≈ 4,0 | verde no claro **só ≥ 48 px** bold |
| `#DFFF12` sobre `#060606` | 17,8 | lima no palco |
| `#C29B58` sobre `#101C2C` | 6,63 | ouro no navy |
| `#F4F8FF` sobre `#05080F` | 18,81 | tinta clara no M0 |
| branco sobre `#3178E6` | 4,23 | rótulo de botão ≥ 28 px SemiBold |

**Contrastes que as referências quebram (e a OpenMind conserta):**
- V11 "nenhuma venda!": verde `#1FE925` no gelo = **1,49:1**, salvo só por extrusão e tamanho. Na OpenMind: verde `#0B8A3C` ≥ 48 px, ou preenchimento `#25D366` com tinta `#101012`.
- V09 "você": turquesa no branco = **1,8:1**. Na OpenMind: só ≥ 120 px peso 800, ou tinta + sublinhado.
- V11 pílulas: branco sobre `#43A6D8` = **2,73:1**. Na OpenMind: pílula `#3178E6` com rótulo ≥ 28 px SemiBold, ou `#114BC2`.

---

## 8. Quando a peça é SOBRE cor (aula, antes × depois, paleta de cliente)

A **moldura** continua obedecendo ao combo. Só as cores **da aula** podem passar de 5 % da tela, como exceção declarada no roteiro.

### 8.1 Método A · dominante + neutro quente + intruso (V02)
1. **Dominante** muito saturada (S ≥ 77 %, B 55–99 %).
2. **Neutro** quase-branco **quente** (S 0–19 %, B 99–100 %), nunca cinza.
3. **Intruso** a **−117° a −150°** da dominante, com S 97–100 % (nunca o complementar exato de 180°).
4. Áreas: dominante ~60 %, neutro ~30 %, intruso ≤ 10–15 %. O intruso **entra por último** e é **objeto que cruza o título**, nunca fundo e nunca texto.

### 8.2 Método B · o "depois" que vale caro (V08)
- O "antes" é cru: só cinzas, ou cinza-azulado + azul padrão de kit.
- Todo "depois" tem 3 papéis:
  - um escuro profundo (B ≤ 39 %);
  - branco puro;
  - **uma** matiz com intenção.
- Escolha uma das 3 lógicas e não repita a mesma em seguida:
  - **análoga** (Δ ≤ 50°);
  - **mono + 1 acento**;
  - **dupla quente × fria escurecida** (Δ ~100°).
- A composição é idêntica entre antes e depois; a paleta troca **inteira**.

### 8.3 Método C · regra áurea: 4 cores a partir de 1 (V12)
- **Destaque:** H − 137,5°, S mantida, B 95 %.
- **Claro:** mesma H, S × 0,382, B 81 %.
- **Escuro:** mesma H e S, B × 0,382.

Exemplo com o azul da logo **`#114BC2`** → destaque `#9EF215` · claro `#879ECF` · escuro `#061D4A`.

O destaque é **forma**, nunca texto sobre o claro (1,25:1). Para calcular:

```bash
python3 -I motion/ferramentas/cores/paleta.py v12 --base "#114BC2"
```

### 8.4 Método D · editorial (V14)
- papel `#F9F9F9`;
- tinta `#0E0D0E`;
- um azul só nos momentos "do sistema" (≤ 4,6 %);
- caneta vermelha só para "errado" e "olhe aqui" (≤ 1,5 %);
- cor forte só nas fotos reais.

### 8.5 O "ângulo da casa"
Os métodos A e C são a mesma ideia: o acento mora a cerca de **−137,5°** da dominante, no sentido anti-horário. Aplicado ao azul OpenMind (H 220°), o intruso cai entre **H 70° e 103°** (lima a verde-amarelado). Isso vale **só como cor de conteúdo** (aula, peça de cliente). Como moldura, o acento continua sendo o do combo.

---

## 9. Como a cor vira código no motor

| Necessidade | No motor (`L` = [`lib.js`](../ferramentas/motor/README.md) · `C` = `comum.js` da produção, ex.: [OM-R000](../13-producoes/OM-R000-calibracao/motor/comum.js)) |
|---|---|
| Mundo claro (gelo) | `C.mundoClaro(ctx, L, cam)` → base `#eeeef1`, halo branco atrás do texto, grade de pontos no espaço do mundo, vinheta |
| Mundo escuro tingido | `C.mundoEscuro(ctx, L, [r,g,b], luzes)` (= `L.bgDark(ctx, { base, luzes })`) → base tingida + luzes **gaussianas elípticas** somadas em `lighter` (`{x, y, rx, ry, cor, a}`) |
| Cor de base | aceita lista `[r,g,b]` ou texto `'rgb(…)'`. Confira **sempre** o 1º quadro de cada mundo (bug real da OM-R000: mundo escuro saiu claro) |
| Texto no acento | preset de estilo `palavra-chave-quente` (vermelho), `palavra-chave-fria` (azul), `palavra-no-escuro` (vermelho com glow) e `recolorir()` para trocar a face mantendo o volume |
| Glow atrás de palavra | `L.halo(ctx, x, y, rx, ry, [r,g,b], a, 'lighter')`, **estreito e fraco** (a ≈ 0,2–0,3) para não matar o contraste |
| Objetos 3D na luz do mundo | Blender com `--clima escuro-vermelho` / `escuro-azul` ([`tecla.py`](../ferramentas/motor/blender/tecla.py)) |

---

## 10. Checklist numérico de cor (QC)

- [ ] Acento entre 0,3 e 4,5 % da tela na média (≤ ~10–20 % só em cena de interface).
- [ ] No máximo 2 cores vivas por quadro (G5 da [auditoria](../ferramentas/auditoria/README.md)).
- [ ] Tela clara em ≥ 40–50 % do tempo (G6). M3/M6: ≥ 2 respiros claros.
- [ ] Preto puro ≤ 0,5 % da tela (G2); escuros tingidos do mundo.
- [ ] Mundo claro com textura: grade + vinheta, não liso (G9).
- [ ] Texto ≥ 4,5:1; 3:1 só para texto grande e bold.
- [ ] Momento cheio: no máximo 1, e é o reveal.
- [ ] ✦ 1×, cursor `#3178E6`, end card M0.
- [ ] O mundo e o acento **não** repetem os dos últimos posts ([Anti-repetição](11-motor-anti-repeticao.md)).
- [ ] Em aula de cor: hex legível ≥ 1,5 s e o ΔH conferido.

---

### ✅ Critério de pronto
- [x] A regra-mãe do dono está escrita e traduzida em leis com número.
- [x] TELA · TINTA · ACENTO medidos nas referências e no perfil antigo.
- [x] 8 acentos, 7 mundos e 12 combos documentados (= `combos-de-cor.json` v3.0).
- [x] A cor segue o roteiro, com exemplos medidos e da OM-R000.
- [x] Contraste com valores conferidos e consertos das referências.
- [x] Métodos para peças sobre cor (A–D) e o "ângulo da casa".
- [x] Ligação com o motor e com a auditoria.
- [ ] Validar os acentos violeta, lima, ouro e turquesa com a OpenMind `[VALIDAR]`.
