<!--
MOLDE DE DOSSIÊ DE VÍDEO DE REFERÊNCIA (módulo 14 · Estilo Mestre)
Como usar:
1. Rode o pipeline de ../../../ferramentas/estudo-de-video/README.md (frames a cada 50 ms + transcrição + métricas).
2. Copie este arquivo para ../VXX-<slug>.md (pasta dossies/) e preencha TODAS as seções, sem deixar nenhuma vazia.
3. Imagens vão em motion/assets/referencias-videos/VXX/ (até 2 MB por vídeo) e são embutidas com ../../assets/referencias-videos/VXX/arquivo.jpg
4. Método de medição: posição em % do quadro do vídeo; tamanho em px num canvas 1080×1920; cor com o conta-gotas (vtools color);
   tempo de animação = nº de frames × 50 ms (vtools strip); fonte provável sempre [VERIFICAR].
5. Ignore a interface do Instagram; registre só o @, a legenda/CTA e os contadores do criador. Nada sobre quem gravou.
6. Os links deste molde valem a partir da pasta dossies/ (destino da cópia).
7. Depois: leve os aprendizados aos docs 01–09 do módulo e ao OM-06; registre a FONTE no Registro de Fontes.
-->
# 🎨 VXX — <Título descritivo do vídeo>

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta
> **Para que serve:** dossiê completo do vídeo de referência VXX (FONTE-###): o que ele diz, como foi construído frame a frame e como a IA reproduz esse padrão para a OpenMind.
> **Depende de:** [Registro de Fontes](../../12-referencias/00-registro-de-fontes.md) · [OM-00](../../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · **Alimenta:** [DNA Visual](../01-dna-visual.md) · [DNA de Movimento](../02-dna-de-movimento.md) · [Método Criativo](../04-metodo-criativo.md) · [OM-06](../../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-19

---

## 0. Ficha técnica
| Campo | Valor |
|---|---|
| ID · fonte | VXX · FONTE-### |
| Arquivo original (não versionado) | … |
| Gravado em | … |
| Duração · resolução · fps | … |
| Frames analisados (1 a cada 50 ms) | … |
| Reels contidos | A: 0,00–x s (@…) · B: … |
| Criador(es) visível(is) | @… (crédito público) |
| Idioma e tipo de áudio | voz / voz + música / só música / dublagem IA |
| Sinais de desempenho visíveis | … |
| Arquétipo | … |
| Tema | … |

## 1. Em uma frase
## 2. Transcrição integral
| Tempo | Fala (fiel, corrigida) | Observação (ênfase, pausa, tom) |   (+ coluna "Tradução PT-BR" se não for PT)
## 3. Todos os textos na tela
| Entra (s) | Sai (s) | Texto exato | Tipo | Tipografia | Cor (hex) | Posição (% x,y) | Tamanho (px @1080×1920) | Animação entrada/saída (ms) |
## 4. Linha do tempo shot a shot
| # | Início–fim (s) | Duração | O que se vê | Texto | Movimento | Transição de saída | Som |
## 5. O gancho (0–3 s) a cada 100 ms
(o que acontece em cada fatia, o que para o polegar, tempo até a 1ª palavra e até o 1º texto, imagem do gancho embutida)
## 6. Design
### 6.1 Paleta medida   (hex · papel · % aproximado)
### 6.2 Tipografia      (cada estilo de texto: classe, peso, caixa, tracking, tamanho, cor, efeitos, fonte provável [VERIFICAR])
### 6.3 Layout e grid   (zonas do quadro, margens, hierarquia, onde ficam rosto/texto/exemplos)
### 6.4 Elementos gráficos (lista com spec)
### 6.5 Fundo, luz, textura e profundidade (camadas; texto atrás da pessoa? sombras? glow? grão?)
## 7. Movimento (medido)
### 7.1 Ritmo (tabela de métricas)
### 7.2 Transições (tabela: tempo · tipo · mecânica frame a frame · ms) + tira embutida
### 7.3 Animação de texto (mecânica, ms, stagger, easing, overshoot)
### 7.4 Câmera e elementos (zooms, punch-ins, tremidas, parallax, trajetórias)
### 7.5 Sincronia fala × texto × corte × som
## 8. Som
## 9. O que o vídeo ENSINA
(lista numerada e fiel, com tempo; para cada item: "Aplicação na OpenMind" + link do módulo onde vive)
## 10. Por que funciona (análise viral)
## 11. Especificação técnica de replicação (como foi feito)
(instruções LITERAIS para um editor ou IA executar: canvas, fps, camadas de baixo para cima; para cada beat: elementos, fonte, px, hex, posição px, sombra, entrada/saída em ms, easing, escala/blur inicial, transições em ms, câmera, SFX; e checklist "para ficar igual")
## 12. Versão OpenMind
### 12.1 Conceitos (2–3 ideias concretas no mesmo padrão; produto/números = [PREENCHER: …])
### 12.2 Roteiro em beats da ideia principal (tabela)
### 12.3 Mapeamento de estilo: referência → OpenMind (tabela com tokens om.*)
### 12.4 🧠 Prompt técnico de produção (copiar e colar)
(bloco ```text``` COMPLETO, em PT-BR, que vem DEPOIS de OM-00 + OM-06. Tem que ser tão técnico quanto os prompts base P1–P5 do repositório: objetivo; formato, canvas, fps e duração; captação se houver pessoa (enquadramento, lente, luz, figurino, fundo, como falar); linha do tempo segundo a segundo; spec de cada camada (fonte, px, hex, posição, sombra/glow); animações com ms, molas (f, ζ), easing e stagger; transições em ms; câmera; música e SFX com tempos; legendas; zonas seguras; render (HTML/WebGL em Playwright, deviceScaleFactor 2 → 2160×3840, 30 fps, `window.SCENE.frame(t)`, ffmpeg libx264 crf 16 yuv420p +faststart, e entrega também em 1080×1920); QC com metas numéricas (cortes/min, eventos visuais/s, maior trecho parado, palavras/s); proibições.)
## 13. Frames-chave
(TODAS as imagens geradas, embutidas, cada uma com legenda: tempo + o que observar)
## 14. O que NÃO copiar
(marca, rosto, voz, música, nome, bordões do criador: levamos só a técnica)

---
### ✅ Critério de pronto
- [ ] Transcrição e textos conferidos frame a frame
- [ ] Medidas (cores, tamanhos, tempos) registradas
- [ ] Prompt técnico OpenMind usado em 1 produção [PREENCHER: ID OM-R###]
- [ ] Aprendizados levados ao DNA (docs 01–09 do módulo 14)
