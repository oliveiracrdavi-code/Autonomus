# ⚙️ Aprendizados Técnicos — a memória da Fábrica

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** reunir tudo o que já se sabe que quebra no render (as armadilhas dos prompts base P1–P5) e registrar cada lição nova, para nenhum erro acontecer duas vezes.
> **Depende de:** [P1](base/P1-launch-film-1m.md), [P2](base/P2-promo-motion-graphics.md), [P3](base/P3-saas-launch-preencher.md), [P4](base/P4-talking-head-premium-9x16.md), [P5](base/P5-reel-world-class-9x16.md), [P6](base/P6-sound-design.md) · **Alimenta:** [OM-01](openmind/OM-01-reel-talking-head.md), [OM-02](openmind/OM-02-reel-full-3d.md), [OM-03](openmind/OM-03-launch-film.md), [OM-05](openmind/OM-05-carrossel-e-stills.md), [Stack & Setup](../07-producao/03-stack-e-setup.md), [Checklist de QC](../08-qualidade/02-checklist-qc.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

## 🧭 Como usar

1. **Antes de qualquer render**, o Claude lê este arquivo inteiro.
2. **Depois de cada produção**, acrescente uma linha no [Log de aprendizados](#-log-de-aprendizados) (mesmo que "nada novo").
3. **Quando uma lição vira regra**, atualize o prompt OM afetado e anote no histórico de versões dele.

## 1. Motor de render & determinismo

| Regra | Por quê | Fonte |
|---|---|---|
| Cada cena é uma página HTML: HTML/CSS para UI, texto e vidro; canvas WebGL2 para o 3D | Separa o que o navegador faz bem (tipo, UI) do que precisa de shader | [P1](base/P1-launch-film-1m.md) |
| Expor `window.SCENE.frame(t)` que define TODO estilo e transformação só a partir de t | Qualquer frame renderiza sozinho e de forma exata (render resumível, QC por amostragem) | [P1](base/P1-launch-film-1m.md), [P5](base/P5-reel-world-class-9x16.md) |
| Playwright headless: 16:9 = 1920×1080 CSS × deviceScaleFactor 2 (= 4K); 9:16 = 1080×1920 CSS × 2 (= 2160×3840) | Desenha em coordenadas simples e entrega 4K nítido | [P1](base/P1-launch-film-1m.md), [P5](base/P5-reel-world-class-9x16.md) |
| Servir os arquivos por um servidor HTTP local | `file://` quebra texturas WebGL | [P1](base/P1-launch-film-1m.md) |
| Saída a 30 fps; frame da fonte = round(t × fps da fonte); cada frame de saída mapeado ao frame da fonte pelo tempo | Mantém a fala sincronizada | [P4](base/P4-talking-head-premium-9x16.md), [P5](base/P5-reel-world-class-9x16.md) |
| Telas de celular/widgets: cada tela é sua própria página com `setT(t)`, capturada a cada frame e enviada como textura (emissiva, sob camada de reflexo de vidro) | UI viva dentro do aparelho 3D | [P1](base/P1-launch-film-1m.md) |
| Arte dentro das telas (wallpapers, capas) pode ser raymarchada uma vez por carregamento de página | Custa uma vez, não por frame | [P1](base/P1-launch-film-1m.md) |
| Sombras de contato: divs com gradiente radial borrado, escala e opacidade conforme a altura do objeto | Barato e convincente | [P1](base/P1-launch-film-1m.md) |

## 2. Performance

| Regra | Por quê | Fonte |
|---|---|---|
| Um programa de shader por material / por tipo de objeto — nunca um uber-shader | GL por software executa todos os branches; um shader gigante é muitas vezes mais lento | [P1](base/P1-launch-film-1m.md), [P2](base/P2-promo-motion-graphics.md), [P3](base/P3-saas-launch-preencher.md) |
| Desenhar cada objeto só dentro do seu retângulo de tela e combinar com depth testing | Mantém o GL por software rápido | [P2](base/P2-promo-motion-graphics.md), [P3](base/P3-saas-launch-preencher.md), [P5](base/P5-reel-world-class-9x16.md) |
| Para animar, rasterizador WebGL2 de triângulos; raymarching em software só para stills | Raymarching por software é ~10× lento demais para ~1000 frames | [P1](base/P1-launch-film-1m.md) |
| Geradores de malha: slab arredondado, toro e arco de toro, esfera, torno (lathe) | Cobre celulares, tiles de vidro, cards, anéis, lentes, cápsulas | [P1](base/P1-launch-film-1m.md) |
| Triangular faces como grids, nunca triangle fans | Fans são muito lentos | [P1](base/P1-launch-film-1m.md) |
| Formas de muitas esferas mescladas: bounding de cada esfera separado | O march começa já na superfície | [P3](base/P3-saas-launch-preencher.md) |
| Bloom em canvas pequenos reduzidos | Blur em resolução cheia é caro demais | [P2](base/P2-promo-motion-graphics.md), [P3](base/P3-saas-launch-preencher.md), [P5](base/P5-reel-world-class-9x16.md) |
| Motion blur: amostras pela velocidade na tela — 1 passe quando lento, até 6–7 quando rápido (obturador 180°) | Blur real sem pagar 7× em todo frame | [P1](base/P1-launch-film-1m.md) |

> ⚠️ **Dois caminhos no prompt base:** o [P1](base/P1-launch-film-1m.md) anima com rasterizador de triângulos; o [P5](base/P5-reel-world-class-9x16.md) usa SDF raymarchado por objeto dentro do seu retângulo de tela. Regra prática [VALIDAR]: muitos frames + objetos simples → rasterizador; poucos objetos de vidro complexos em área pequena → SDF por objeto.

## 3. Artefatos visuais

| Nunca / Sempre | Por quê | Fonte |
|---|---|---|
| Nunca construir objetos 3D com camadas CSS (preserve-3d + backdrop-filter) | Rasga e dá z-fighting | [P1](base/P1-launch-film-1m.md) |
| Halos aditivos caem exatamente a zero na borda do retângulo (janelados) | Senão aparecem caixas visíveis | [P5](base/P5-reel-world-class-9x16.md) |
| Pontos finos: anti-aliasing pelo footprint do pixel (distância × ângulo do pixel), não por derivadas de tela | Derivadas ficam ruidosas e os pontos viram cinza borrado | [P3](base/P3-saas-launch-preencher.md), [P4](base/P4-talking-head-premium-9x16.md) |
| Anéis finos como curvas 3D projetadas com profundidade e pontas retas | Raymarchar anéis finos falha | [P2](base/P2-promo-motion-graphics.md), [P3](base/P3-saas-launch-preencher.md), [P4](base/P4-talking-head-premium-9x16.md) |
| Helpers de dividir texto não destroem elementos-filho que ainda são referenciados | Quebra animações já ligadas a esses nós | [P1](base/P1-launch-film-1m.md) |
| Ao mudar o tamanho do canvas, converter a distância focal (relativa à altura da imagem) | Senão a perspectiva muda entre cenas | [P1](base/P1-launch-film-1m.md) |
| Nunca filtro CSS `brightness` durante transições | Desloca as cores dos highlights | [P3](base/P3-saas-launch-preencher.md), [P4](base/P4-talking-head-premium-9x16.md) |
| Streak de transição feito de gradientes elípticos suaves, não retângulos | Retângulos denunciam o efeito | [P3](base/P3-saas-launch-preencher.md), [P4](base/P4-talking-head-premium-9x16.md) |
| Texto com gradiente dividido em letras não pode virar caixa sólida | Defeito clássico ao separar caracteres | [P5](base/P5-reel-world-class-9x16.md) |

## 4. Pipeline de saída

| Regra | Fonte |
|---|---|
| Antes do render cheio: cada cena a 1/4 da resolução a cada ~0,4 s, em contact sheets; revisar timing, enquadramento e transições | [P1](base/P1-launch-film-1m.md) |
| Frames em JPEG (q92 no P5); PNG com alpha só onde uma transição precisa | [P1](base/P1-launch-film-1m.md), [P5](base/P5-reel-world-class-9x16.md) |
| Opção P1: montagem em UMA passada — transições compostas em numpy/OpenCV, frames crus por pipe para ffmpeg (libx264, -preset medium, -crf 15, yuv420p, +faststart, 30 fps) | [P1](base/P1-launch-film-1m.md) |
| Opção P2–P5: cada cena/shot no seu próprio arquivo (libx264, crf ~17, yuv420p), depois concat demuxer com `-c copy` | [P2](base/P2-promo-motion-graphics.md), [P5](base/P5-reel-world-class-9x16.md) |
| Escrever com nome temporário e renomear ao terminar (render resumível) | [P1](base/P1-launch-film-1m.md), [P5](base/P5-reel-world-class-9x16.md) |
| Verificar o arquivo final com ffprobe e amostrar frames em volta de cada transição | [P1](base/P1-launch-film-1m.md) |
| Renders longos em background, checando o andamento | [P5](base/P5-reel-world-class-9x16.md) |

```bash
# Unir shots sem perda (lista.txt: uma linha "file 'shot-01.mp4'" por shot)
ffmpeg -f concat -safe 0 -i lista.txt -c copy OM-R001_v01_master-2160x3840.mp4
# Conferir resolução, fps, nº de frames e duração
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,r_frame_rate,nb_read_frames -show_entries format=duration -of default=nw=1 OM-R001_v01_master-2160x3840.mp4
```

## 5. Matting do apresentador (fonte: [P4](base/P4-talking-head-premium-9x16.md), [P5](base/P5-reel-world-class-9x16.md))

1. Modelo de segmentação de pessoa, se houver. Senão, **GrabCut** (P4: meia resolução · P5: 1080p) com priors espaciais: faixas de fundo no topo e nas laterais; frente sobre rosto, tronco e colo.
2. Cada frame semeado pela máscara do frame anterior; manter o maior componente; preencher buracos; erosão leve / puxar a borda para dentro.
3. Blend temporal (P5: 3 frames) contra flicker; guided filter em resolução cheia/4K para o cabelo continuar macio.
4. Descontaminar as cores da borda (puxar do interior sólido) e apertar levemente o alpha: nada de franja escura onde o cabelo cruza o texto.
5. Checar um crop da borda em resolução cheia, em frames consecutivos, ANTES de seguir.
6. Elementos atrás da pessoa ficam longe do que o matte não separa (ex.: cadeira da mesma cor da parede).
7. Ordem de camadas: plate graduado → elementos de trás (palavras, glow, metade de trás do 3D) → recorte da pessoa → texto "entre" → metade da frente do 3D → overlays → legendas.

> Neste ambiente o OpenCV não vem instalado: `pip install opencv-python-headless` antes de rodar o GrabCut.

## 6. Áudio

- Devolver o **áudio original** do cliente intocado no vídeo final ([P4](base/P4-talking-head-premium-9x16.md)).
- Sound design só com gravações reais; true peak final ≤ −1 dBTP ([P6](base/P6-sound-design.md) → [OM-04](openmind/OM-04-sound-design.md)).

## 🖥️ Ambiente desta máquina (verificado em 2026-12-19)

| Ferramenta | Status | Nota |
|---|---|---|
| ffmpeg / ffprobe | ✅ 6.1.1 | Render, concat, loudness (`ebur128`) |
| Node.js | ✅ 22 | Scripts de captura |
| Python 3 + Pillow | ✅ Pillow 13 | Contact sheets, conversões; numpy importou sem erro no teste |
| Playwright + Chromium | ✅ pré-instalados | `require('playwright')` e `chromium.launch()` sem opções; **nunca** rodar `playwright install`; se um projeto fixar outra versão, usar `executablePath: '/opt/pw-browsers/chromium'` |
| OpenCV | ❌ não instalado | `pip install opencv-python-headless` (matting/GrabCut, composições em numpy/OpenCV) |
| Speech-to-text | ❌ não instalado | Pedir SRT (ex.: exportado de um editor) ou instalar uma ferramenta de transcrição [VERIFICAR rede e modelo] |
| GPU | ❓ | Assumir WebGL por software — por isso as regras de performance acima [VERIFICAR] |

## 📓 Log de aprendizados

| Data | Produção | Problema | Causa | Solução | Regra nova |
|---|---|---|---|---|---|
| *Exemplo — 2026-12-20* | *OM-R000* | *Franja escura onde o cabelo cruza a palavra gigante* | *Alpha frouxo na borda, cor do fundo contaminando* | *Descontaminar cor da borda + apertar alpha* | *Checar crop 100% da borda antes de animar* |
| | | | | | |

---
### ✅ Critério de pronto
- [ ] Regra prática "rasterizador × SDF por objeto" validada no primeiro piloto
- [ ] Linha de "Ambiente desta máquina" revisada a cada nova sessão (versões podem mudar)
- [ ] Pelo menos 3 linhas reais no Log de aprendizados após os primeiros renders
- [ ] Cada regra nova do log refletida no prompt OM correspondente (histórico de versões atualizado)
