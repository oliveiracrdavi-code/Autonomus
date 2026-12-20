# 🎨 Método do Vídeo Viral (a lição do kit de engenharia reversa)

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Ensinar, passo a passo e com números, como fazer um motion **bonito de verdade e com chance real de viralizar**. A base é o kit de engenharia reversa que recriou o V11 quadro a quadro (FONTE-008) e a peça de calibração OM-R000, que aplicou o método com conteúdo próprio da OpenMind. Este documento não trata de "estilo bonito": ele mostra a **gramática medida** que faz o espectador parar, ficar e agir, e o **processo** para reproduzi-la sem copiar ninguém.
> **Depende de:** [Registro de Fontes · FONTE-008](../12-referencias/00-registro-de-fontes.md#fonte-008--kit-de-engenharia-reversa-do-v11) · [Dossiê V11](dossies/V11-anuncio-motion-atendimento-ia-mundos-de-cor.md) · [Motor](../ferramentas/motor/README.md) · [Auditoria pesada](../ferramentas/auditoria/README.md) · **Alimenta:** [Método Criativo](04-metodo-criativo.md) · [Padrão "nada simples"](08-padrao-nada-simples.md) · [Efeitos de After Effects](14-efeitos-after-effects.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · [Pipeline](../07-producao/01-pipeline-e-aprovacoes.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. Em uma frase

Um motion que viraliza **não é sorte nem "efeito bonito"**. É uma gramática que dá para medir:
- mundos de cor que contam a história;
- tipografia com volume;
- objetos reais;
- uma câmera que conduz o olho;
- tempos de 100 a 450 ms com motion blur.

Essa gramática é aplicada a um roteiro de **dor → virada → mecanismo → ganho → ação**. O kit provou isso recriando o V11 quadro a quadro. A OM-R000 provou que a mesma gramática funciona com conteúdo próprio, sem copiar o conteúdo da referência.

> ⚖️ **Direitos (uma vez, sem sermão):** o kit recria um Reel de **@natan.works** (o V11). Estudar é livre. Usar comercialmente uma cópia exige permissão do autor. A ÓRBITA leva **só a técnica e os parâmetros medidos**: nunca pixels, textos, marca, voz ou música da referência.

---

## 1. O que é o kit (FONTE-008) e o que ele provou

| Item | O que é |
|---|---|
| **Objetivo do kit** | Recriar o V11 (anúncio de 36 s, 1010 quadros a 30 fps) **o mais perto possível**, medindo a distância quadro a quadro |
| **Motor** | Node + canvas (Skia), espaço de 1080×1920, cenas em arquivos `cenas/*.js` com `from/to` em meios-quadros, motion blur por amostragem |
| **aefx** | Modelo paramétrico dos **estilos de camada do After Effects** (sombras, extrusão, face em gradiente, Bevel & Emboss) e ajustador que mede cada texto no vídeo |
| **3D** | Blender (Cycles) com câmera ortográfica = espaço de tela: relógio, ponteiros, cédulas |
| **Auditoria** | v1 (PSNR/SSIM por quadro e por cena) e v2 (pior região, ΔE2000, bordas F1, nitidez, erro temporal) |
| **Resultado** | PSNR médio **21,5 dB**, SSIM **0,89**, ΔE médio 3,1: faixa "parecido". Estrutura, posições, cores e tempos estão muito próximos; o resto vem da fonte substituta, da compressão do original e do 3D |

**O que isso prova para a OpenMind:**
1. O "padrão das referências" não é mágico. Ele se decompõe em **parâmetros** (tamanhos, cores, tempos, luz, desfoque) que podemos medir e reproduzir.
2. A diferença entre "parece IA" e "parece motion de estúdio" está em **luz, volume, desfoque e tempo**, não no layout. O kit chegou perto do original nas cenas em que mediu a luz (halo, tom do preto, bevel) e ficou longe onde a luz ficou chapada.
3. Dá para **auditar** beleza: cada mudança tem número antes e depois.

O motor e a auditoria do kit foram **portados** para a ÓRBITA, revisados e documentados:
- [motor](../ferramentas/motor/README.md): render, estilos de camada, Blender;
- [auditoria pesada](../ferramentas/auditoria/README.md): métricas, regras G1–G9, folha lado a lado e modo recriação.

---

## 2. O método em 4 fases: medir → modelar → renderizar → comparar

```
 REFERÊNCIA ──► 1. MEDIR ──► 2. MODELAR ──► 3. RENDERIZAR ──► 4. COMPARAR ──┐
 (vídeo)        frames,      parâmetros     motor + 3D        auditoria,     │
                cores,       (keyframes,    (cenas .js,       lado a lado,   │
                tempos,      estilos,       sprites           piores         │
                luz          mundos)        Blender)          quadros        │
                   ▲                                                         │
                   └─────────── corrige o que mais pesa e mede de novo ◄─────┘
```

| Fase | O que fazer | Ferramenta da ÓRBITA | "Pronto" quando |
|---|---|---|---|
| **1. Medir** | Frames a cada 50 ms; mapa de cenas e cortes; cor de tela, tinta e acento (% da tela); tamanhos de texto pela **largura da tinta**; tempos de entrada e saída **medidos**, nunca no olho; rastro do motion blur | [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md) · `auditar.py envelope` | existe uma tabela de cenas com início e fim, um mundo por cena e os números de cor e de tipografia |
| **2. Modelar** | Transformar medida em parâmetro: keyframes com easing (`L.kf`), estilos de texto (presets `estilos.json`), mundos (`mundoClaro`/`mundoEscuro`), luzes como gaussianas, objetos 3D | [Motor](../ferramentas/motor/README.md) · [Efeitos de AE](14-efeitos-after-effects.md) | cada elemento tem posição, escala, tempo, luz e estilo definidos por número |
| **3. Renderizar** | Esqueleto simples de **todas** as cenas primeiro (só posição e cor), depois a cena mais pesada; 3D no Blender com a luz do mundo | `render.js` · `blender/*.py` | o vídeo inteiro existe em versão simples (linha de base) |
| **4. Comparar** | Rodar a auditoria; olhar **os piores quadros**, não a média; corrigir a causa; medir de novo nos **mesmos** quadros; manter só o que melhora | `auditar.py video` · `auditar.py recriacao` | passa no gate (§7) e a folha lado a lado não mostra diferença de "nível" |

**Ordem de prioridade que mais rendeu no kit** (valem para qualquer vídeo novo):
1. **Tempo e fronteiras de cena.** Um buraco entre cenas vira quadro preto.
2. **Posição e tempo dos elementos grandes.**
3. **Nível de preto e tom das cenas escuras**, que nunca é 0 absoluto.
4. **Brilhos e luz** (halo, glow, vinheta).
5. **Estilos de texto** (bevel, sombra, extrusão).
6. **Detalhes 3D.**
7. **Grade de cor final.**

---

## 3. As 15 lições do kit que valem para TODO vídeo (não só para recriação)

Cada lição custou horas no kit. Elas são a diferença entre "bonito" e "parece feito por IA".

| # | Lição | Número / regra | Por que importa |
|---|---|---|---|
| L01 | **Nada é flat.** Botões, textos e fundo têm luz própria | todo texto com estilo de camada; todo botão com halo, gradiente interno e aro claro; fundo com vinheta medida | a luz é o que separa "estúdio" de "template" |
| L02 | **O preto nunca é 0** | cenas escuras com tom do mundo (ex.: perda `rgb(17,5,8)`, navy `rgb(6,9,22)`); preto puro ≤ 0,5 % da tela | preto absoluto mata a profundidade e "achata" o quadro |
| L03 | **Valores minúsculos de luz mudam tudo** | +4 a +11 níveis de tom azulado no escuro e um halo fraco (+6 a +9) ao redor das palavras levaram o SSIM de 0,68 para 0,83 | o olho sente o que não vê: halo e tom fazem a cena "respirar" |
| L04 | **Texto com estilo de After Effects em TODOS os textos, números inclusive** | ordem: sombras → extrusão → face em gradiente → Bevel & Emboss suave | o volume da letra é a assinatura visual do V11 |
| L05 | **Nitidez demais parece falso** | objetos 3D com desfoque de ~3 px e contraste × 0,6 subiram o SSIM da cena do dinheiro de 0,807 para 0,833 | o mundo real tem lente e movimento; o 3D "limpo demais" grita |
| L06 | **Motion blur com amostras suficientes** | 6 amostras deixam cópias em degrau; 16–22 amostras no movimento rápido; obturador 0,5 (180°) por padrão e ~0,9 nos chicotes | o rastro contínuo é o que faz um movimento rápido parecer físico |
| L07 | **Cortes secos em n,5** | cena A termina em `to: 200,5` e cena B começa em `from: 200,5` | evita quadro preto e amostras de motion blur fora da cena |
| L08 | **O quadro 0 tem conteúdo** | amostras antes de t = 0 são presas em 0; a primeira palavra já existe no primeiro quadro | quadro 0 vazio = capa morta e gancho perdido |
| L09 | **Texto "digitado" tem fade por letra** | ~2 letras por quadro, com fade de ~3 letras | digitação dura sem fade parece máquina |
| L10 | **Saídas de cena: confira 6–10 quadros antes do corte** | trocar "encolher e sumir" por pan com obturador longo levou ~15 dB a ~22,5 dB | a saída é onde a IA mais erra: tudo some igual |
| L11 | **Easing vai em cada chave** | `L.kf(n, [[t0, v0, 'expo'], [t1, v1]])`: o easing fica na chave de partida | um easing errado faz o objeto parar a cada quadro e o rastro sai em degraus |
| L12 | **Contadores começam no número certo** | conferir o valor mostrado quadro a quadro no início e no fim da contagem | um "4" no lugar de "0" custou até 7 dB |
| L13 | **Medir antes e depois, nos mesmos quadros** | toda mudança tem número; várias "melhorias" visuais pioraram e foram revertidas | gosto sem medida vira achismo |
| L14 | **A média esconde quadros ruins** | olhar sempre a lista dos piores e a pior região do quadro | um único quadro com glitch derruba a percepção de qualidade |
| L15 | **Honestidade nos números** | nunca dizer "idêntico"; reportar PSNR/SSIM e os piores quadros; nunca usar pixels do original | a auditoria só vale se não for maquiada |

---

## 4. Anatomia do V11: por que ele funciona

> Estudo de técnica. Os textos da referência **não** entram em peças da OpenMind. Use a estrutura, nunca as frases.

### 4.1 O roteiro em 18 cenas (como o kit mapeou)

| Cena | Função no roteiro | Mundo | Técnica-chave |
|---|---|---|---|
| S01 | gancho em pergunta ("você sabe…") com mão 3D e "?" 3D | gelo | zoom-in 1,6 → 1 com blur; objeto apontando |
| S02 | a dor nomeada (a demora), palavra vermelha gigante | gelo | par Regular pequeno + ExtraBold vermelho; reticências uma a uma |
| S03 | o tempo perdido em close (relógio 3D, números contando) | mostrador branco | mergulho no objeto; contador 3D |
| S05 | a consequência (o cliente foi para o concorrente) | **perda: vermelho escuro** | o ícone engole a tela; valores negativos caindo; glow num canto |
| S06–S07 | o contraste ("enquanto você tenta…") | gelo | corte seco no **drop da música**; emoji 3D ligado à palavra |
| S08–S09 | o produto funcionando (busca → chat) | gelo | morph de UI; digitação com câmera seguindo o cursor; janela de vidro fosco |
| S10 | a promessa em números (horas, dias) | gelo | flash de 2 quadros; câmera recua de ~5× para 1× enquanto o número conta |
| S11 | "operação inteligente" | gelo | objeto real (lâmpada) + onda líquida para o próximo mundo |
| S12 | o mecanismo em verbos (pílulas empilhadas) | **sistema: navy** | 1 pílula por verbo falado; a última verde; cédulas voando na câmera |
| S13 | "automaticamente" | navy → gelo | **palavra dividida entre dois mundos** |
| S14 | objeções ("sem precisar…") | gelo | anel com ícones orbitando |
| S15 | o ganho ("nenhuma venda" perdida) | gelo | palavra **verde** com extrusão; maços nos cantos |
| S16–S17 | o alerta ("pare de perder…") | gelo | a palavra-perda satura de rosado até vermelho |
| S18 | CTA que **nomeia o botão real** ("Saiba mais") | gelo | pílula azul com anel tracejado + toque com onda |

### 4.2 A gramática em números

| Camada | V11 (medido) | Regra que vira para a OpenMind |
|---|---|---|
| **Mundo** | gelo `#ECEDED–#F3F3F3` em ~80 % do tempo + mundos curtos (perda `#280005`, navy `#020729–#060E32`); **6 mundos em 36 s** | uma "casa" clara + 2–4 mundos curtos que mudam com a história ([Sistema de Cores](10-sistema-de-cores.md)) |
| **Fundo** | grade de pontos (passo ≈ 28 px no vídeo, ≈ 90 px no espaço 1080) + vinheta + ponto de luz | fundo nunca liso: grade fina + vinheta + halo |
| **Acento** | azul `#2157C3/#236DC2`: média 4,5 %, mediana 3,2 % da tela; vermelho = perda; verde = ganho | 1 acento pelo assunto (0,3–4,5 %); semânticas só quando o conteúdo pede |
| **Tipografia** | geométrica **Regular pequena (~40 % do golpe)** + **ExtraBold/Black grande**; números ExtraBold extrudados; **Bold Itálico** só nas pílulas | par contexto pequeno + sentido 2,5–4× maior; **1 palavra colorida por frase** ([Tipografia](03-tipografia-e-texto.md)) |
| **Volume** | todo texto com bevel suave, extrusão curta, sombra dupla | presets de estilo de camada ([Efeitos de AE](14-efeitos-after-effects.md)) |
| **Objetos** | 3D "de verdade" ligados à palavra falada (mão, relógio, emoji, lâmpada, cédulas) | 1 palavra-chave = 1 objeto; renderizado no Blender com a luz do mundo |
| **Câmera** | protagonista: mergulha, segue a digitação, recua com o contador, dá socos nas batidas | a câmera conta a história, não fica parada |
| **Tempo** | cortes/min 26,6; plano médio 2,12 s; 42,4 % do tempo em movimento; ~3,3 eventos visuais/s; transições de 100 a 450 ms | 1 frase = 1 cena de 1,5–3 s; nada parado > 0,25–0,6 s sem motivo |
| **Som** | só voz + tiques de relógio até 7,12 s; a música entra no corte escuro → claro | a música entra na virada (o "drop" marca a mudança de mundo) |
| **CTA** | a locução nomeia o botão ("clique em Saiba mais") e o botão aparece tocado | o CTA mostra o botão real, o cursor e o toque |
| **Resposta do público** | salvamentos ÷ curtidas 1,01× (peça de portfólio salva tanto quanto curtida) | desenhar para "salvar e mandar para o sócio" |

---

## 5. A receita: como fazer um vídeo novo no padrão (para a IA seguir)

> Cada passo tem uma entrada, uma saída e um critério de pronto. Pule um passo e o vídeo cai para "template".

**Passo 0 · Brief e fatos.**
- Entrada: o pedido.
- Saída: [brief](../07-producao/04-template-de-brief.md) com objetivo, público, oferta e **fatos com fonte**.
- Pronto quando: todo número e toda promessa têm fonte. Sem fonte: `[PREENCHER]`, nunca inventado.

**Passo 1 · Roteiro em frases curtas.**
- 1 frase = 1 cena de 1,5–3 s.
- O gancho tem **≥ 3 camadas no quadro 0**: palavra escrita, objeto e movimento.
- Estrutura base: gancho-dor → consequência → virada → mecanismo (3–5 verbos) → ganho → alerta curto → CTA nomeando o botão.
- Ferramentas: [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) e [Método Criativo](04-metodo-criativo.md).

**Passo 2 · Mapa de mundos.**
- Para cada cena, escolha o mundo pelo **sentido**: casa clara, dor escura tingida, sistema navy, ganho com verde pequeno.
- Escolha também a transição entre os mundos.
- Pronto quando: tela clara em ≥ 40–50 % do tempo, no máximo 1 momento cheio e mundos diferentes dos últimos posts ([Anti-repetição](11-motor-anti-repeticao.md)).

**Passo 3 · Quadros-chave (Gate 2).**
- Desenhe 1 quadro por cena no motor: o quadro "pôster" de cada cena.
- Rode `auditar.py video` com `--quadros` nos pôsteres, mais a folha lado a lado com a referência mais próxima.
- **PARE e mostre**: o Gate 2 é parada obrigatória.

**Passo 4 · Assets reais.**
- Objetos 3D no Blender, com a luz do mundo (`--clima`). Exemplo: [`gerar_teclas.sh`](../ferramentas/motor/blender/gerar_teclas.sh).
- Logos só do arquivo oficial com alpha ([inventário](../02-marca-visual/03-inventario-de-assets.md)).
- Prints e telas **reais** do produto `[PREENCHER]`.

**Passo 5 · Animação.**
- Esqueleto de todas as cenas primeiro, depois detalhe cena a cena, a mais pesada antes.
- Siga as [regras de ouro do motor](../ferramentas/motor/README.md): easing na chave, cortes em n,5, motion blur por trecho, quadro 0 com conteúdo.

**Passo 6 · Teste de 5 quadros por cena.**
- Renderize início, meio, fim e os 2 quadros das transições.
- Olhe em folha de contato **antes** do render completo. Um render completo errado custa horas.

**Passo 7 · Auditoria pesada.**
- Rode `python3 -I motion/ferramentas/auditoria/auditar.py video <mp4> --saida <pasta>`.
- Corrija toda regra G1–G9 reprovada.
- Leia a folha lado a lado e a linha do tempo.
- Preencha o checklist "dedo a dedo".

**Passo 8 · Padrão "nada simples" e scorecard.**
- Rode o [Padrão "nada simples"](08-padrao-nada-simples.md), que é eliminatório.
- Depois o [Scorecard](../08-qualidade/01-scorecard.md), que pede ≥ 85.

**Passo 9 · Entrega e registro.**
- Entregue o MP4 1080×1920 a 30 fps, os quadros-chave e a [ficha de produção](../13-producoes/_TEMPLATE/ficha-de-producao.md).
- Registre o mundo, o acento e a assinatura usados no registro anti-repetição.

---

## 6. Exemplo resolvido: OM-R000 (calibração do motor)

> Peça **interna** de calibração, com **copy ilustrativa** `[VALIDAR]`. Ela não é anúncio e não promete nada.
> Serve para provar que o motor e o método chegam ao nível das referências com conteúdo próprio da OpenMind.
> Projeto: [`13-producoes/OM-R000-calibracao/`](../13-producoes/OM-R000-calibracao/ficha-de-producao.md).
>
> ⚠️ **Parecer do dono (2026-12-20, [D-025](../00-comando/05-decisoes-e-changelog.md)):** a ideia das teclas é criativa e o vídeo melhorou, mas ainda está ruim e tem vários pontos de atenção: **não é base**. Use este exemplo para aprender com os erros, não como molde. Também falta o que a direção nova pede: ~40 s, apresentar a OpenMind e mostrar ao empresário o resultado ([D-026 e D-027](../00-comando/05-decisoes-e-changelog.md)).

### 6.1 O roteiro (13 s · 390 quadros · 5 cenas)

| Cena | Tempo | Copy ilustrativa | Mundo | Técnica tirada das referências |
|---|---|---|---|---|
| S1 | 0–3,2 s | "Copiar." / "Colar." / "Repetir…" | gelo claro com grade de pontos | **1 palavra por batida** (V04B); teclas 3D reais (Blender); socos de câmera em cada tecla apertada; **mergulho** na tecla no fim (V11 S03) |
| S2 | 3,2–5,3 s | "Todo / santo dia." | **vermelho escuro** (a dor) | mundo de perda do V11: luz gaussiana tingida, chuva de teclas com profundidade de campo **nas bordas**, texto com glow; saída em **chicote** |
| S3 | 5,3–8,7 s | "E se isso / rodasse / sozinho?" + digitação | gelo | par Regular pequeno + ExtraBold grande; a câmera desce até uma **pílula azul** e segue a digitação a 20 car/s (V11 S08); Enter com anel de luz |
| S4 | 8,7–11 s | "Mente / livre / pro que importa." | gelo | **Orbe oficial** como objeto-herói com mola; 3 teclas voam e passam **atrás** do Orbe (oclusão real); a ✦ brilha **uma vez** |
| S5 | 11–13 s | logo OPENMIND + "Saiba mais" | gelo | **match cut**: o Orbe da cena 4 vira o Orbe da logo horizontal; a pílula entra com mola; mão-cursor clica com onda (V11 S18) |

### 6.2 O que cada cena ensina

- **S1 · objeto físico + ritmo.**
  - A tecla é um objeto real (geometria com bisel, rótulo em relevo, material com verniz) e não um ícone chapado.
  - Cada aperto tem 3 coisas ao mesmo tempo: a sombra aperta, a câmera dá um soco de 1–2 % e ganha um leve tremor.
  - Por isso o espectador **sente** o clique.
- **S2 · legibilidade > densidade.**
  - No mundo vermelho, objetos médios e próximos ficam **nas bordas** na altura do texto. Só objetos distantes (pequenos, borrados, apagados) passam atrás da frase.
  - O miolo atrás do texto fica escuro: tirar a luz central foi o que salvou o contraste vermelho sobre vermelho.
  - O V11 faz exatamente isso.
- **S3 · a câmera é a narrativa.**
  - A câmera desce 1.376 px até a pílula e a acompanha enquanto o texto cresce.
  - O olho nunca procura: ele é levado.
- **S4 · profundidade por oclusão.**
  - As teclas passam por trás do Orbe porque cada trajetória é desenhada **antes** do Orbe nos últimos 38 %.
  - Essa profundidade é o que mais "vende" 3D numa peça 2D.
- **S5 · continuidade.**
  - A posição, o tamanho e a luz do Orbe da cena 4 são interpolados até baterem com o Orbe da logo horizontal.
  - A troca é invisível: a imagem que entra é desenhada inteira **por baixo** e a que sai some por cima.

### 6.3 Erros que a calibração achou (e a regra que nasceu de cada um)

| Erro encontrado | Causa | Regra (já no [motor](../ferramentas/motor/README.md)) |
|---|---|---|
| Mundo escuro saiu claro | a cor de base em lista `[r,g,b]` era ignorada pelo canvas | cores aceitam lista ou texto; conferir **sempre** o 1º quadro de cada mundo |
| Cópias em degrau na queda das teclas | poucas amostras de motion blur | 22 amostras nos trechos rápidos, 6 no resto |
| Primeiro quadro vazio | teclas caindo de muito alto | quedas curtas: o objeto já está em cena no quadro 0 |
| Teclas da frente cobrindo "santo dia." | chuva distribuída sem respeitar o texto | objetos médios e próximos nas bordas na faixa do texto; os distantes apagam ao cruzar |
| Vermelho sobre vermelho ilegível | luz central do mundo + halo forte atrás da palavra | o miolo atrás do texto fica escuro; o halo é estreito e fraco (≈ 0,24) |
| Pedaço de "sozinho?" aparecendo sobre a pílula | margem de câmera curta | conferir o 1º e o último quadro de cada movimento de câmera |
| O cursor cobrindo o rótulo do botão | alvo do clique no centro | o clique acontece na borda direita-baixa do botão |
| O Orbe "pulando" na troca de cena | luz e posição diferentes entre as cenas | o *match cut* interpola câmera, luz e posição; a imagem que entra fica inteira por baixo |
| Render do mergulho levando minutos por quadro | cada amostra de motion blur reconstruía o estilo do texto gigante | `L.fxPasso(0.03)` no zoom rápido: o estilo é reaproveitado e reescalado (como o AE faz) |
| Núcleos parados no render | divisão fixa de quadros entre os workers | fila dinâmica: cada worker reserva o próximo quadro livre; `--pular 1` retoma |

### 6.4 Resultado da auditoria

O parecer completo, com as métricas por quadro e as folhas, está em [`OM-R000-calibracao/auditoria/`](../13-producoes/OM-R000-calibracao/auditoria/auditoria.md). O resumo está na [ficha de produção](../13-producoes/OM-R000-calibracao/ficha-de-producao.md).

---

## 7. Gate de qualidade de motion (o que reprova)

Um vídeo **não sai** sem passar nesta ordem:

1. **Auditoria pesada** (`auditar.py video`): todas as regras G1–G9 em ✅, ou cada ❌ justificado na ficha.

| Regra | O que exige |
|---|---|
| G1 | 1080×1920 a 30 fps |
| G2 | preto puro ≤ 0,5 % |
| G3 | nada parado > 0,25 s |
| G4 | quadro 0 com conteúdo |
| G5 | ≤ 2 cores vivas |
| G6 | tela clara ≥ 40 % |
| G7 | ≥ 1,5 evento/s |
| G8 | métricas dentro do envelope das referências por mundo |
| G9 | mundo claro com textura |

2. **Folha lado a lado:** cada quadro nosso ao lado da referência mais próxima. Se o nosso parece de outro "nível" (mais chapado, mais vazio, mais duro), volta.
3. **Checklist dedo a dedo** (15 itens, no relatório da auditoria).
4. **[Padrão "nada simples"](08-padrao-nada-simples.md)** (eliminatório).
5. **[Scorecard](../08-qualidade/01-scorecard.md) ≥ 85.**

---

## 8. Os 12 erros que matam um motion (e como o método evita)

| # | Erro | Como aparece | Antídoto |
|---|---|---|---|
| 1 | Texto chapado | letra sem volume, sem sombra, cor sólida | preset de estilo de camada em todo texto |
| 2 | Fundo liso | cinza ou branco "de slide" | grade de pontos + vinheta + halo |
| 3 | Preto absoluto | tela "morta" no escuro | escuro tingido do mundo |
| 4 | Movimento sem rastro | chicotes e quedas "duros" | motion blur com 16–22 amostras no rápido |
| 5 | Tudo entra igual | mesmo fade e mesmo ease em tudo | cada papel com uma entrada própria (slot, letra a letra, mola, mergulho) |
| 6 | Câmera parada | o quadro é um slide | push lento + socos + mergulho + segue |
| 7 | Ícones no lugar de objetos | emoji ou ícone chapado | objeto 3D real ligado à palavra |
| 8 | Cor demais | 4–5 cores vivas | 1 acento + 1 semântica, no máximo |
| 9 | Texto coberto | objeto na frente da frase | zona do texto livre; objetos nas bordas |
| 10 | Quadro 0 vazio | capa morta | primeira palavra e objeto no quadro 0 |
| 11 | Fade preto entre cenas | "apresentação" | corte em n,5, chicote, mergulho, *match cut*, onda |
| 12 | CTA genérico | "saiba mais" solto | o botão real aparece e é tocado |

---

### ✅ Critério de pronto
- [x] O kit (FONTE-008) está explicado: o que é, o que provou e o que foi portado.
- [x] O método em 4 fases (medir → modelar → renderizar → comparar) tem ferramenta e critério por fase.
- [x] As 15 lições do kit têm número e motivo.
- [x] A anatomia do V11 está em cenas e em números, sem levar a copy para a OpenMind.
- [x] Existe uma receita passo a passo (0–9) com o Gate 2 como parada obrigatória.
- [x] A OM-R000 está documentada como exemplo resolvido, com os erros encontrados e as regras nascidas deles.
- [x] O gate de qualidade de motion define o que reprova.
- [ ] Repetir o método numa peça real da OpenMind (com fatos `[PREENCHER]` resolvidos) e registrar o resultado no [Laboratório](../11-laboratorio/03-testes-e-hall-da-fama.md).
