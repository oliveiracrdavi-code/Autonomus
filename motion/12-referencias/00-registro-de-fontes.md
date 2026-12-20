# 🖼️ Registro de Fontes

> **Módulo:** 12 · Referências · **Status:** 🔵 Base pronta
> **Para que serve:** a memória de origem da ÓRBITA. Registra cada material que entrou na arquitetura: o que é, de onde veio, quando entrou e onde foi usado. Se não está aqui, não é fonte.
> **Depende de:** [Protocolo de Entrada](../00-comando/06-protocolo-de-entrada.md) · [Caixa de Entrada](../_entrada/README.md) · **Alimenta:** [Decisões & Changelog](../00-comando/05-decisoes-e-changelog.md) · [Galeria do Prompt Base](01-galeria-prompt-base.md) · [Estilo Mestre](../14-estilo-mestre/README.md) · todos os módulos
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

---

## Como registrar
1. O próximo ID livre é **FONTE-005**. Vídeos de referência ganham também IDs `V##`; o próximo livre é **V17**.
2. Preencha uma linha no resumo e uma ficha abaixo: o quê, de onde, quando, como foi obtido, o que gerou e onde foi usado.
3. Material com fatos que envelhecem, como regras do Instagram, ganha a data de verificação e é reverificado a cada **90 dias**.

## Resumo

| ID | Recebido | Tipo | O que é | Status | Gerou / usado em |
|---|---|---|---|---|---|
| FONTE-001 | 2026-12-19 | Google Doc (prompts + imagens) | "PremiumAnimationsZaneHoyer": 6 prompts de motion premium + 10 imagens de referência | ✅ Integrada | [Fábrica de Prompts](../06-fabrica-de-prompts/README.md) · [Galeria](01-galeria-prompt-base.md) · Motion System |
| FONTE-002 | 2026-12-19 | Arquivo de marca | Logo OpenMind em vidro azul (PNG) | ✅ Integrada · ⚠️ falta versão com alpha | [Brand Bible](../02-marca-visual/01-brand-bible.md) · [Universo 3D](../02-marca-visual/02-universo-3d.md) |
| FONTE-003 | 2026-12-19 | Pesquisa web | Regras e sinais atuais do Instagram (Reels, métricas, formatos, zonas seguras) | ✅ Integrada · reverificar em 2027-03-19 | [Algoritmo](../04-motor-viral/05-algoritmo-instagram.md) · [Specs](../07-producao/02-specs-instagram-e-render.md) |
| FONTE-004 | 2026-12-19 | 16 vídeos (gravações de tela de Reels) | Aulas de viralização + peças de motion design de referência | ✅ Integrada | [Estilo Mestre](../14-estilo-mestre/README.md) (16 dossiês + DNA) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) |
| FONTE-005 | — | [PREENCHER] | [PREENCHER: próximo material] | ⏳ | — |

---

## FONTE-001 · Google Doc "PremiumAnimationsZaneHoyer"
- **Link:** https://docs.google.com/document/d/1HmqYlYnAoW2mLAmz779YwM4K91ZQjF0Vh2UhfOi7KpM
- **Autoria:** o título do documento sugere Zane Hoyer [VERIFICAR]. As marcas das imagens (Lumora, zanebrain, bluebud) são fictícias e servem de exemplo.
- **Como foi obtido (2026-12-19):** exportação pública do Google Docs em texto (36 KB) e em HTML zipado com as imagens (20 MB). Não havia conector de Drive.
- **Conteúdo:** 6 prompts (P1–P6) + 10 imagens (2 por prompt; P6, de som, não tem imagem).
- **O que gerou:**
  - [`06-fabrica-de-prompts/base/P1…P6`](../06-fabrica-de-prompts/README.md): textos originais preservados palavra por palavra (linhas 1–61, 71–114, 126–192, 202–275, 287–354 e 357–362 do `.txt`);
  - [`assets/referencias-prompt-base/`](01-galeria-prompt-base.md): as 10 imagens convertidas de PNG para JPEG q92 na resolução cheia, 2,5 MB no total. O alpha residual, só nas 2 últimas linhas de 4 imagens, foi descartado.

| Imagem no doc | Arquivo | Prompt |
|---|---|---|
| image3 | `P1-ref-a-lumora-dark-phones.jpg` | P1 |
| image8 | `P1-ref-b-lumora-light-widgets.jpg` | P1 |
| image4 | `P2-ref-a-zanebrain-globe-search.jpg` | P2 |
| image7 | `P2-ref-b-zanebrain-task-cards.jpg` | P2 |
| image1 | `P3-ref-a-bluebud-cloud-sync.jpg` | P3 |
| image10 | `P3-ref-b-bluebud-knot-automation.jpg` | P3 |
| image6 | `P4-ref-a-talking-inbox-zero.jpg` | P4 |
| image9 | `P4-ref-b-3d-automate-knot.jpg` | P4 |
| image2 | `P5-ref-a-talking-sell-first.jpg` | P5 |
| image5 | `P5-ref-b-3d-reinvest-coins.jpg` | P5 |

