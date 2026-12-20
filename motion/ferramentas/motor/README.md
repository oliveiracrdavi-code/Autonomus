# ⚙️ Motor ÓRBITA: composição quadro a quadro no padrão After Effects

> **Módulo:** Ferramentas · Motor · **Status:** 🔵 Base pronta (testado na [OM-R000](../../13-producoes/OM-R000-calibracao/ficha-de-producao.md))
> **Para que serve:** renderizar vídeos da OpenMind com o acabamento das referências de motion puro: texto com estilos de camada do AE (bisel, extrusão, sombra de contato + sombra longa), objetos 3D físicos, mundos de luz, câmera viva e motion blur de verdade. Substitui os mockups em HTML chapado, que o dono reprovou ("horríveis").
> **Depende de:** [kit de engenharia reversa do dono (FONTE-008)](../../12-referencias/00-registro-de-fontes.md#fonte-008--kit-de-engenharia-reversa-do-v11) · [logos oficiais (FONTE-009)](../../assets/marca/logos/) · **Alimenta:** [Auditoria pesada](../auditoria/README.md) · [Método do vídeo viral](../../14-estilo-mestre/15-metodo-do-video-viral.md) · [Efeitos AE → código](../../14-estilo-mestre/14-efeitos-after-effects.md) · todas as produções
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-20

---

## 1. De onde vem
O dono mandou o "documentário" de um motion que viralizou: um kit que recria o V11 **quadro a quadro** e mede o original (PSNR 21,5 / SSIM 0,89 na versão final do kit). O motor é a porta revisada desse kit (`lib.js`, `fx.js`, `render.js`, `cursor.js`) para o espaço nativo do Reel (**1080 × 1920**). Os parâmetros dos estilos de camada foram **ajustados por mínimos quadrados contra o V11** no kit. Daqui só levamos números de técnica (luz, sombra, bisel), nunca pixels, texto ou marca da referência.

| Arquivo | O que faz |
|---|---|
| `lib.js` | biblioteca: keyframes, easings do AE, mola, texto, camadas fora da tela (blur, opacidade, modo, sombras do alfa), luz (`halo`), fundos (`bgLight`, `pontos`, `bgDark`), vinheta medida, grão, câmera, imagens |
| `aefx.js` | estilos de camada do AE reimplementados: sombras projetadas → extrusão → face em degradê → Bevel & Emboss "smooth". Vale para **texto** e para **formas** (pílulas, botões, balões) |
| `estilos.json` | 12 presets medidos no V11 (tabela na §4) |
| `render.js` | renderiza um projeto de cenas em PNG + MP4, em paralelo, com motion blur por amostragem do obturador |
| `cursor.js` | mão de cursor (apontando / agarrando) procedural, do kit |
| `blender/tecla.py` · `gerar_teclas.sh` | objeto 3D físico (tecla) no Cycles com alfa, com luz de estúdio ou já tingida do mundo escuro |
| `blender/orbe.py` | estudo de Orbe 3D em Cycles. **Não usar como logo:** a logo vem só dos PNGs oficiais |

## 2. Instalação (uma vez por máquina)
```bash
cd motion/ferramentas/motor && npm install          # @napi-rs/canvas (Skia); node_modules fica fora do git
# 3D (opcional, para objetos novos): Python 3.13 + bpy num venv próprio
python3 -m venv ~/bvenv && ~/bvenv/bin/pip install bpy
```
Fontes: Inter / Inter Display em `/usr/share/fonts/opentype/inter` (ou numa pasta `fontes/` ao lado do `lib.js`). Pesos 100–900 com itálico.

## 3. Um projeto
```
13-producoes/OM-R###-slug/motor/
  projeto.json            { "nome", "fps": 30, "total": 390, "grao": 0.028, "fundo": "#f2f2f4" }
  comum.js                utilidades da peça (fica FORA de cenas/: o render carrega como cena todo .js de lá)
  cenas/01-xxx.js         module.exports = { from, to, mb, shutter, z, preload(L, dir), draw(ctx, f, n, L) }
```
```bash
node motion/ferramentas/motor/render.js --projeto PASTA --frames 0,30,60-70 --out /tmp/teste   # quadros soltos para olhar
node motion/ferramentas/motor/render.js --projeto PASTA --workers 4 --mp4 saida.mp4             # vídeo inteiro
#   --escala 2 = master 2160 × 3840 (entrega do Instagram continua 1080 × 1920)
```
Molde completo e comentado: [OM-R000](../../13-producoes/OM-R000-calibracao/motor/).

## 4. Presets de estilo de camada (`estilos.json`, medidos no V11)
`L.text(ctx, 'texto', x, y, { size, weight, ls, fx: 'preset', cor: [r,g,b] })`. O preset guarda o tamanho em que foi medido (`ref`), e o motor escala sombras, bisel e extrusão por `size / ref`. `cor` recolore a face (mantém o degradê e escurece a extrusão).

| Preset | Papel | Assinatura |
|---|---|---|
| `titulo-navy` | título escuro sobre claro | bisel sutil, extrusão fina, sombra de contato + sombra longa suave |
| `titulo-claro-no-escuro` | título branco em mundo escuro | bisel fundo, contato forte |
| `pergunta` | abertura / contexto (peso médio) | volume discreto |
| `palavra-chave-quente` | palavra-sentido vermelha grande | bisel 0,026 em, contato + sombra longa deslocada |
| `palavra-chave-fria` | palavra-sentido azul | bisel mínimo, sombras suaves (recolorir com `cor: om.royal`) |
| `numero-3d` / `numero-3d-denso` | números gigantes | bisel largo (6,5 px a 290), extrusão |
| `palavra-no-escuro` | palavra colorida em mundo escuro | bisel médio, contato curto |
| `rotulo-botao` / `rotulo-pilula` | rótulo branco de botão | bisel fino, extrusão azul |
| `apoio` / `alerta-fino` | apoio escuro, alerta vermelho fino | volume discreto |

> ⚠️ Alguns presets têm uma sombra "de borda de ajuste": deslocamento ≥ 50 px ou σ ≥ 39 com opacidade < 0,1. É sobra do otimizador, não do design. Filtre antes de usar (o `comum.js` da OM-R000 faz isso em `est()`).

## 5. Regras de ouro (do kit + da OM-R000)
1. **`L.kf(t, [[t0, v0, 'ease'], [t1, v1]])`:** o easing vai na chave que **começa** o trecho; não existe 3º argumento. Padrão `io` = Easy Ease do AE. Entrada de texto nunca `lin`.
2. **Cortes secos em n,5:** `from: INI - 0.5`. Todas as amostras do obturador do quadro `INI` caem na cena nova. Com `from` inteiro, o quadro do corte mistura as duas cenas e borra.
3. **Motion blur:** amostras `mb` × obturador `shutter` (0,5 = 180°, padrão do AE; chicote/mergulho 0,9–1,0). **Movimento rápido pede ≥ 20 amostras.** Com 6–10, aparecem cópias em degrau. Use `mb` como função do quadro: muitas amostras só onde há movimento rápido.
4. **Anime pelo contexto, não pelo x/y do texto:** `ctx.translate(...)` + texto em (x, y) fixo. O cache do estilo de camada usa (texto, x, y, escala) e só a fração do deslocamento. Texto andando por x/y recalcula o estilo em todo quadro.
5. **Escala e opacidade vindas de `back`/`elastic`/mola passam por 0 e ficam negativas:** limiar `> 1e-3` antes de desenhar. Escala ~0 faz o estilo de camada estourar a memória.
6. **Cor de fundo em lista `[r, g, b]` é aceita** por `bgLight`/`bgDark`. Até 2026-12-20, uma lista caía no `fillStyle` anterior e o "mundo escuro" saía claro.
7. **Nunca preto absoluto** em mundo escuro: base tingida (ex.: `[17, 5, 8]` vermelho, `[6, 9, 22]` navy) + luzes gaussianas em `lighter` + vinheta dupla.
8. **O quadro 1 já tem conteúdo** (palavra e/ou objeto). Na OM-R000 a tecla nasce no meio da queda, não fora da tela.
9. **Objeto que entra no vidro passa POR TRÁS:** desenhe a parte final do trajeto antes da Orbe (ela é opaca e "engole").
10. **Corte casado (match cut):** a pose final da cena A = pose inicial da cena B (posição, raio, escala de câmera, ponto de luz). Na troca, a imagem que entra vai **inteira por baixo** e a que sai some por cima. Duas camadas meio transparentes deixam o fundo vazar.

## 6. 3D físico (Blender)
`blender/tecla.py`: corpo com perfil de tecla, bisel só nas arestas duras (subdivisão vira "almofada"), rótulo em relevo, plástico com verniz, câmera **ortográfica** (casa com o espaço 2D), PNG RGBA 16 bits.
```bash
~/bvenv/bin/python -I blender/tecla.py --rotulo C --cor branca --res 1100 --amostras 128 --saida tecla_C.png
~/bvenv/bin/python -I blender/tecla.py --rotulo V --rot=-15,30,40 --clima escuro-vermelho --saida chuva.png   # rot negativa: use --rot=
bash blender/gerar_teclas.sh ~/bvenv/bin/python      # todos os sprites da OM-R000 (~2 min em 4 núcleos)
```
**Clima:** objeto que vai para um mundo escuro é renderizado com a luz desse mundo (`--clima escuro-vermelho|escuro-azul`). Tingir depois no 2D fica falso.

## 7. Desempenho (CPU, 4 núcleos)
- Quadro típico: 1–3 s. Quadro com 22 amostras e câmera em zoom rápido: 10–25 s (o estilo de camada é recalculado em cada escala).
- A OM-R000 inteira (390 quadros) leva ~40 min com `--workers 4`. Para iterar, renderize **quadros soltos**; o vídeo inteiro só no fim.
- Próximas otimizações [VALIDAR]: grade de pontos pré-renderizada em textura; sombra de sprite pré-calculada por imagem.

### ✅ Critério de pronto
Um projeto novo renderiza com `render.js` sem erro, o MP4 sai em 1080 × 1920 a 30 fps e passa na [Auditoria pesada](../auditoria/README.md).
