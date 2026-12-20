# 🔬 Checklist de QC & Kill List

> **Módulo:** 08 · Qualidade · **Status:** 🔵 Base pronta
> **Para que serve:** A verificação técnica e criativa de todo vídeo, mais a kill list de defeitos que impedem a publicação — seja qual for a nota.
> **Depende de:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · [P6](../06-fabrica-de-prompts/base/P6-sound-design.md) · [Specs Instagram & Render](../07-producao/02-specs-instagram-e-render.md) · **Alimenta:** [Scorecard](01-scorecard.md) · [Pipeline](../07-producao/01-pipeline-e-aprovacoes.md) · [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

**Fontes citadas:** [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) · [P2](../06-fabrica-de-prompts/base/P2-promo-motion-graphics.md) · [P3](../06-fabrica-de-prompts/base/P3-saas-launch-preencher.md) · [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md) · [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · [P6](../06-fabrica-de-prompts/base/P6-sound-design.md)

---

> 🎨 **Primeiro item do QC:** rodar o checklist do [Padrão "nada simples"](../14-estilo-mestre/08-padrao-nada-simples.md), com as métricas medidas pela ferramenta de [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md) no próprio render (cortes/min, eventos visuais/s, maior trecho parado).

## 1. Processo de revisão — quando olhar o quê

| Momento | O que fazer | Fonte |
|---|---|---|
| Antes do render final | Renderizar cada cena a 1/4 da resolução, amostrando a cada ~0,4 s → contact sheets; revisar timing, enquadramento e transições; corrigir e rechecar | P1 |
| Style frames (Gate 2) | 6 frames em resolução cheia + crops de detalhe. Corrigir **antes de enviar**: clipping, highlights estourados, cor lavada, texto sobreposto, objetos grandes ou pequenos demais, texto de template esquecido | P1 |
| Antes do render completo | Frames em tamanho cheio nos momentos mais cheios e em cada corte | P2, P3 |
| Por shot | Stills em vários tempos: início, meio do movimento, assentado, saída | P5 |
| Matte | Crop de borda em resolução cheia, em frames consecutivos: sem tremor, sem halo escuro | P4, P5 |
| Arquivo final | ffprobe + frames em volta de cada transição | P1 |

```bash
# Contact sheets: 1 frame a cada 0,4 s (fps=2.5), a 1/4 da resolução de um master 2160×3840.
# Cada folha 8×5 cobre 16 s; o padrão %02d gera quantas folhas o vídeo precisar (a última pode vir incompleta).
ffmpeg -hide_banner -i render.mp4 -vf "fps=2.5,scale=540:-1,tile=8x5" contact_%02d.jpg
# Frame em tamanho cheio num instante (ex.: um corte em 2,40 s)
ffmpeg -hide_banner -ss 2.40 -i render.mp4 -frames:v 1 corte_2.40.png
```

---

## 2. Arquivo

```bash
# Resolução, fps, codec, pix_fmt, nº de frames declarado e duração
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames \
  -show_entries format=duration -of default=nw=1 final.mp4
# Contagem exata de frames (decodifica o arquivo inteiro)
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames -of csv=p=0 final.mp4
# Áudio presente? (codec, sample rate, canais)
ffprobe -v error -select_streams a -show_entries stream=codec_name,sample_rate,channels -of default=nw=1 final.mp4
# Loudness integrado + true peak (EBU R128), só o resumo final.
# "I:" = loudness integrado (LUFS); "Peak:" do bloco True peak = pico real (o ffmpeg escreve dBFS; equivale a dBTP)
ffmpeg -hide_banner -nostats -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary:/,$p'
# faststart: o primeiro átomo listado deve ser 'moov' (e não 'mdat')
ffprobe -v trace final.mp4 2>&1 | grep -m1 -oE "type:'(moov|mdat)'"
```

- [ ] Resolução correta: master 2160×3840 (Reel) ou 3840×2160 (launch film); cópia do Instagram em 1080×1920
- [ ] 30 fps; nº de frames = duração × 30
- [ ] H.264 (libx264), `yuv420p`, `+faststart`
- [ ] Áudio presente e em sincronia; em talking-head, o áudio ORIGINAL do cliente está intocado (P4)
- [ ] Arquivo escrito com nome temporário e renomeado só no sucesso (P1)

---

## 3. Defeitos visuais (P1, P4, P5)

- [ ] Nada atravessa nada (clipping) e nada é cortado onde não devia
- [ ] Sem highlights estourados
- [ ] Sem cor lavada
- [ ] Sem texto sobreposto ou colidindo
- [ ] Nenhum objeto grande ou pequeno demais
- [ ] Nenhum texto de template esquecido
- [ ] Nenhum texto cortado pelas bordas do quadro
- [ ] Nenhuma legenda sobre rosto ou mãos
- [ ] Nenhum objeto cobrindo a palavra-chave
- [ ] Primeiro frame não está vazio
- [ ] Nenhum objeto visível antes da própria entrada
- [ ] Sem halos retangulares (halos aditivos zerados na borda do retângulo)
- [ ] Sem banding nos gradientes
- [ ] Texto com gradiente não virou caixa sólida depois do split em letras
- [ ] Sem franja escura nem tremor no matte
- [ ] Texto e materiais nítidos nos crops em resolução cheia
- [ ] A palavra gigante é lida na hora, no tamanho de celular (senão, cortar palavras)

---

## 4. Áudio (P4, P6)

- [ ] As legendas batem com o áudio, palavra por palavra
- [ ] Áudio original intocado (talking-head)
- [ ] Sem clipping; true peak ≤ −1 dBTP
- [ ] Loudness em torno de −14 LUFS integrado [VERIFICAR]
- [ ] Sem batidas duplas acidentais, caudas abruptas ou drift
- [ ] A fala continua fácil de seguir em volume baixo; nenhum gráfico pequeno soa maior que a ação
- [ ] Nenhum efeito mascara uma palavra

---

## 5. Instagram

- [ ] Zonas seguras em 1080×1920: nada crítico nos 250 px do topo, 420 px da base, 60 px da esquerda e 140 px da direita [VERIFICAR no app]
- [ ] Se for impulsionar: zonas de anúncio da Meta (topo 14% ≈ 270 px, base 35% ≈ 670 px, laterais 6% ≈ 65 px)
- [ ] Teste num celular real (tela pequena, brilho médio)
- [ ] Capa definida, com o conteúdo-chave no miolo 3:4 central (a grade recorta em 3:4 desde 2025)
- [ ] Primeiro frame forte (sem preto, sem logo)
- [ ] Sem marca d'água de outros apps
- [ ] Exportado em 1080×1920, 30 fps
- [ ] Configuração de upload em alta qualidade ativada no app [VERIFICAR]

---

## 6. Criativo

- [ ] O gancho aterrissa em ≤ 0,6 s
- [ ] A promessa fica clara até os 3 s
- [ ] Uma ideia por shot
- [ ] Um único CTA
- [ ] PT-BR revisado: ortografia, acentos, números no formato brasileiro
- [ ] Tom de voz conforme [Posicionamento & Voz](../01-fundacao/03-posicionamento-e-voz.md)
- [ ] Nenhum fato inventado (preço, resultado, cliente, número): tudo é comprovável
- [ ] Nenhum nome, texto ou logo das referências

---

## 7. KILL LIST — qualquer item = não publica

| # | Defeito | Por quê |
|---|---|---|
| K1 | Erro de português (ortografia, acento, concordância) | Destrói autoridade na hora |
| K2 | Texto ilegível no celular | O vídeo não comunica |
| K3 | Legenda sobre o rosto | Quebra a regra mais básica do formato (P5) |
| K4 | Logo distorcida, redesenhada ou com o xadrez de "transparência" aparecendo | A marca vira amadora |
| K5 | Elemento de marca fora da paleta | Quebra a consistência |
| K6 | Promessa não comprovável ou depoimento sem autorização | Risco jurídico e de reputação |
| K7 | Música sem licença | Risco de bloqueio e de direito autoral |
| K8 | Matte tremendo | Denuncia o recorte e quebra a ilusão |
| K9 | Áudio clipando | Soa barato e cansa |
| K10 | Marca de terceiros na tela | Risco jurídico |
| K11 | Layout copiado de uma referência | Original sempre; inspiração ≠ cópia |

---

## 8. Regra de entrega

**Diga com clareza o que não deu para fazer** (P4). Toda entrega lista as limitações e os desvios do brief — nada de esconder problema.

---

## 9. Onde registrar

Resultado do QC + nota do [Scorecard](01-scorecard.md) → seção de QC da [Ficha de Produção](../13-producoes/_TEMPLATE/ficha-de-producao.md). Defeito novo que se repetiu → [Aprendizados Técnicos](../06-fabrica-de-prompts/99-aprendizados-tecnicos.md).

---
### ✅ Critério de pronto
- [ ] Comandos de ffprobe/ffmpeg testados num render real (a sintaxe já foi testada com ffmpeg 6.1.1 num vídeo sintético em 2026-12-19)
- [ ] Zonas seguras conferidas no app com um vídeo de teste [VERIFICAR]
- [ ] Kill list aprovada pela direção criativa
- [ ] Checklist usado no primeiro Reel e registrado na ficha de produção
