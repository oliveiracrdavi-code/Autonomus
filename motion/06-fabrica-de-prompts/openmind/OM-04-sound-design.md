# ⚙️ OM-04 · Sound Design & Assinatura Sonora OpenMind

> **Módulo:** 06 · Fábrica de Prompts · **Status:** 🔵 Base pronta
> **Para que serve:** dar peso e clareza ao movimento de todo vídeo OpenMind com uma biblioteca de SFX real e uma assinatura sonora consistente — o som que faz o motion "parecer caro" sem roubar a cena.
> **Depende de:** [OM-00 · Camada de Marca](OM-00-camada-de-marca.md), [OM-06 · Estilo Mestre](OM-06-camada-estilo-mestre.md), [P6](../base/P6-sound-design.md), [Inventário de Assets](../../02-marca-visual/03-inventario-de-assets.md), [Assinatura OpenMind](../../03-motion-system/06-assinatura-openmind.md) · **Alimenta:** [OM-01](OM-01-reel-talking-head.md), [OM-02](OM-02-reel-full-3d.md), [OM-03](OM-03-launch-film.md), [Checklist de QC](../../08-qualidade/02-checklist-qc.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

## 🎯 Quando usar / quando não usar

| ✅ Use quando | ❌ Não use quando |
|---|---|
| A imagem está travada (*picture lock*): timing e gráficos não mudam mais | O corte ainda vai mudar (o som vai dessincronizar) |
| Todo Reel/filme antes do Gate 3 — som faz parte do [Scorecard](../../08-qualidade/01-scorecard.md) | Não existe biblioteca de SFX real → monte primeiro a tabela abaixo; o P6 proíbe substitutos gerados |
| Revisar a mixagem de um vídeo já publicado que "soou estranho" | A trilha não tem licença registrada |

## 🚀 Como usar em 3 passos

1. **Preencha a ficha** (vídeo travado, biblioteca, momento mais importante).
2. **No Claude Code deste repositório**, diga: *"Leia OM-00 + OM-06 + base P6 + OM-04 e faça o sound design da produção OM-R00X"*.
3. **Aprove ouvindo em dois volumes** (normal e baixo) e comparando com/sem efeitos — é o teste de sucesso do P6.

## 📝 Ficha de entrada

| Campo | Valor | Quem responde |
|---|---|---|
| Vídeo (picture lock) | [PREENCHER: caminho do master em `13-producoes/OM-R___-slug/render/`] | [Ficha de Produção](../../13-producoes/_TEMPLATE/ficha-de-producao.md) |
| Áudio original | [PREENCHER: voz? trilha? ambos?] — a voz é sempre a referência de volume | — |
| Biblioteca de SFX | [PREENCHER: pasta] | Tabela abaixo / [Inventário de Assets](../../02-marca-visual/03-inventario-de-assets.md) |
| Trilha | [PREENCHER: arquivo + licença] ou "sem trilha" | [Inventário de Assets](../../02-marca-visual/03-inventario-de-assets.md) |
| Momento mais importante | Padrão: aterrissagem do gancho + CTA · [PREENCHER: tempos exatos, ex. 0:00.4 e 0:13.2] | [Template de Roteiro](../../05-roteiro-e-copy/01-template-de-roteiro.md) |
| Evitar | [PREENCHER: ex. sons "de videogame", risers longos] | [Posicionamento & Voz](../../01-fundacao/03-posicionamento-e-voz.md) |

## 🔊 Assinatura sonora OpenMind (proposta) [VALIDAR]

Ponto de partida, não checklist: se o áudio existente já vende o momento, não acrescente nada.

| Gesto visual | Som | Caráter | Nível |
|---|---|---|---|
| A estrela de 4 pontas acende (ignição, "insight") | **Chime de vidro** | Cristalino, curto, cauda suave | Acento principal — reservado |
| Anel orbital abre / streak de transição | **Whoosh orbital** | Ar + leve brilho, cresce no trecho mais rápido | Médio |
| Aterrissagem de objeto pesado (orbe, moeda, nó) | **Thump suave** | Grave curto, sem "boom" de trailer | Médio |
| Pops de UI, chips, contadores | **Tick** | Seco, agudo | Baixo |
| Botão pressionado pelo cursor/toque | **Click** | No frame em que o botão afunda | Baixo a médio |

**Regras do P6 aplicadas à OpenMind** (fonte: [P6](../base/P6-sound-design.md)):

- Sincronize a **parte significativa** do som, não o início do arquivo: clique quando o botão afunda, whoosh crescendo no trecho mais rápido, impacto onde o movimento para ou faz contato.
- **Um gesto = um som.** Vários gráficos animando como um gesto só recebem um som.
- O **acento mais forte** fica para o momento mais importante (gancho e CTA). Passagens quietas continuam quietas.
- **A voz manda.** Se um efeito mascarar uma palavra: abaixe, encurte, suavize ou remova o efeito antes de mexer na voz. Nunca abaixe a trilha inteira para abrir espaço para um som decorativo.
- Panorâmica esquerda/direita só quando o movimento na tela motiva.

## 📚 Biblioteca de SFX OpenMind [PREENCHER]

| Nome | Arquivo | Uso | Licença |
|---|---|---|---|
| *Exemplo — chime-vidro-01* | *sfx/chime-vidro-01.wav* | *Ignição da estrela* | *[PREENCHER: fonte e tipo de licença]* |
| [PREENCHER] | [PREENCHER] | Whoosh orbital | [PREENCHER] |
| [PREENCHER] | [PREENCHER] | Thump suave | [PREENCHER] |
| [PREENCHER] | [PREENCHER] | Tick de UI | [PREENCHER] |
| [PREENCHER] | [PREENCHER] | Click de botão | [PREENCHER] |

> **Música:** só trilha licenciada e registrada na ficha. Contas comerciais têm biblioteca de música restrita no Instagram [VERIFICAR]; nunca suba música sem direitos.

## 📋 PROMPT — copie

```text
Aplique a CAMADA DE MARCA OpenMind (motion/06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) e a CAMADA DE ESTILO MESTRE (motion/06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md: densidade, ritmo, tipografia cinética e o Padrão "nada simples") e siga o prompt base P6 (motion/06-fabrica-de-prompts/base/P6-sound-design.md) com estas adaptações:

VÍDEO: [caminho do corte final — picture lock]
BIBLIOTECA: [pasta de SFX da OpenMind]
MOMENTO MAIS IMPORTANTE: [ex.: gancho em 0:00.4 e CTA em 0:13.2]

1. Imagem, timing e gráficos permanecem intocados. Use só as gravações da biblioteca OpenMind, nunca substitutos gerados. Se faltar um arquivo ou ele estiver inutilizável, diga qual.
2. Assista ao corte inteiro com o áudio original e ouça cada efeito antes de escolher (não confie no nome do arquivo).
3. Use a assinatura sonora OpenMind como ponto de partida: chime de vidro quando a estrela de 4 pontas acende; whoosh orbital no anel/streak de transição, crescendo no trecho mais rápido; thump suave nas aterrissagens pesadas; tick nos pops de UI e contadores; click no frame em que o botão afunda. Um gesto = um som.
4. Reserve o acento mais forte para a aterrissagem do gancho e para o CTA. Passagens quietas continuam quietas.
5. A voz é a referência de volume. Se um efeito mascarar uma palavra, abaixe, encurte, suavize ou remova o efeito antes de mexer na voz. Não abaixe a trilha inteira para abrir espaço para um som decorativo.
6. Panorâmica sutil só quando o movimento na tela motiva.
7. Música: somente trilha licenciada registrada na ficha da produção.
8. Checagem: compare com o original em nível igual (para "mais alto" não passar por "melhor"), ouça em volume baixo (a fala continua fácil de entender e nenhum gráfico pequeno soa maior que a ação), cace clipping, batidas duplas, caudas abruptas e drift. True peak final ≤ −1 dBTP; loudness integrado de referência ~−14 LUFS [VERIFICAR], sem comprimir a mixagem inteira só para ficar mais alto.

ENTREGAS: vídeo mixado (mesma resolução e fps do master) + WAV de duração total só com os efeitos, alinhado em 00:00 com silêncio preservado entre os cues + lista de cues (tempo · som · motivo).
TESTE DE SUCESSO: com os efeitos mudos, o movimento perde peso ou clareza; com eles, nota-se mais o movimento do que os sons.
```

### Medir antes de entregar

```bash
# Loudness integrado (LUFS) e true peak (dBTP) do vídeo mixado
ffmpeg -hide_banner -i OM-R001_v01_mix.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -n 12
# Conferir que o WAV de efeitos tem a mesma duração do vídeo
ffprobe -v error -show_entries format=duration -of csv=p=0 OM-R001_v01_mix.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 OM-R001_v01_sfx-only.wav
```

## 🧳 Versão autocontida (fora do repositório)

1. Cole o bloco de prompt do [OM-00 · Camada de Marca](OM-00-camada-de-marca.md) (só as partes de marca e proibições bastam).
   - Logo depois, o bloco da [OM-06 · Camada de Estilo Mestre](OM-06-camada-estilo-mestre.md).
2. Cole o texto original do [P6](../base/P6-sound-design.md).
3. Cole o bloco acima, trocando caminhos `motion/...` por "as regras coladas acima"; anexe o vídeo e os arquivos de SFX.

## 🔎 Checklist pós-mix

Itens de áudio do [Checklist de QC](../../08-qualidade/02-checklist-qc.md) e do [Scorecard](../../08-qualidade/01-scorecard.md), mais:

- [ ] True peak ≤ −1 dBTP medido (não "no ouvido")
- [ ] Nenhuma palavra mascarada por efeito; teste em volume baixo aprovado
- [ ] Zero batidas duplas e zero caudas cortadas
- [ ] WAV só de efeitos com a duração exata do vídeo, alinhado em 00:00
- [ ] Licença da trilha e dos SFX registrada na ficha da produção

## 🗂️ Histórico de versões

| Versão | Data | Mudança | Autor |
|---|---|---|---|
| v1 | 2026-12-19 | Criação a partir do P6 + proposta de assinatura sonora | Claude |

---
### ✅ Critério de pronto
- [ ] Assinatura sonora (chime, whoosh, thump, tick, click) validada pelo dono
- [ ] Biblioteca de SFX com pelo menos 1 arquivo licenciado para cada som da assinatura
- [ ] Fonte de trilhas licenciadas definida no [Inventário de Assets](../../02-marca-visual/03-inventario-de-assets.md)
- [ ] Primeira mixagem aprovada no teste com/sem efeitos e registrada na ficha da produção
