# 🎨 Anti-cara-de-IA

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Lista do que denuncia um vídeo "feito por IA" e do que faz um vídeo parecer feito por gente com olho de estúdio. Cada sinal tem número e antídoto. A anti-referência principal é o **perfil antigo da OpenMind** (FONTE-007). As provas a favor vêm dos 16 vídeos medidos (FONTE-004) e do kit (FONTE-008).
> **Depende de:** [DNA Visual](01-dna-visual.md) · [DNA de Movimento](02-dna-de-movimento.md) · [Sistema de Cores](10-sistema-de-cores.md) · [Registro de Fontes](../12-referencias/00-registro-de-fontes.md) · **Alimenta:** [Bonito × Feio](13-bonito-x-feio.md) · [Padrão "nada simples"](08-padrao-nada-simples.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · [Checklist de QC](../08-qualidade/02-checklist-qc.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. A regra-mãe

> **"Cara de IA" é a média.** Ela aparece onde tudo é igual, centrado, limpo, simétrico, azul e animado com o mesmo fade. A cara de estúdio aparece onde cada decisão tem **motivo**: uma cor que significa, uma luz que vem de algum lugar, um movimento que conta algo, um detalhe imperfeito que só uma mão faria.

Toda regra abaixo é um jeito de sair da média sem virar bagunça.

---

## 1. Anti-referência: o perfil antigo da OpenMind (FONTE-007)

![Perfil antigo da OpenMind: anti-referência](../assets/estilo-mestre/anti-referencia/perfil-antigo-grade.jpg)

### 1.1 O diagnóstico em números (18 posts medidos)

| Sintoma | Medida | Por que é "cara de IA" |
|---|---|---|
| **2 moldes repetidos** | molde A "capa de série azul" 6×; molde B "claro lavanda + objeto flutuante" 10×; molde C "escuro marinho" 2× | o feed vira um papel de parede: o olho não vê novidade e passa |
| **Uma cor só** | **89 %** de toda a cor viva do perfil é o **mesmo azul**; no molde A o azul vivo ocupa **83–88 % da tela** | nas referências o acento ocupa 0,3–4,5 % da tela; quando a cor está em tudo, ela não significa nada |
| **Tudo centralizado** | título, ícone e anéis no eixo central em todos os posts | simetria perfeita é o padrão de gerador; o motion de estúdio usa assimetria e corte na borda |
| **Ícone 3D "de banco"** | ícone arredondado brilhante no centro + anéis orbitando + bolinhas flutuando (molde A) | é o clichê nº 1 de "app de IA": não é um objeto do mundo, é um adesivo |
| **Palavra fantasma** | palavra gigante a ~10 % atrás do ícone, sem papel | decoração sem função |
| **Sublinhado em tudo** | a palavra-chave sempre sublinhada no mesmo traço | um recurso que aparece em todo post deixa de destacar |
| **Peso misturado sem regra** | "Sua **empresa** responde na **mão?**": pesos alternando palavra a palavra | hierarquia por sorteio; nas referências o peso tem papel fixo |
| **Tela vazia** | molde B com 0,4–0,6 % de cor e um elemento pequeno no meio | vazio sem tensão = slide; nas referências o vazio tem luz, grade e câmera |
| **Texto miúdo** | legenda de 3 linhas pequenas sob o título | ninguém lê; vira ruído |
| **Selo vermelho de notificação** | o mesmo "31" / "47" vermelho em ícone verde gigante | o recurso da referência (badge contando) copiado sem a história |

### 1.2 O que cada molde deveria ter sido

| Molde antigo | Problema central | Como a ÓRBITA faria |
|---|---|---|
| **A · capa de série azul** | azul cheio em 85 % da tela, ícone no centro, anéis | mundo **gelo** claro com grade de pontos; o azul só no objeto que importa (≤ 5 %); um **objeto real** ligado à palavra da dor (ex.: uma tecla, um relógio, um balão de mensagem) entrando com mola e cortado pela borda |
| **B · claro lavanda + objeto flutuante** | objeto pequeno flutuando no vazio; texto pequeno | o objeto **grande** (40–60 % da altura), com sombra de contato e luz do mundo; texto em par Regular pequeno + ExtraBold grande; câmera que mergulha no objeto |
| **C · escuro marinho** | escuro chapado, celular genérico | escuro **tingido pela história** (perda = vermelho escuro; sistema = navy), glow num canto, objetos na profundidade de campo **nas bordas** e o texto livre no miolo |

---

## 2. Os 30 sinais de "cara de IA" (e o antídoto de cada um)

### 2.1 Cor e luz

| # | Sinal | Antídoto (com número) | Prova |
|---|---|---|---|
| IA-01 | A mesma cor em tudo, ocupando a tela | 1 acento pelo assunto em **0,3–4,5 %** da tela; no máximo 1 momento cheio por vídeo | V09 0,3 % · V10 0,37 % · V11 3,2–4,5 % · perfil antigo 85 % |
| IA-02 | Mais de 2 cores vivas no quadro | **≤ 2 cores vivas** por quadro (acento + 1 semântica pequena) | nenhuma referência passa disso fora da cor de conteúdo |
| IA-03 | Gradiente roxo-azul "de IA" no fundo | tela **neutra** (gelo, creme, preto tingido); a cor vem da luz e dos objetos | V11 gelo 80 % do tempo; V14 papel #F9F9F9 |
| IA-04 | Preto absoluto `#000000` | escuro tingido do mundo (perda `rgb(17,5,8)`, navy `rgb(6,9,22)`); preto puro ≤ 0,5 % | kit: preto em 0 derruba o SSIM de 0,82 para 0,50 |
| IA-05 | Glow em tudo | glow **só** no acento e nos 2–3 elementos que importam; halos fracos (10–35 %) | V03 halo no canto; V11 glow num canto do escuro |
| IA-06 | Complementar exato de 180° | acento a **−117° a −150°** da dominante (o "ângulo da casa" ≈ −137,5°) quando a peça é sobre cor | V02, V12 |
| IA-07 | Fundo liso de slide | grade de pontos fina + vinheta + halo (o fundo tem luz e textura) | V11, V04A |

### 2.2 Composição

| # | Sinal | Antídoto | Prova |
|---|---|---|---|
| IA-08 | Tudo centralizado e simétrico | texto alinhado à esquerda (x ≈ 96) ou deslocado do eixo; objeto assimétrico ou **cortado pela borda** | V11 (relógio e cédulas cortados); OM-R000 S1 |
| IA-09 | Objeto pequeno flutuando no vazio | objeto-herói grande (40–60 % da altura), com **sombra de contato** e luz do mundo | V09 dente, V11 relógio |
| IA-10 | Ícone chapado no lugar de objeto | objeto **3D real** (Blender) ligado à palavra falada | V09, V11; D-021 |
| IA-11 | Grid perfeito, espaçamentos idênticos | 1–2 desalinhamentos deliberados de 8–24 px; vãos irregulares | V02 (vãos de 46 e 22 px) |
| IA-12 | Elementos decorativos sem papel (anéis, bolinhas, palavra fantasma) | cada elemento tem função na história; se não tem, sai | perfil antigo |
| IA-13 | Texto coberto por objeto | zona do texto livre; objetos médios e próximos **nas bordas** | OM-R000 S2 |
| IA-14 | Texto miúdo explicativo na tela | ≤ 7 palavras por quadro; ≤ 2 linhas; a explicação vai para a legenda do post | V03, V09, V16 |

### 2.3 Tipografia

| # | Sinal | Antídoto | Prova |
|---|---|---|---|
| IA-15 | Texto chapado, sem volume | estilo de camada (bevel suave, extrusão curta, sombra dupla) em **todo** texto, números inclusive | V11; kit cap. 07 |
| IA-16 | Frase inteira colorida | **1 palavra colorida por frase** | V09, V10, V11 |
| IA-17 | 3 pesos ao mesmo tempo, sem regra | papéis fixos: contexto Regular pequeno + sentido ExtraBold 2,5–4× maior | V10, V11 |
| IA-18 | Sublinhado ou marca-texto em todo post | recurso de ênfase usado **1×** por vídeo, girando entre vídeos | perfil antigo × V06/V10 |
| IA-19 | Texto inteiro aparecendo de uma vez com fade | palavra a palavra no tempo da fala, letra a letra, slot vertical, digitação com fade por letra | V03 A01, V04B A12, V11 A05 |

### 2.4 Movimento

| # | Sinal | Antídoto | Prova |
|---|---|---|---|
| IA-20 | O mesmo ease e a mesma duração em tudo | cada papel com uma entrada própria; durações irregulares (50–450 ms) | V07: 18 animações diferentes em 39 s |
| IA-21 | Fade preto entre cenas | corte em n,5, chicote, mergulho, *match cut*, onda líquida, painel que sobe | nenhuma referência usa fade preto simples |
| IA-22 | Movimento rápido sem rastro | motion blur com 16–22 amostras no rápido; obturador 0,5–0,9 | kit L06 |
| IA-23 | Câmera parada (o quadro é um slide) | push lento + socos nas batidas + mergulho + seguir o cursor | V11 |
| IA-24 | Elementos parados > 0,6 s sem motivo | tudo deriva (0,5–1,5 px/s), respira (±4–6 % de brilho) ou a câmera anda | V06: maior trecho parado 0,25 s |
| IA-25 | Ken Burns contínuo e transições de template (glitch genérico, slide) | 1 transição-assinatura por vídeo, desenhada para a história | V10: mergulho para cinza 6× |
| IA-26 | Ritmo uniforme do começo ao fim | o clímax muda de energia (acelera ou desacelera de propósito) | V01, V05 |

### 2.5 Conteúdo e acabamento

| # | Sinal | Antídoto | Prova |
|---|---|---|---|
| IA-27 | Exemplos falsos, telas inventadas, números sem fonte | prints e telas **reais**; sem dado, sem número `[PREENCHER]` | V12, V14; regra 1 do CLAUDE.md |
| IA-28 | Logos deformados ou redesenhados | logo só dos arquivos oficiais com alpha (D-020) | FONTE-009 |
| IA-29 | Limpeza total, sem marca de mão | 1–3 "marcas de mão" por vídeo: traço irregular, sobra de 1–3 quadros, digitação com erro corrigido, flash de 1–2 quadros | V14, V16, V15 |
| IA-30 | Voz robótica e trilha genérica | voz humana; música que entra na virada; SFX em cada transição | V11 (a música entra no drop) |

---

## 3. Sinais de mão humana que as referências têm (copie o princípio, nunca o gesto exato)

1. **Imperfeição controlada:** vãos irregulares, um cartão 45 px fora do alinhamento, uma caixa desenhada torta com traço duplo.
2. **Atalhos de editor:**
   - um flash branco de 1 quadro;
   - um corte seco no beat;
   - uma sobra de 1–3 quadros de seta ou risco depois que a página some.
3. **Material real:** ferramenta real com cursor e digitação, prints com proporções diferentes, fotos com qualidade desigual.
4. **Física:** objetos com peso (aceleração da gravidade na queda, aperto com a sombra fechando), desfoque de lente e de movimento.
5. **Teatro assumido:** o "30 segundos" que dura 44; a palavra digitada com erro e corrigida.
6. **Pausa de verdade:** **uma** pausa de 0,4–0,6 s antes da frase mais importante.

> ⚠️ **Não force erro.** O sinal humano é a **decisão com motivo**, não a sujeira. Um erro sem motivo é só erro.

---

## 4. Como checar (rápido)

1. Rode a [auditoria pesada](../ferramentas/auditoria/README.md). Ela mede as regras G1–G9:

| Regra | O que mede |
|---|---|
| G2 | preto puro |
| G3 | trecho parado |
| G5 | cores vivas |
| G6 | tela clara |
| G7 | eventos/s |
| G9 | fundo plano |

2. Ponha **3 quadros seus ao lado de 3 quadros do perfil antigo**. Se dá para confundir, volta.
3. Ponha os mesmos 3 quadros ao lado da referência mais próxima (a folha lado a lado da auditoria). Se o seu parece de outro "nível", volta.
4. Passe a lista IA-01 a IA-30. Qualquer sinal presente tem de ter justificativa escrita na ficha de produção.

---

### ✅ Critério de pronto
- [x] A anti-referência (perfil antigo, FONTE-007) está medida e traduzida em "como a ÓRBITA faria".
- [x] 30 sinais de "cara de IA" com antídoto numérico e prova nas referências.
- [x] Sinais de mão humana documentados como princípio, não como gesto a copiar.
- [x] Checagem ligada à auditoria pesada.
- [ ] Revisar a lista depois dos 10 primeiros posts novos, com dados do [Laboratório](../11-laboratorio/02-post-mortem.md).
