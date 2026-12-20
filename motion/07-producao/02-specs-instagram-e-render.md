# 🎬 Specs: Instagram & Render

> **Módulo:** 07 · Produção · **Status:** 🔵 Base pronta
> **Para que serve:** a ficha técnica que impede vídeo cortado, borrado ou estourado: tamanhos, zonas seguras, parâmetros de render e comandos prontos.
> **Depende de:** [Pipeline](01-pipeline-e-aprovacoes.md) · [Brand Bible](../02-marca-visual/01-brand-bible.md) · **Alimenta:** [Checklist QC](../08-qualidade/02-checklist-qc.md) · [OM-00 · Camada de marca](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [Playbook de publicação](../09-distribuicao/02-playbook-de-publicacao.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. Formatos do Instagram

| Formato | Proporção | Upload (px) | Master ÓRBITA | Observações |
|---|---|---|---|---|
| **Reels** | 9:16 | 1080×1920 | 2160×3840 · 30 fps | Formato principal da divisão |
| **Stories** | 9:16 | 1080×1920 | 1080×1920 (ou o master do Reel) | Reserve espaço para stickers de link ou enquete; o topo e a base têm interface do app [VERIFICAR] |
| **Feed 4:5** | 4:5 | 1080×1350 | 2160×2700 (opcional) | Padrão clássico de foto e carrossel |
| **Feed 3:4** | 3:4 | 1080×1440 | 2160×2880 (opcional) | Upload nativo em 3:4 desde 2025 [VERIFICAR] |
| **Carrossel** | 4:5 ou 3:4 | idem acima | — | Até 20 slides [VERIFICAR]; todos na mesma proporção ([OM-05](../06-fabrica-de-prompts/openmind/OM-05-carrossel-e-stills.md)) |
| **Grade do perfil** | 3:4 (recorte central) | — | — | Desde 2025 as miniaturas da grade são recortadas no centro em 3:4 |
| **Capa do Reel** | 9:16 | 1080×1920 | quadro do master | Título e rosto no **miolo 3:4**: y 240 → 1680 |
| **Launch film** (site/YouTube) | 16:9 | 1920×1080 / 3840×2160 | 3840×2160 · 30 fps | Cortes 9:16 e 4:5 no [OM-03](../06-fabrica-de-prompts/openmind/OM-03-launch-film.md) |

**Duração:** o padrão ÓRBITA é de 15 a 30 s. O P5 usa 6 shots de ~2,4–2,6 s (≈ 15 s), e o P4 usa o footage inteiro. O limite máximo de duração tem relatos conflitantes [VERIFICAR].

---

## 2. Zonas seguras: Reels 1080×1920

O layout é feito em **CSS 1080×1920** e renderizado a 2×. Use os números abaixo direto no CSS. No master 2160×3840, tudo vale o dobro.

```text
 x=0   x=60                                    x=940  x=1080
 ┌─────┬──────────────────────────────────────┬──────┐ y=0
 │░░░░░░░░░░ TOPO 250 px · cabeçalho do app ░░░░░░░░░│
 ├─────┼──────────────────────────────────────┼──────┤ y=250
 │     │                                      │      │
 │ 60  │        ZONA CRÍTICA ÓRBITA           │ 140  │
 │ px  │        x 60 → 940 · y 250 → 1500     │  px  │
 │     │                                      │trilho│
 │     │  palavra gigante · legenda · CTA     │  de  │
 │     │  rosto · chips · objeto herói        │botões│
 │     │                                      │      │
 ├─────┴──────────────────────────────────────┴──────┤ y=1500
 │░░░░ BASE 420 px · @, legenda do post, áudio ░░░░░░│
 └───────────────────────────────────────────────────┘ y=1920
   miolo 3:4 da capa (recorte da grade): y 240 → 1680
```

| Zona | Topo | Base | Esquerda | Direita | Uso |
|---|---|---|---|---|---|
| **Padrão ÓRBITA** (orgânico) | 250 px | 420 px | 60 px | 140 px | Todo Reel [VERIFICAR no app] |
| **Meta Ads** (se for impulsionar) | 14% ≈ 270 px | 35% ≈ 670 px | 6% ≈ 65 px | 6% ≈ 65 px | Área útil ≈ 950×980 px. Desenhe assim desde o início o que tem chance de virar anúncio |

- **Legenda de 1 linha:** logo acima da zona de interface inferior (fonte: [P4](../06-fabrica-de-prompts/base/P4-talking-head-premium-9x16.md)) e sobre área escura, nunca sobre o rosto ou as mãos (fonte: [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md)). A linha de base fica por volta de y 1380–1480 **[VALIDAR]**.
- **Teste obrigatório:** antes do primeiro post, sobreponha um frame a um print real do app (ou publique como Trial Reel) e confira se nada fica embaixo da interface.

---

## 3. Render: padrão ÓRBITA (dos prompts base)

| Item | Reel 9:16 | Launch film 16:9 | Fonte |
|---|---|---|---|
| Viewport CSS | 1080×1920 | 1920×1080 | [P5](../06-fabrica-de-prompts/base/P5-reel-world-class-9x16.md) · [P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md) |
| `deviceScaleFactor` | 2 | 2 | P1, P5 |
| Saída | **2160×3840** | **3840×2160** | P4, P5 · P1, P2, P3 |
| FPS | 30 | 30 | todos |
| Tempo | `window.SCENE.frame(t)`: tudo é função pura de `t`, e qualquer frame renderiza sozinho | idem | P1, P5 |
| Servidor | HTTP local (`file://` quebra texturas WebGL) | idem | P1 |
| Frames | JPEG (P5 usa q92); PNG com alpha só onde a transição precisa | idem | P1, P5 |
| Encode | libx264 · `-preset medium` · `-crf 15` (P1) a `~17` (P5) · `yuv420p` · `+faststart` | idem | P1, P5 |
| Escrita | Nome temporário e renomeia no sucesso, para o render poder ser retomado | idem | P1, P5 |
| Entrega | Master 4K + cópia 1080p | Master 4K + prévia 1080p | P1–P5 |
| Footage | Frame de origem = `round(t × source_fps)`, mantendo a fala em sincronia | — | P4, P5 |

**Duas estratégias de montagem:**
- **A · por shot (padrão para Reels):** cada cena/shot vira um `.mp4` próprio e no fim tudo é juntado sem perda (concat demuxer, `-c copy`) (fonte: P2–P5).
- **B · passada única (transições compostas):** as transições são compostas em numpy/OpenCV e os frames crus vão por pipe para o ffmpeg, numa só passada (fonte: P1). Use quando a transição exige alpha entre cenas (íris pelo anel, recortes).

**Áudio:** AAC 48 kHz estéreo · true peak ≤ −1 dBTP ([P6](../06-fabrica-de-prompts/base/P6-sound-design.md)) · loudness integrada ~−14 LUFS [VERIFICAR] · nunca comprimir a mix inteira só para ficar mais alta (P6). No talking-head, o **áudio original** volta intocado (P4).

---

## 4. Comandos prontos

> Rode a partir da pasta `render/` da produção. Os nomes seguem a seção 5.

**Frames → vídeo do shot**
```bash
ffmpeg -framerate 30 -i ../frames/shot01/%05d.jpg \
  -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -movflags +faststart \
  shot01.tmp.mp4 && mv shot01.tmp.mp4 shot01.mp4
```

**Juntar os shots sem perda** (todos com os mesmos parâmetros de encode)
```bash
printf "file '%s'\n" shot01.mp4 shot02.mp4 shot03.mp4 shot04.mp4 shot05.mp4 shot06.mp4 > lista.txt
ffmpeg -f concat -safe 0 -i lista.txt -c copy OM-R001_v03_master-2160x3840.tmp.mp4 \
  && mv OM-R001_v03_master-2160x3840.tmp.mp4 OM-R001_v03_master-2160x3840.mp4
```

**Recolocar o áudio original** (`-c:a copy` se o original já for AAC; senão AAC 48 kHz)
```bash
ffmpeg -i video_sem_audio.mp4 -i footage_original.mov -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart com_audio.mp4
```

**Master 4K → cópia Instagram 1080×1920 (lanczos)**
```bash
ffmpeg -i OM-R001_v03_master-2160x3840.mp4 -vf "scale=1080:1920:flags=lanczos" \
  -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
  OM-R001_v03_ig-1080x1920.tmp.mp4 && mv OM-R001_v03_ig-1080x1920.tmp.mp4 OM-R001_v03_ig-1080x1920.mp4
```

**Verificação com ffprobe** (esperado: h264 · 2160 · 3840 · yuv420p · 30/1 · frames = duração × 30)
```bash
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_read_frames \
  -of default=nw=1 OM-R001_v03_master-2160x3840.mp4
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels -of default=nw=1 OM-R001_v03_master-2160x3840.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 OM-R001_v03_master-2160x3840.mp4
```

**Loudness e true peak** (EBU R128; leia `I:` e `Peak:` no resumo)
```bash
ffmpeg -hide_banner -nostats -i OM-R001_v03_master-2160x3840.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 14
# medição para normalização (1ª passada, só se precisar)
ffmpeg -hide_banner -i OM-R001_v03_master-2160x3840.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:print_format=summary -f null - 2>&1 | tail -n 14
```

**Frames em volta de um corte** (exemplo: corte em 7,5 s; P1 pede amostrar em volta de toda transição)
```bash
for t in 7.30 7.40 7.50 7.60 7.70; do
  ffmpeg -v error -ss "$t" -i OM-R001_v03_master-2160x3840.mp4 -frames:v 1 -q:v 2 "corte_${t}.jpg"
done
```

**Contact sheet de timing** (1 quadro a cada 0,4 s, a 1/4 da largura, como o P1 pede; gera várias folhas se o vídeo passar de 16 s)
```bash
ffmpeg -v error -i previa.mp4 \
  -vf "fps=2.5,scale=270:-1,tile=8x5:padding=6:margin=6:color=0x05080F" \
  contact_%02d.jpg
```

**Capa** (frame escolhido → JPG 1080×1920)
```bash
ffmpeg -v error -ss 1.2 -i OM-R001_v03_master-2160x3840.mp4 -frames:v 1 \
  -vf "scale=1080:1920:flags=lanczos" -q:v 2 OM-R001_v03_capa.jpg
```

---

## 5. Nomes de arquivo

Padrão: `ID_versão_tipo-resolução.ext`. A versão sobe a cada render entregue para revisão, e uma versão aprovada nunca é sobrescrita.

| Arquivo | Exemplo |
|---|---|
| Master do Reel | `OM-R001_v03_master-2160x3840.mp4` |
| Cópia Instagram | `OM-R001_v03_ig-1080x1920.mp4` |
| Capa | `OM-R001_v03_capa.jpg` |
| Style frames | `OM-R001_v01_F1-4k.jpg` … `OM-R001_v01_F6-4k.jpg` |
| Contact sheet | `OM-R001_v01_contact-sheet.jpg` |
| Só efeitos (P6) | `OM-R001_v03_sfx-only.wav` |
| Launch film | `OM-L001_v02_master-3840x2160.mp4` · `OM-L001_v02_preview-1920x1080.mp4` |
| Carrossel | `OM-C001_v01_slide-01_1080x1350.jpg` |

---

## 6. Ajustes do app antes de postar
- [ ] “Enviar na mais alta qualidade” ligado nas configurações de mídia do Instagram [VERIFICAR nome e caminho do menu]
- [ ] Nada de marca d’água de outros apps; conteúdo original é favorecido
- [ ] Capa conferida no recorte 3:4 da grade

---
### ✅ Critério de pronto
- [ ] Zona segura ÓRBITA testada no app com um frame real sobreposto
- [ ] Upload 1080×1920 comparado com upload 4K (nitidez depois da compressão) [VERIFICAR]
- [ ] Alvo de loudness confirmado nas 3 primeiras produções
- [ ] Todos os comandos rodados sem erro na primeira produção
- [ ] Limite de duração e de slides do carrossel confirmados
