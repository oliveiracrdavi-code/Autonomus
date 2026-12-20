# ⚙️ OM-05 · Carrossel, Capa & Stills (reaproveitando os style frames)

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** multiplicar cada produção — os 6 style frames aprovados no Gate 2 viram carrossel, capa do Reel e teaser de Stories, sem refazer o trabalho criativo.
> **Depende de:** [OM-00 · Camada de Marca](OM-00-camada-de-marca.md), [OM-06 · Estilo Mestre](OM-06-camada-estilo-mestre.md), [OM-01](OM-01-reel-talking-head.md), [OM-02](OM-02-reel-full-3d.md), [OM-03](OM-03-launch-film.md), [Specs Instagram & Render](../../07-producao/02-specs-instagram-e-render.md) · **Alimenta:** [Calendário Editorial](../../09-distribuicao/01-calendario-editorial.md), [Legenda, SEO & Hashtags](../../05-roteiro-e-copy/02-legenda-seo-e-hashtags.md), [Playbook de Publicação](../../09-distribuicao/02-playbook-de-publicacao.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

> 💡 **Regra de multiplicação:** 1 produção aprovada = 1 Reel + 1 carrossel + 1 capa + 1 teaser de Stories. O carrossel sai ~1–3 dias depois do Reel e reforça o mesmo tema [VALIDAR].

## 🎯 Quando usar / quando não usar

| ✅ Use quando | ❌ Não use quando |
|---|---|
| Uma produção passou no Gate 2 (6 style frames aprovados) | Os frames ainda não foram aprovados |
| Você quer saves e compartilhamentos (lista, framework, passo a passo) | O conteúdo só funciona em movimento (o carrossel ficaria vazio) |
| Precisa da capa do Reel ou de um teaser para Stories | — |

## 🚀 Como usar em 3 passos

1. **Preencha a ficha** (produção de origem, formato, CTA final).
2. **No Claude Code deste repositório**, diga: *"Leia OM-00 + OM-06 + OM-05 e gere o carrossel, a capa e o teaser da produção OM-R00X"*.
3. **Aprove a contact sheet** dos slides + capa + teaser antes de agendar.

## 📝 Ficha de entrada

| Campo | Valor | Quem responde |
|---|---|---|
| Produção de origem | OM-R[PREENCHER: nº] (6 stills aprovados no Gate 2) | [Produções](../../13-producoes/README.md) |
| ID do carrossel | OM-C[PREENCHER: nº] | [Produções](../../13-producoes/README.md) |
| Formato | Padrão 4:5 · 1080×1350 · ou 3:4 · 1080×1440 [VERIFICAR] | [Specs Instagram & Render](../../07-producao/02-specs-instagram-e-render.md) |
| Nº de slides | Padrão 6 (o Instagram aceita até 20 [VERIFICAR]) | — |
| Objetivo | [PREENCHER: salvar / compartilhar / comentar palavra-chave] | [Pilares & Mix](../../04-motor-viral/01-pilares-e-mix.md) |
| CTA do último slide | [PREENCHER] | [CTAs, DM & Atribuição](../../10-vendas/02-ctas-dm-e-atribuicao.md) |
| Legenda do post | [PREENCHER] | [Legenda, SEO & Hashtags](../../05-roteiro-e-copy/02-legenda-seo-e-hashtags.md) |

### Estrutura padrão do carrossel

| Slide | Função | Conteúdo | Origem |
|---|---|---|---|
| 1 | Gancho | Palavra gigante + objeto-herói; a promessa do carrossel | Style frame 1 |
| 2 | Ideia 1 | Uma frase curta + objeto/UI do shot | Style frame 2 |
| 3 | Ideia 2 | Uma frase curta + objeto/UI do shot | Style frame 3 |
| 4 | Ideia 3 | Uma frase curta + objeto/UI do shot | Style frame 4 |
| 5 | Virada / prova | A frase que fecha o raciocínio | Style frame 5 |
| 6 | CTA | "Salva pra consultar depois" / "Manda pra quem precisa ver" / "Comenta PALAVRA" + orbe OpenMind | Style frame 6 |

### Regras de recomposição

| Regra | Detalhe |
|---|---|
| Nunca crop cego | Re-renderize o layout em CSS 1080×1350 × deviceScaleFactor 2 (= 2160×2700) e exporte 1080×1350 |
| Texto maior que no vídeo | Slide é visto em tamanho de feed, não tela cheia: texto ligeiramente maior [VALIDAR] |
| Margens | 80 px em todos os lados [VALIDAR]; na grade do perfil o 4:5 é recortado ao centro em 3:4 (~34 px por lado) |
| Momento do frame | Escolha o t em que tudo já aterrissou: sem motion blur, sem elemento pela metade; grain leve ou desligado sobre o texto |
| Continuidade | Numeração "01/06" em label caixa-alta espaçado `om.glow`; o anel orbital ou um feixe de luz atravessa a borda entre slides para puxar o swipe [VALIDAR] |
| Uma ideia por slide | Nenhum parágrafo; PT-BR revisado; nenhum dado inventado |

### Outras peças

| Peça | Formato | Regra |
|---|---|---|
| Capa do Reel | 1080×1920 | Do frame do gancho; palavra gigante e orbe inteiros no miolo central 3:4 (y ≈ 240–1680), nada crítico fora dele |
| Teaser de Stories | 1080×1920 | Melhor still + área livre para sticker de link/menção, dentro das zonas seguras de Stories ([Specs](../../07-producao/02-specs-instagram-e-render.md)) [VERIFICAR] |

## 📋 PROMPT — copie

```text
Aplique a CAMADA DE MARCA OpenMind (motion/06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) e a CAMADA DE ESTILO MESTRE (motion/06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md: densidade, ritmo, tipografia cinética e o Padrão "nada simples") e transforme os 6 style frames aprovados da produção OM-R___ (Gate 2) em peças estáticas, reaproveitando as mesmas cenas HTML/WebGL (window.SCENE.frame(t)) em vez de recortar imagens:

FICHA: [cole a ficha de entrada preenchida]

1. CARROSSEL. 6 slides em 4:5: CSS 1080×1350 com deviceScaleFactor 2 (= 2160×2700), exportados também em 1080×1350 [ou 3:4: 1080×1440]. Slide 1 = gancho (palavra gigante + objeto-herói); slides 2–5 = uma ideia por slide, tirada dos shots 2–5; slide 6 = CTA da ficha com o orbe OpenMind. Recomponha cada layout para o formato (nunca crop cego), com texto ligeiramente maior que no vídeo e margens de 80 px.
2. CONTINUIDADE. Numere os slides com label pequeno caixa-alta espaçado em om.glow (01/06 …). Faça o anel orbital ou um feixe de luz atravessar a borda entre slides consecutivos para puxar o swipe.
3. MOMENTO DO FRAME. Para cada slide, escolha o t em que tudo já aterrissou: sem motion blur, sem elemento pela metade, sem grain sujando o texto.
4. CAPA DO REEL. 1080×1920 a partir do frame do gancho, com a palavra gigante e o orbe inteiros no miolo central 3:4 (y ≈ 240–1680).
5. TEASER DE STORIES. 1080×1920 com o melhor still e área livre para o sticker de link/menção dentro das zonas seguras de Stories.
6. TEXTO. Português do Brasil revisado; uma ideia por slide; nenhum parágrafo; nenhum número de resultado inventado.

RENDER: Playwright com deviceScaleFactor 2 e page.screenshot por slide em PNG; exporte JPEG q95 em 1080 px de largura para upload. Nomes: OM-C___-slide-01.jpg … OM-C___-slide-06.jpg, OM-R___-capa.jpg, OM-R___-story-teaser.jpg.
ENTREGAS: contact sheet dos 6 slides + capa + teaser → aguarde aprovação antes de publicar.
```

### Snippet de render de still (Playwright já vem instalado neste ambiente)

```js
// render-still.js — uso: node render-still.js http://localhost:8080/cena-01.html 1.8 slide-01.png
const { chromium } = require('playwright'); // nunca rode "playwright install"
(async () => {
  const [url, t, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.evaluate(async (t) => { await window.SCENE.frame(Number(t)); }, t); // frame(t) desenha tudo a partir de t
  await page.screenshot({ path: out });
  await browser.close();
})();
```

```bash
# PNG 2160×2700 → JPEG 1080×1350 q95 para upload
python3 -c "from PIL import Image; im=Image.open('slide-01.png').convert('RGB'); im.resize((1080,1350), Image.LANCZOS).save('OM-C001-slide-01.jpg', quality=95)"
```

## 🧳 Versão autocontida (fora do repositório)

1. Cole o bloco de prompt do [OM-00 · Camada de Marca](OM-00-camada-de-marca.md).
   - Logo depois, o bloco da [OM-06 · Camada de Estilo Mestre](OM-06-camada-estilo-mestre.md).
2. Anexe os 6 style frames aprovados (PNG 4K) e a logo oficial.
3. Cole o bloco acima; sem acesso às cenas HTML, peça **recomposição** dos elementos sobre o fundo estendido — nunca só recorte.

## 🔎 Checklist pós-render

Itens visuais do [Checklist de QC](../../08-qualidade/02-checklist-qc.md), mais:

- [ ] Slide 1 lê como gancho em menos de 1 segundo no tamanho de feed
- [ ] Nenhum texto fora das margens de 80 px nem do recorte 3:4 da grade
- [ ] Nenhum elemento com motion blur ou pela metade nos stills
- [ ] Capa: palavra gigante e orbe inteiros no miolo central 3:4
- [ ] Ortografia PT-BR revisada em todos os slides

## 🗂️ Histórico de versões

| Versão | Data | Mudança | Autor |
|---|---|---|---|
| v1 | 2026-12-19 | Criação: carrossel, capa e teaser a partir dos style frames | Claude |

---
### ✅ Critério de pronto
- [ ] Formato padrão (4:5 ou 3:4) confirmado no app e em [Specs Instagram & Render](../../07-producao/02-specs-instagram-e-render.md)
- [ ] Regras de texto maior, margens e continuidade entre slides validadas
- [ ] Primeiro carrossel derivado de um Reel publicado e medido em [KPIs & Metas](../../11-laboratorio/01-kpis-e-metas.md)
- [ ] Regra de multiplicação (1 produção = 4 peças) incorporada ao [Calendário Editorial](../../09-distribuicao/01-calendario-editorial.md)