## FONTE-002 · Logo OpenMind
- **Arquivo:** `Logotipo OpenMind em Vidro Azul.png`, na raiz do repositório. Enviado pelo dono.
- **Diagnóstico (2026-12-19):** RGB, 1695×928 px, **sem canal alpha**. O xadrez de "transparência" está desenhado no fundo, com pixels alternando 254/230.
- **Paleta medida** (pixels saturados): #4F93F5, #4C7EDF, #A4CEFC, #2364D5, #88B6F7, #3178E6, #719DEC, #114BC2. Deu origem aos tokens `om.*`.
- **Pendência:** PNG com alpha real ≥ 4K, SVG, versão só-símbolo e versão monocromática ([Inventário](../02-marca-visual/03-inventario-de-assets.md)).

## FONTE-003 · Pesquisa: Instagram em dez/2026
Verificado por busca na web em **2026-12-19**. Reverificar em **2027-03-19**.

| Fato | Confiança | Fontes | Usado em |
|---|---|---|---|
| Sinais de ranking mais importantes dos Reels: **tempo assistido, curtidas por alcance e envios por alcance**. Curtidas pesam um pouco mais para seguidores, envios para não seguidores. Não há multiplicadores oficiais | Alta (fala do head do Instagram, jan/2025) | [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/) · [Search Engine Journal](https://searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389) | [Algoritmo](../04-motor-viral/05-algoritmo-instagram.md) |
| **Skip rate**: % de views que pulam nos 3 primeiros segundos. Gráfico de **retenção** por Reel (fim de 2025) | Alta | [Social Media Today](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/) · [Metricool](https://metricool.com/instagram-reel-analytics/) | [Retenção](../04-motor-viral/04-arquitetura-de-retencao.md) · [KPIs](../11-laboratorio/01-kpis-e-metas.md) |
| **Views** como métrica principal. **Trial Reels**, com suporte na API desde dez/2025 | Alta | [Meta for Developers (03/12/2025)](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/) | [Testes](../11-laboratorio/03-testes-e-hall-da-fama.md) |
| Grade do perfil em **3:4**: o feed mostra o recorte central 3:4 (jan/2025); fotos nativas 3:4 desde mai/2025 | Alta | [9to5Mac](https://9to5mac.com/2025/05/29/instagram-changes-standard-photo-aspect-ratio/) · [Kapwing](https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/) · [Buffer](https://buffer.com/resources/instagram-grid/) | [Specs](../07-producao/02-specs-instagram-e-render.md) |
| Personalização do feed de Reels pelo usuário ("Your Algorithm", dez/2025) | Média | [Inquirer USA](https://usa.inquirer.net/188397/instagrams-reels-personalization) · [Later](https://later.com/blog/instagram-reels-algorithm/) · [Fanpage Karma](https://www.fanpagekarma.com/insights/the-instagram-algorithm-2026-how-to-adapt-your-strategy/) | [Algoritmo](../04-motor-viral/05-algoritmo-instagram.md) |
| Zonas seguras de Reels. Guia de anúncios: topo 14%, base 35%, laterais 6%. Padrão ÓRBITA: topo 250 px, base 420 px, esquerda 60 px, direita 140 px | Média · [VERIFICAR] no app | [Socialync](https://www.socialync.io/tools/safe-zones/instagram-reels) · [AdaptlyPost](https://adaptlypost.com/en/blog/social-media-safe-zones-2026-complete-guide) | [Specs](../07-producao/02-specs-instagram-e-render.md) |
| Limite de **5 hashtags** por post, relatado em guias de 2025–2026 | Baixa · [VERIFICAR] no app | guias de terceiros | [Legenda & Hashtags](../05-roteiro-e-copy/02-legenda-seo-e-hashtags.md) |

Outras leituras de apoio: [Sprout Social](https://sproutsocial.com/insights/Instagram-algorithm/) · [SocialPilot](https://www.socialpilot.co/blog/instagram-reels-algorithm).

## FONTE-004 · 16 vídeos de referência (gravações de tela de Reels)
- **Recebido:** 2026-12-19, enviado pelo dono na conversa. As gravações são de 17 e 18/12/2026.
- **O que são:** gravações de tela do app do Instagram, com Reels de criadores (públicos). Dois grupos:
  1. **Aulas** de viralização, ganchos, retenção, edição, design e venda;
  2. **Peças de motion design** (anúncios e showcases), cujo estilo o dono pediu para adotar por completo.
- **Processamento:** [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md): **10.710 frames** (1 a cada 50 ms), transcrição com tempo por palavra (Whisper large-v3-turbo), métricas de ritmo e cor e contact sheets. Depois, dossiê completo de cada vídeo.
- **Originais:** fora do git (~240 MB). Guardar em [PREENCHER: pasta do Drive]. No repositório ficam os frames-chave em `assets/referencias-videos/` (uso interno de estudo: não publicar).
- **Pedido do dono (resumo fiel):** extrair absolutamente tudo, documentar cada vídeo para a IA reproduzir no mesmo padrão, adotar o estilo por completo para a OpenMind e nenhum vídeo simples.

<!-- TABELA-FONTE-004 -->

---
### ✅ Critério de pronto
- [x] FONTE-001 a FONTE-004 registradas
- [ ] Originais da FONTE-004 guardados no Drive e link anotado
- [ ] FONTE-003 reverificada em 2027-03-19
