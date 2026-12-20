# 🛰️ Estudo de Vídeo: pipeline de dissecação frame a frame

> **Módulo:** Ferramentas · **Status:** 🔵 Base pronta
> **Para que serve:** transformar qualquer vídeo de referência (Reel, anúncio, gravação de tela) em material de estudo medido. Gera 1 frame a cada 50 ms, a transcrição com tempo por palavra, as métricas de ritmo e cor e os contact sheets. É a base de cada dossiê do [Estilo Mestre](../../14-estilo-mestre/README.md).
> **Depende de:** ffmpeg, Python 3 + Pillow + numpy · (opcional) faster-whisper · **Alimenta:** [Dossiês](../../14-estilo-mestre/README.md) · [Protocolo de Entrada](../../00-comando/06-protocolo-de-entrada.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-20

---

Foi este pipeline que dissecou os 16 vídeos da FONTE-004: 10.710 frames, 535 s de áudio transcrito.

## Passo a passo

```bash
# 0) (uma vez) transcrição: venv próprio + faster-whisper; o modelo vem de huggingface.co
python3 -m venv .venv-stt && .venv-stt/bin/pip install faster-whisper

# 1) frames a cada 50 ms + áudio 16 kHz (o próximo ID livre sai do Registro de Fontes)
python3 -I motion/ferramentas/estudo-de-video/extrair.py caminho/video1.mp4 caminho/video2.mp4 --id-inicial V17

# 2) transcrição com tempo por palavra (opcional, mas recomendada)
.venv-stt/bin/python -I motion/ferramentas/estudo-de-video/transcrever.py large-v3-turbo V17 V18

# 3) métricas + contact sheets
python3 -I motion/ferramentas/estudo-de-video/analisar.py V17 V18

# 4) investigar à mão (tiras de 50 ms, zoom, conta-gotas, palavras)
python3 -I motion/ferramentas/estudo-de-video/vtools.py
```

A saída vai para `motion/_entrada/_estudo/`, que fica **fora do git** porque é pesada (cerca de 1 GB a cada 9 min de vídeo). Para usar outra pasta, defina `ESTUDO_BASE=/outra/pasta`.

## O que cada vídeo gera

| Arquivo | Conteúdo |
|---|---|
| `frames/fNNNNN.jpg` | 1 frame a cada 50 ms (NNNNN × 0,05 s), na resolução nativa |
| `audio16k.wav` | áudio mono 16 kHz |
| `transcript.json/.txt` | segmentos + palavras com início, fim e probabilidade |
| `analise/metricas.json` | cortes/min, shot médio/mediano, % do tempo em movimento, maior trecho parado, energia por segundo, luma, saturação, paleta dominante + acento, lista de shots |
| `analise/energia.png` | gráfico da energia de movimento; vermelho = corte/transição |
| `analise/visao-geral-p*.jpg` | 1 frame/s (0,5 s se o vídeo tiver menos de 15 s) |
| `analise/gancho-0-3s.jpg` | o gancho, de 0 a 3 s, a cada 100 ms |
| `analise/storyboard-p*.jpg` | início de cada shot |
| `analise/transicoes-p*.jpg` | os 12 maiores eventos, frame a frame (50 ms) |

## Kit `vtools.py`

| Comando | Para quê |
|---|---|
| `info V17` | resumo das métricas |
| `speech V17` | palavras/s, 1ª palavra, pausas, palavras de baixa confiança |
| `words V17 [t0 t1]` | palavras com tempo |
| `frame V17 12.35` | caminho do frame mais próximo |
| `strip V17 12.0 12.6 --crop 0,20,100,70 --cols 12 --w 160 out.jpg` | tira de 50 ms com recorte em %, para medir uma animação contando frames |
| `zoom V17 12.35 10,30,90,45 out.jpg` | recorte ampliado, para ler tipografia |
| `color V17 12.35 50,30 20,80` | cor em hex (média 5×5) em pontos dados em % |
| `energy V17 t0 t1` | energia de movimento a cada 50 ms |

## Limites conhecidos
- A detecção de cortes **subestima** transições suaves e trocas de texto: sempre confira no olho, com a `strip`.
- Em trechos só com música, o Whisper pode **inventar** frases curtas: confira o `no_speech_prob` e ouça.
- Em gravações de tela do Instagram, a interface do app aparece por cima. Ignore-a no design, mas registre o @, a legenda e o CTA do criador.
- Sem GPU, a transcrição com large-v3-turbo leva cerca de 0,5× a duração do áudio (4 núcleos).
- **YouTube:** o download feito daqui (servidor na nuvem) é bloqueado pelo próprio YouTube, que pede login para "confirmar que não é um robô" (teste de 2026-12-20, yt-dlp 2026.12.12). Peça o **arquivo do vídeo** (MP4) e coloque-o na [Caixa de Entrada](../../_entrada/README.md). Não contorne o bloqueio com cookies de conta pessoal.

---
### ✅ Critério de pronto
- [x] Pipeline testado nos 16 vídeos da FONTE-004
- [ ] Rodado em um lote novo seguindo o [Protocolo de Entrada](../../00-comando/06-protocolo-de-entrada.md)
