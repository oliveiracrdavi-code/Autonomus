# 🎬 Stack & Setup

> **Módulo:** 07 · Produção · **Status:** 🔵 Base pronta
> **Para que serve:** diz qual ferramenta faz o quê, o que já está instalado nesta máquina, como preparar o primeiro render e como gravar um talking-head que o pipeline consegue recortar.
> **Depende de:** [Specs](02-specs-instagram-e-render.md) · [Aprendizados técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md) · **Alimenta:** [Pipeline](01-pipeline-e-aprovacoes.md) · [CLAUDE.md](../CLAUDE.md) · [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. A stack

Legenda: ✅ verificado nesta máquina em 2026-12-19 · ❌ ausente · 🔌 conectado à conta · ⏳ a definir

| Função | Ferramenta | Status | Observação |
|---|---|---|---|
| **Motor de render** (cenas em código) | Claude Code neste repositório + Playwright/Chromium headless + HTML/CSS + WebGL2 | ✅ | Abordagem dos prompts base: uma página HTML por cena, `window.SCENE.frame(t)`, captura a 2× (fonte: [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md), [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)) |
| GPU | **Não há.** WebGL2 roda por software (ANGLE + SwiftShader) | ✅ | Por isso valem as dicas de performance dos prompts: um shader pequeno por objeto, desenhado só no retângulo dele, e bloom em canvas reduzido |
| Máquina | 4 núcleos · 15 GB de RAM | ✅ | Renders longos rodam em segundo plano (P5) |
| Encode, montagem e áudio | ffmpeg 6.1.1 + ffprobe | ✅ | libx264, concat, ebur128 |
| Node.js | v22 | ✅ | `require('playwright')` funciona de qualquer pasta. **Nunca reinstale o Playwright** (outra versão não acha este Chromium) |
| Python | Python 3.13 + Pillow 13 + numpy 2.5 + pip 24 | ✅ | Contact sheets, paletas, composição de transições (P1) |
| Matting (recorte do apresentador) | OpenCV: GrabCut + guided filter | ❌ | `pip install opencv-contrib-python-headless` (o guided filter fica em `cv2.ximgproc`, que só vem no pacote *contrib*; não instale junto com `opencv-python-headless`) |
| Transcrição com timestamp por palavra | — | ❌ | **A:** o usuário exporta um SRT do editor [PREENCHER: qual editor]. **B:** faster-whisper, se a rede permitir baixar o modelo [VERIFICAR]. Nunca adivinhar as falas (fonte: [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md)) |
| Efeitos prontos no clipe do apresentador + página de revisão | HyperFrames by HeyGen | 🔌 | Efeitos sobre o clipe próprio (título atrás da pessoa, banner, cor se espalhando a partir de um toque) e uma página de compartilhamento com comentários por momento |
| Capas, carrosséis, ajustes rápidos | Canva | 🔌 | Capas 1080×1920 e carrosséis 4:5/3:4 a partir dos style frames ([OM-05](../06-fabrica-de-prompts/openmind/OM-05-carrossel-e-stills.md)) |
| Style frames e design system | Figma | 🔌 | Tokens de cor e tipo, layout de capas, revisão visual |
| Agendamento | Postiz | 🔌 | [VERIFICAR conexão com o Instagram da OpenMind] |
| Documentação extra | Notion | 🔌 | Opcional: a fonte da verdade é este repositório |
| Editor mobile | [PREENCHER: Instagram Edits / CapCut / outro] | ⏳ | Retoques finais no celular |
| Armazenamento de masters | [PREENCHER: Google Drive / Dropbox / outro + link] | ⏳ | Vídeos, WAV e footage **não** vão para o git |
| Automação de DM por palavra-chave | [PREENCHER: ferramenta] | ⏳ | Ver [CTAs, DM & atribuição](../10-vendas/02-ctas-dm-e-atribuicao.md) |
| SFX e músicas | [PREENCHER: bibliotecas + licenças] | ⏳ | Ver [Inventário de Assets](../02-marca-visual/03-inventario-de-assets.md) |

---

## 2. Setup do primeiro render (checklist)

- [ ] **Ferramentas respondendo**
```bash
ffmpeg -version | head -1 && node -v
python3 -c "import PIL, numpy; print('Pillow', PIL.__version__, '| numpy', numpy.__version__)"
```
- [ ] **WebGL2 no Chromium headless** (deve imprimir `WebGL2 ok` e `1080x1920x2`)
```bash
node -e "
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.setContent('<canvas id=\"c\"></canvas>');
  const ok = await p.evaluate(() => !!document.getElementById('c').getContext('webgl2'));
  const d = await p.evaluate(() => [innerWidth, innerHeight, devicePixelRatio].join('x'));
  console.log(ok ? 'WebGL2 ok' : 'sem WebGL2', d);
  await b.close();
})();"
```
- [ ] **Servidor local** (`file://` quebra texturas WebGL, conforme o P1)
```bash
cd motion/13-producoes/OM-R001-slug/cenas && python3 -m http.server 8765 --bind 127.0.0.1
# no Playwright: await page.goto('http://127.0.0.1:8765/shot01.html')
```
- [ ] **Fontes locais** (Inter Tight, Inter, Anton, Instrument Serif, todas OFL [VALIDAR]): baixar de fonts.google.com para `motion/assets/fontes/`, declarar com `@font-face` e esperar o carregamento antes de capturar cada frame:
```js
await page.evaluate(() => document.fonts.ready);   // sem isso, o 1º frame sai com fonte de fallback
```
- [ ] **OpenCV**, só quando houver talking-head: `pip install opencv-contrib-python-headless`
- [ ] **Teste de velocidade:** renderize 10 frames em resolução cheia e anote os segundos por frame na [ficha](../13-producoes/_TEMPLATE/ficha-de-producao.md). Essa é a base da estimativa de tempo do [Pipeline](01-pipeline-e-aprovacoes.md#5-tempo-de-render-avisar-antes-de-começar).

---

## 3. Esqueleto de uma cena (o contrato do motor)

```js
// cenas/shot01.html → <script>
window.SCENE = {
  duration: 2.5,                 // segundos do shot
  frame(t) {                     // define TODOS os estilos e transforms só a partir de t
    // sem setTimeout, sem requestAnimationFrame, sem Math.random() sem seed
  }
};
```
```js
// captura: para cada frame i → t = i / 30 → SCENE.frame(t) → screenshot JPEG
await page.evaluate(t => window.SCENE.frame(t), t);
await page.screenshot({ path: `../frames/shot01/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
```

Armadilhas já conhecidas: [Aprendizados técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md).

---

## 4. Quem faz o quê na stack

| Tarefa | Primeira opção | Alternativa |
|---|---|---|
| Reel full 3D / launch film | Motor de render (Claude Code) | — |
| Talking-head com palavra atrás + 3D orbitando | Motor de render + OpenCV | HyperFrames, para efeitos prontos sobre o clipe |
| Carrossel e capa | Style frames aprovados → Canva | Figma |
| Revisão com comentários por momento | Página do HyperFrames | Comentários na [ficha](../13-producoes/_TEMPLATE/ficha-de-producao.md) |
| Agendar e publicar | Postiz | Manual pelo app |

---

## 5. Guia de gravação talking-head

O pipeline recorta a pessoa sem modelo de IA, com GrabCut e priors espaciais. A gravação decide se o recorte fica limpo.

| Item | Padrão ÓRBITA | Por quê |
|---|---|---|
| Câmera | **Fixa no tripé**, sem zoom nem movimento | O P4 começa checando se a câmera é estática; matte e parallax dependem disso |
| Resolução / fps | **4K vertical a 30 fps** (mínimo 1080×1920 a 30 fps) | A saída é 2160×3840 a 30 fps, e o punch-in de ~1,9× do P5 precisa de sobra de resolução |
| Enquadramento | Cabeça no terço superior, com **espaço livre acima da cabeça** para a palavra gigante; corpo até a cintura ou os joelhos | O espaço livre costuma ser o headroom acima da cabeça (P5), e a palavra fica atrás da cabeça (P4, tipo A) |
| Fundo | Liso, escuro, a 1–2 m da pessoa, de cor **diferente da roupa e da cadeira** | O P4 manda manter elementos longe de coisas que o matte não separa, “such as a chair the same colour as the wall” |
| Luz | Key suave a ~45°, **contraluz** separando cabelo e ombros do fundo, fill fraco | Separação = matte limpo; o brilho azul atrás da pessoa entra na pós (P4) |
| Roupa | Lisa, sem listras finas nem estampa miúda, contrastando com o fundo | Evita moiré e falhas de recorte |
| Áudio | Microfone de lapela, sala silenciosa; gravar **3–5 s de silêncio** (room tone) no início | O áudio original volta intacto no final (P4) |
| Fala | Frases curtas com pausas, olhando para a lente, com gesto nas palavras de ênfase | O corte acontece nas pausas, e a ênfase cai no gesto (P5) |
| Takes | 2–3 versões do **gancho** | O gancho decide o vídeo |
| Envio | Arquivo original, nunca reenviado por app de mensagem | Compressão destrói o matte |

---
### ✅ Critério de pronto
- [ ] OpenCV instalado e GrabCut testado num clipe real da OpenMind
- [ ] Solução de transcrição definida (SRT do usuário ou faster-whisper testado)
- [ ] Fontes baixadas e carregando no Chromium (`document.fonts.ready`)
- [ ] Editor mobile, armazenamento de masters e automação de DM preenchidos
- [ ] Primeiro talking-head gravado seguindo o guia da seção 5
