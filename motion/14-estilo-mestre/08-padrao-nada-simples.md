# 🎨 Padrão "nada simples"

> **Módulo:** 14 · Estilo Mestre · **Status:** 🔵 Base pronta (aplicado na [OM-R000](../13-producoes/OM-R000-calibracao/ficha-de-producao.md))
> **Para que serve:** a régua **eliminatória** que separa o motion da OpenMind de um "slide animado". O dono reprovou o perfil antigo e os primeiros quadros da ÓRBITA por serem simples, iguais e com cara de IA. Aqui "simples" vira número: o que um quadro, uma cena e um vídeo precisam ter, no mínimo, para ficarem no nível das referências de motion puro (V03, V04B, V09, V10, V11). Vem **antes** do [Scorecard](../08-qualidade/01-scorecard.md): reprovou aqui, nem pontua.
> **Depende de:** [DNA Visual](01-dna-visual.md) · [DNA de Movimento](02-dna-de-movimento.md) · [Tipografia](03-tipografia-e-texto.md) · [Sistema de Cores](10-sistema-de-cores.md) · [Auditoria pesada](../ferramentas/auditoria/README.md) · **Alimenta:** [Pipeline (Gate 3)](../07-producao/01-pipeline-e-aprovacoes.md) · [Scorecard](../08-qualidade/01-scorecard.md) · [Método do vídeo viral §7](15-metodo-do-video-viral.md#7-gate-de-qualidade-de-motion-o-que-reprova) · [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 0. O que é "simples" (a definição que reprova)

> Um vídeo é **simples** quando dá para descrever qualquer quadro dele como "um fundo + um texto". As referências nunca deixam isso acontecer: todo quadro tem **luz, profundidade, matéria e movimento**, e todo segundo tem **eventos**.

Três perguntas resolvem 80 % dos casos:
1. **Pausa em qualquer quadro:** há pelo menos 4 das 7 camadas da §1?
2. **Assiste 1 segundo qualquer:** acontecem pelo menos 2 coisas (entra, troca, sai, conta, clica, a câmera muda de direção)?
3. **Põe ao lado da referência mais próxima** ([folha lado a lado](../ferramentas/auditoria/README.md)): parece do mesmo "nível" ou parece um rascunho dela?

---

## 1. As 7 camadas de um quadro "não simples"

Medido nos quadros-chave de V03, V04B, V09, V10 e V11 ([envelope da auditoria](../ferramentas/auditoria/envelope.json)). **Mínimo por quadro: 4 de 7. Nos quadros de capa e de reveal: 6 de 7.**

| # | Camada | O que é | Como reconhecer | No motor |
|---|---|---|---|---|
| 1 | **Mundo com luz** | fundo que tem fonte de luz: halo gaussiano, vinheta, contraluz | o centro é mais claro (ou mais quente) que os cantos; nada de cor chapada | `C.mundoClaro` / `C.mundoEscuro` + `L.halo` |
| 2 | **Textura** | grade de pontos que anda com a câmera, grão, ruído fino | o fundo "vibra" quando a câmera anda | `L.pontos` + `grao` do projeto |
| 3 | **Objeto com matéria** | objeto 3D (Blender) ou forma com bisel e sombra, ligado à palavra | tem luz, sombra de contato e reflexo coerentes com o mundo | sprite com `--clima` · `L.shape` com preset |
| 4 | **Texto esculpido** | texto com estilo de camada (bisel, extrusão, sombra de contato + longa) | a letra tem volume e "pousa" no mundo | `L.text(..., { fx })` |
| 5 | **Profundidade** | ≥ 3 planos: fundo, plano do texto, primeiro plano fora de foco | algo borrado na frente ou atrás do plano focal | blur e brilho por `z`; câmera por camada (paralaxe) |
| 6 | **Detalhe de interface ou desenho** | pílula, cursor, contador, traço (Trim Paths), anel, cartão | um elemento pequeno que "conta" algo além do texto | [`efeitos.js`](../ferramentas/motor/efeitos.js) |
| 7 | **Movimento visível no quadro parado** | motion blur, rastro, desfoque de entrada | o quadro pausado mostra direção | `mb`/`shutter` da cena |

---

## 2. Mínimos por vídeo (eliminatórios)

| # | Exigência | Mínimo | Alvo (referências) | Como medir |
|---|---|---|---|---|
| N-01 | Eventos visuais por segundo | **≥ 1,5** | 3,2–4,1 nos showcases; ≈ 3,3 no V11 | `auditar.py` (G7) |
| N-02 | Maior trecho parado | **≤ 0,25 s** | 0,25 s (V06) | G3 |
| N-03 | Cortes ou trocas de cena por minuto | **≥ 15** | 26,6 (V11) | G7 + contagem na linha do tempo |
| N-04 | Tempo com câmera ou transição em movimento | **≥ 30 %** | 42,4 % (V11) | linha do tempo da auditoria |
| N-05 | Mundos (claro × escuro) | **≥ 2**, com tela clara ≥ 40 % do tempo | V11 alterna 5–6 vezes | G6 |
| N-06 | Objetos com matéria (3D ou forma com bisel) | **≥ 1 por cena** de 1,5 s ou mais | V11: objeto em quase toda cena | olho + folha de contato |
| N-07 | Texto de display com estilo de camada | **100 %** | 100 % no V11 | olho |
| N-08 | Profundidade (≥ 3 planos) | **≥ 50 %** das cenas | V09, V11 | olho |
| N-09 | Motion blur em todo movimento rápido | **100 %**, com 16–22 amostras no rápido | kit (L06) | quadro pausado no meio do movimento |
| N-10 | Quadro 0 com conteúdo | **sim** | 100 % das referências | G4 |
| N-11 | Dentro do envelope das referências | **≤ 2 métricas** fora de p10–p90 por mundo | — | G8 |
| N-12 | Efeito de assinatura (varredura, flare da ✦, glitch) | **≤ 1 de cada** | 1× | olho |
| N-13 | Transições diferentes | **≥ 3 famílias** num vídeo de 15 s+ (corte seco, chicote, mergulho, corte casado, onda) | V11 usa 5 | linha do tempo |
| N-14 | Cores vivas por quadro | **≤ 2** em ≥ 95 % dos quadros | 1 acento + 1 semântica | G5 |

---

## 3. Checklist por cena (antes de renderizar o vídeo inteiro)

- [ ] A cena tem um **papel** na história (gancho, dor, virada, prova, CTA) e o visual diz isso sem o texto.
- [ ] **Primeiro quadro** da cena já tem conteúdo (corte em movimento, não "entra do nada").
- [ ] **4 de 7 camadas** em todo quadro; **6 de 7** no reveal.
- [ ] A **câmera** faz alguma coisa o tempo todo: empurra, deriva, segue, mergulha, chicoteia.
- [ ] O texto tem **hierarquia** (contexto pequeno + sentido grande) e **1 palavra** colorida, no máximo.
- [ ] O **objeto** está inteiro com margem, ou cortado de propósito e com força (sangrando pelos dois lados). Nunca "encostando" na borda.
- [ ] A frase está **inteira e legível** por ≥ 1,2 s em algum momento.
- [ ] O que é **rápido tem rastro**; o que é lento tem **micro-movimento** (flutuação, respiração, brilho).
- [ ] Mundo escuro: luz de **um canto** + brilho atrás do texto + objetos escuros e borrados por profundidade + **texto branco** + piso de preto (`C.piso`).
- [ ] Mundo claro: halo central + grade + vinheta; **nunca** cinza chapado.

---

## 4. Os sinais de "simples" (e o conserto)

| Sinal | Como aparece | Conserto |
|---|---|---|
| "Slide" | texto parado no meio de um fundo liso por mais de 0,25 s | câmera viva + objeto + grade que anda |
| Elemento solitário | uma pílula ou um ícone sozinho num campo vazio | ponha o mundo em volta: objetos em profundidade, contexto de interface, luz |
| Corte para o vazio | primeiro quadro da cena só com fundo | a cena começa no meio do movimento (chicote já com conteúdo) |
| Tudo do mesmo tamanho | 3 linhas de texto iguais | contexto 40–50 % do tamanho do sentido |
| Objeto "encostado" | anel, cartão ou tecla tocando a borda | inteiro com ≥ 50 px de margem, ou sangrando de propósito |
| Escuro "cheio" | muitos objetos vivos no mundo escuro | 1 luz de canto, objetos escuros e borrados; a cor mora na luz |
| Efeito de vitrine | glow, glitch, RGB split e varredura empilhados | 1 efeito de assinatura por vídeo |
| Leitura cortada | a câmera segue o cursor e o começo da frase sai do quadro | a pílula cresce pelos dois lados, centrada |
| Movimento duro | chicote sem rastro, cópias em degrau | 16–22 amostras, obturador 0,9–1,0 |

---

## 5. Exemplo real: OM-R000 v1 → v2 (reprovada → corrigida)

A primeira versão da calibração foi reprovada na [auditoria](../13-producoes/OM-R000-calibracao/auditoria/auditoria.md) por exatamente estes sinais:

| Problema da v1 | Regra | Conserto na v2 |
|---|---|---|
| Busca parada 1,03 s (só a digitação mudava) | N-02 / G3 | câmera respira, teclas flutuam em paralaxe, push contínuo |
| Mundo escuro com 20 teclas vermelhas vivas, palavra vermelha, luz espalhada (ocupação 0,47; cor viva 0,19; centro tão escuro quanto os cantos) | N-11 / G8 | gramática do V11: luz de canto, texto branco, teclas escuras e borradas por profundidade, 12 teclas |
| Preto puro nas faces escuras das teclas 3D | G2 | `C.piso` ("Levels: preto de saída") |
| Quadro 160 vazio (chicote começava fora da tela) | N-10 por cena | o chicote começa com a cena já na tela |
| Pílula sozinha num campo vazio e frase cortada pela câmera | §4 "elemento solitário", "leitura cortada" | pílula centrada que cresce pelos dois lados + teclas em 3 planos |
| Orbe com o anel encostando na borda | §3 "objeto encostado" | raio 312 → 280 e sprite centrado |
| Cartão final parado nos últimos 0,37 s | N-02 | push contínuo, varredura de luz 1×, mão que relaxa depois do clique |

Os pares renderizados estão em [Bonito × Feio](13-bonito-x-feio.md).

---

### ✅ Critério de pronto
- [x] "Simples" definido em perguntas e números (7 camadas, 14 mínimos).
- [x] Cada mínimo tem a origem nas referências e a forma de medir.
- [x] Checklist por cena e sinais de "simples" com conserto.
- [x] Exemplo real reprovado → corrigido (OM-R000).
- [ ] Calibrar os mínimos N-03, N-04 e N-08 depois de 10 vídeos publicados, com os dados do [Laboratório](../11-laboratorio/01-kpis-e-metas.md) `[VALIDAR]`.
