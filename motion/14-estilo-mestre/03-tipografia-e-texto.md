# 🎨 Tipografia e Texto

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** Definir **como o texto aparece** num motion da OpenMind: quais famílias, quais pesos, que tamanho, quantas palavras, onde, com que volume e com qual cor. Tudo medido nas referências e já instalado no motor.
> **Depende de:** [DNA Visual](01-dna-visual.md) · [DNA de Movimento](02-dna-de-movimento.md) (entrada e saída de texto) · [Sistema de Cores](10-sistema-de-cores.md) · [Brand Bible](../02-marca-visual/01-brand-bible.md) · **Alimenta:** [Texto cinético e legendas](../03-motion-system/02-texto-cinetico-e-legendas.md) · [Templates](templates/README.md) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) · [Fontes do motor](../ferramentas/motor/fontes/README.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. A tese

> **A hierarquia vem do peso e do tamanho, não da cor.** Uma palavra pequena e leve dá o contexto; uma palavra 2,5–4× maior e pesada dá o sentido; **uma** palavra por frase pode acender no acento. Todo texto de destaque tem volume (estilo de camada), e cada estilo tipográfico tem **um papel fixo** no vídeo inteiro.

---

## 1. As 14 leis tipográficas

| # | Lei | Número | Fonte |
|---|---|---|---|
| T-01 | **No máximo 3 estilos por vídeo, cada um com papel fixo** (voz/dado; contexto/sentido; fala/ideia/conectivo) | o papel nunca troca no meio do vídeo | V03, V06, V07, V16 |
| T-02 | **Contraste de peso na mesma frase**: Regular/Light no contexto, ExtraBold/Black no sentido | a palavra-sentido é **2,5–4×** maior | V04A, V10, V11 |
| T-03 | **A palavra de sentido ganha UMA marca**: maior **ou** colorida **ou** em outra família | nunca as três ao mesmo tempo | V07, V16 |
| T-04 | **1 palavra colorida por frase**, no máximo | a frase inteira nunca fica colorida | V09, V10, V11 |
| T-05 | **Minúsculas dominam** | caixa-alta só em rótulo, dado, número de seção ou título-golpe | V04B, V09, V10, V11 |
| T-06 | **Tracking negativo no display** | −1,5 % a −3 % (−0,015 a −0,03 em); positivo (+4 a +12 %) só em rótulo e dado | V03, V07 |
| T-07 | **≤ 2 linhas e ≤ 6 palavras por linha** | ≈ 5 palavras visíveis é o normal; ≤ 7 no total | V03, V09, V16 |
| T-08 | **Centro óptico** | o bloco de texto vive em y 42–57 % (≈ 800–1100 px) | V03, V09 |
| T-09 | **Zona fixa de título** | o olho aprende onde ler; o título volta sempre à mesma faixa | V15, V16 |
| T-10 | **Zona segura** | nada essencial fora de x 60–940 · y 250–1500; só a palavra final do M5 pode vazar até x 1040 | [Specs](../07-producao/02-specs-instagram-e-render.md) |
| T-11 | **Texto antes da sílaba** | entra 0–100 ms antes de ser dito; nunca depois | V10, V16 |
| T-12 | **Todo título tem volume** | estilo de camada do AE (sombra + extrusão + bisel), presets do kit | V11 (lição L04) |
| T-13 | **Números viram algarismo e ganham 3D** | "10.000", não "10 mil"; contador extrudado | V08, V11 |
| T-14 | **Contraste mínimo** | ≥ 4,5:1; 3:1 só para texto ≥ 60 px em peso ≥ 700 (ou ≥ 120 px com extrusão) | WCAG + V09/V11 |

---

## 2. O sistema de cada referência (medido)

| Vídeo | Sistema | Regra que dá a cara |
|---|---|---|
| **V03** | neo-grotesca SemiBold 600 (sentence case, tracking ≈ −1,5 %, entrelinha ≈ 1,12) + mono caixa-alta só para dado | 1 família para a voz + 1 mono para dado; ≤ 7 palavras; cap ≈ 10 % da altura |
| **V04A** | condensada Light (kicker) × Black (golpe, minúsculas, −3 %) × script (1 palavra "humana") | a palavra que carrega o sentido é 3–4× maior |
| **V04B** | sans geométrica arredondada Black em minúsculas, corpo ≈ 340 px | 1 palavra por quadro; a última vaza o quadro; pontuação desenhada |
| **V06** | itálica condensada (identidade) + grotesca Regular (fala) + pixel com extrusão (promessa) + Black (golpe) | a fonte muda quando o **papel** da palavra muda |
| **V09** | geométrica ExtraBold (cap 60–120) + condensada Bold só no nome do método | ≤ 2 linhas; 1 palavra colorida; "você" gigante em turquesa |
| **V10** | linha 1 Regular 400 (contexto) + linha 2 Bold 700 (sentido); Black só no título-golpe | **2 pesos na mesma frase**; minúsculas; 1 palavra no acento |
| **V11** | geométrica Regular pequena (≈ 40 % do golpe) + ExtraBold grande; números extrudados; Bold Itálico só nas pílulas | itálico = ação; palavras coloridas com extrusão (salva o verde de 1,49:1) |
| **V15** | 1 família, 1 peso, 1 cor, contorno 4–5 px | hierarquia pela **posição** (topo = conceito, meio = métrica, peito = fala) |
| **V16** | condensada pesada caixa-alta (o que a voz diz) + sans bold em frase normal (o que a UI contém) | linha 2 = payoff no acento; título : UI ≈ 3 : 1 |
| **V07** | sans Heavy (fala) + Black rugosa caixa-alta (ideia) + serifada romana pequena (conectivo) | a família diz o papel; pilha com entrelinha 0,75–0,85 |

---

## 3. As 12 combinações tipográficas (TC)

> TC01–TC06 são observadas nas referências. TC07–TC12 são as combinações da OpenMind, **uma por mundo**, com as fontes já instaladas no motor ([fontes/](../ferramentas/motor/fontes/README.md), todas OFL 1.1).

### 3.1 Observadas
| ID | Combinação | Regra | Ref. |
|---|---|---|---|
| TC01 | condensada pesada CAIXA-ALTA + sans bold em frase normal | linha 2 = payoff; ≤ 2 linhas; título : UI ≈ 3 : 1 | V16 |
| TC02 | geométrica bold única com contorno | hierarquia pela posição; caixa-baixa com "+" | V15 |
| TC03 | três vozes: Heavy (fala) + Black rugosa (ideia) + serifada (conectivo) | a palavra de sentido é a maior da pilha | V07 |
| TC04 | lock-up de cartaz: serifada pequena presa às pontas + caixa-alta gigante | as serifadas ficam nas bordas da largura da caixa-alta | V07 |
| TC05 | pilha falada com entrelinha negativa | 2–5 linhas, entrelinha 0,75–0,85, tamanho variando 64 → 162 px | V07 |
| TC06 | contorno com preenchimento na silhueta | depois de um rack focus; texto "atrás" do objeto | V07 |

### 3.2 Da OpenMind (o mundo decide a família)

| ID | Mundo | Família e pesos | Papéis e tamanhos (px @1080×1920) | Cores |
|---|---|---|---|---|
| **TC08** | **M1 · Gelo** | **Montserrat** 500 / 700 / 800 (+ 700 itálico nas pílulas) | contexto 40–48/500 · golpe 84–120/800 · número 3D 132–380/800 com bisel · pílula 46/700 itálico | tinta `#14161C` no gelo · `#F4F6FA` no escuro · acento só na palavra nova |
| **TC12** | **M2 · Halo** | **Inter Tight** 600 (uma voz só) | título de cena 76 (entrelinha 1,12, tracking −0,015 em) · apoio 40/600 | `#121619` no claro · `#F3F1EF` no escuro · acento em 1 palavra |
| **TC09** | **M3 · Brilho** | **Montserrat** 800 caixa de frase + 600/700 na UI | linha 1 = 72 · linha 2 (payoff) = 84 · tese gigante 150–170 nos respiros brancos · etiqueta 28/700 · cartão 34/700 | preto: `#F2FAF2` + acento com brilho · branco: `#08080A` |
| **TC11** | **M4 · Gradiente** | **Bricolage Grotesque** 400 (linha 1) + 700 (linha 2) | cap 48–60; a mistura de pesos substitui a mistura de cores | `#0E2A6B` no claro (12,4:1) · `#F4F8FF` no escuro |
| **TC07** | **M5 · Creme & Navy** | **Archivo Black** em minúsculas, 2 tamanhos | linha pequena 44 a 72 % de opacidade · palavra gigante 150–340 (autoajuste em 880 px; tracking −0,03 em; entrelinha 0,95) · gigante : pequena ≥ 3,4 : 1 | creme: `#121418` · navy: `#F5EEE3` · ouro só em 1 palavra |
| **TC10** | **M6 · Palco** | **Inter Tight** 300 (kicker) × 800 (golpe) + **Instrument Serif** itálico (virada) | kicker 44–56/300 · golpe 160–220/800 · serifa itálica ≈ 104 (altura x ≈ 45) | `#EDEDED` · palavra de virada e ponto final em lima (só no escuro) |
| **M0** | **Vidro OpenMind** (end card) | **Inter Display** 600–800 (a família da marca hoje; [PREENCHER: K22] se houver fonte oficial) | nome 64–84/700 · CTA 40–46/600 | `#F4F8FF` / `om.void` |

**Regras de uso:**
1. Escolha o mundo pelo [combo de cor](10-sistema-de-cores.md); a família vem junto.
2. **Não repita a combinação tipográfica em posts seguidos** ([Anti-repetição](11-motor-anti-repeticao.md)).
3. Fora do mundo, nenhuma família extra. A exceção é a mono para dado de sistema, que precisa de `[VALIDAR]` com a OpenMind.

---

## 4. Tamanhos e quantidades (tabela de bolso)

| Papel | Tamanho (px) | Peso | Caixa | Máximo |
|---|---|---|---|---|
| Palavra gigante (golpe) | 150–340 | 800–900 | minúsculas | 1–2 palavras |
| Título de cena | 76–120 | 700–800 | frase | 2 linhas × 6 palavras |
| Contexto / kicker | 40–56 | 300–500 | minúsculas | 1 linha |
| Número 3D (contador) | 132–380 | 800 | algarismos | 1 número |
| Rótulo de UI / pílula | 28–46 | 600–700 | frase (itálico = ação) | 3 palavras |
| Etiqueta / dado | 26–30 | 600–700 | CAIXA-ALTA +4 a +12 % | 2 palavras |
| Legenda de fala (se houver) | 44–56 | 700 | frase | 1 linha, sobre área escura |
| **Mínimo legível** | **≥ 40** (cap ≥ 28) | — | — | nada menor que isso carrega sentido |

**Tempo de leitura:** ≥ 1,2 s por linha curta e ≈ 3–4 palavras por segundo em vídeo sem locução. Uma frase que some antes de ser lida é erro, não ritmo.

---

## 5. Volume: o estilo de camada por papel

Todo texto de destaque passa pelo `aefx` (sombras → extrusão → face em degradê → Bevel & Emboss), com os presets do kit ajustados contra o V11 ([`estilos.json`](../ferramentas/motor/estilos.json)):

| Papel | Preset | Mundo |
|---|---|---|
| título no claro | `titulo-navy` | M1, M2, M4 |
| título no escuro | `titulo-claro-no-escuro` | escuros tingidos |
| pergunta do gancho | `pergunta` | M1 |
| palavra-chave quente (dor, alerta) | `palavra-chave-quente` | M1, M2 |
| palavra-chave fria (produto) | `palavra-chave-fria` | M1, M4 |
| palavra no escuro com glow | `palavra-no-escuro` | escuros tingidos |
| número 3D | `numero-3d` · `numero-3d-denso` | todos |
| rótulo de botão / pílula | `rotulo-botao` · `rotulo-pilula` | UI |
| texto de apoio | `apoio` | todos |
| alerta fino | `alerta-fino` | M1, M2 |

Para trocar a cor mantendo o volume: `cor: [r, g, b]` no texto (usa `recolorir()` por dentro; a extrusão escurece junto, ×0,62). Detalhes em [Efeitos AE → código](14-efeitos-after-effects.md).

---

## 6. Detalhes que separam profissional de amador

- **Pontuação desenhada:** reticências que entram uma a uma (V11), vírgula/apóstrofo maior que a altura x colado à palavra (V04B), ponto final no acento (M6).
- **Números:** algarismos com separador de milhar ("10.000"), sinal colado ("−44"), unidade menor e mais leve ("11 horas": "11" 3D gigante, "horas" Regular).
- **Quebra de linha pelo sentido:** nunca deixar artigo ou preposição sozinho no fim da linha ("de", "a", "o").
- **Palavras longas no M5:** hifenizar pelo sentido ("auto-/mático"), nunca reduzir a fonte da palavra-golpe.
- **Itálico = ação** (pílulas de verbo, V11). Serifa itálica = virada ("não é preço, é *valor*").
- **Texto atrás do objeto:** no palco (M6) e no gelo com objeto-herói, a palavra gigante pode ficar atrás do objeto (profundidade).
- **Sem sublinhado decorativo, sem palavra-fantasma em todo post, sem mistura aleatória de pesos** (vícios do perfil antigo, ver [Anti-cara-de-IA](12-anti-cara-de-ia.md)).

---

## 7. No motor

```js
// sempre via L.font (escolhe o arquivo do peso certo; ver fontes/README.md)
ctx.font = L.font(96, 800, 'Montserrat');
// texto com volume: estilo de camada do kit (o.fx = nome do preset; o.cor = [r,g,b] recolore mantendo o volume)
L.text(ctx, 'todo santo dia.', 540, 1000, { size: 120, weight: 800, fam: 'Montserrat', ls: -0.03, align: 'center', fx: 'palavra-no-escuro' });
```

- Na produção, passe o preset por um filtro de sombras-artefato do ajuste (sombras com |dx| ou |dy| ≥ 50 ou σ ≥ 39), como o `C.est(L, id)` da [OM-R000](../13-producoes/OM-R000-calibracao/motor/comum.js).

- `ls` é o tracking em fração do corpo (−0,03 = −3 %).
- Medir antes de posicionar: `L.measure(ctx, s, o)` e `L.largura(ctx, s, o)`; autoajuste da palavra gigante pela largura útil (880 px).
- **Nunca** `ctx.font = '800 96px Montserrat'` escrito à mão: a biblioteca de canvas não escolhe o peso (medido).

---

## 8. Checklist tipográfico (QC)

- [ ] ≤ 3 estilos no vídeo, cada um com papel fixo.
- [ ] A palavra de sentido tem **uma** marca (tamanho **ou** cor **ou** família).
- [ ] ≤ 2 linhas · ≤ 6 palavras por linha · ≤ 7 palavras na tela.
- [ ] Contexto e golpe com contraste de peso e tamanho 2,5–4×.
- [ ] Minúsculas no display; caixa-alta só em rótulo, dado ou número de seção.
- [ ] Tracking negativo no display.
- [ ] Todo título com estilo de camada.
- [ ] Nada menor que 40 px carregando sentido; contraste ≥ 4,5:1 (3:1 só no grande e bold).
- [ ] Texto entra 0–100 ms antes da sílaba e fica ≥ 1,2 s na tela.
- [ ] Família do mundo certa e diferente da do post anterior.

---

### ✅ Critério de pronto
- [x] 14 leis com número e fonte.
- [x] Sistema tipográfico de cada referência medido.
- [x] 12 combinações (6 observadas + 6 da OpenMind, uma por mundo) com fontes instaladas e licença OFL verificada.
- [x] Tabela de tamanhos, quantidades e tempo de leitura.
- [x] Presets de volume por papel e uso no motor.
- [ ] Fonte oficial da marca, se existir `[PREENCHER: K22]`.
- [ ] Mono para dado de sistema `[VALIDAR]`.
