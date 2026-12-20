# 🛰️ Decisões & Changelog

> **Módulo:** 00 · Comando · **Status:** 🔵 Base pronta
> **Para que serve:** a memória oficial da ÓRBITA: o que foi decidido, por quê e quando. Decisão registrada só muda com nova aprovação.
> **Depende de:** — · **Alimenta:** todos os documentos · [CLAUDE.md](../CLAUDE.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

---

## 1. Registro de decisões

| ID | Data | Decisão | Motivo | Status |
|---|---|---|---|---|
| D-001 | 2026-12-19 | Criar a **ÓRBITA** como divisão de motion em `motion/`, com 14 módulos (00–13) | Pedido da OpenMind: um sistema completo, preenchível e executável pelo Claude | ✅ Ativa |
| D-002 | 2026-12-19 | Adotar o documento *Premium Animations — Zane Hoyer* (6 prompts + 10 imagens) como base técnica → [FONTE-001](../12-referencias/00-registro-de-fontes.md) | Padrão de qualidade de referência definido pela OpenMind | ✅ Ativa |
| D-003 | 2026-12-19 | Prompts base preservados palavra por palavra em `base/`; adaptações só em `openmind/` | Rastreabilidade: sempre dá para voltar ao original | ✅ Ativa |
| D-004 | 2026-12-19 | Paleta OpenMind derivada da logo (tokens `om.*`) | A logo é a única fonte visual oficial até agora → [Brand Bible](../02-marca-visual/01-brand-bible.md) | ⏳ VALIDAR |
| D-005 | 2026-12-19 | Tipografia proposta: Inter Tight · Inter · Anton · Instrument Serif | Gratuitas (OFL), cobrem acentos do PT-BR, renderizam em código, Canva e Figma | ⏳ VALIDAR |
| D-006 | 2026-12-19 | Símbolo herói = o orbe da logo (vidro + estrela de 4 pontas + anel orbital) | Coerência total entre logo e vídeos → [Universo 3D](../02-marca-visual/02-universo-3d.md) | ⏳ VALIDAR |
| D-007 | 2026-12-19 | Formato principal: Reels 9:16 com master 4K (2160×3840) e entrega 1080×1920 | Instagram é o canal; o master 4K permite recortes e reuso | ✅ Ativa |
| D-008 | 2026-12-19 | Gate 2 obrigatório: 6 style frames + contact sheet aprovados antes de animar | Regra de todos os prompts base; evita o retrabalho mais caro | ✅ Ativa |
| D-009 | 2026-12-19 | Mínimo de 85/100 no [Scorecard](../08-qualidade/01-scorecard.md) para publicar; ≥ 95 = Padrão Insano | Torna "qualidade insana" mensurável | ✅ Ativa |
| D-010 | 2026-12-19 | Renders e frames fora do git (`render/`, `frames/` no `.gitignore`) | Arquivos grandes; masters vão para [PREENCHER: armazenamento] | ✅ Ativa |
| D-011 | 2026-12-19 | Imagens de referência salvas como JPEG q92 em resolução original | Repositório leve, sem perda visível | ✅ Ativa |
| D-012 | 2026-12-19 | Todo conteúdo novo entra pelo [Protocolo de Entrada](06-protocolo-de-entrada.md) com um ID FONTE-### | Preparar o sistema para enriquecimento contínuo | ✅ Ativa |
| D-013 | 2026-12-19 | Sem logo fixo nos Reels; a marca aparece no end card (≤ 1 s) | Retenção e cara de conteúdo, não de anúncio | ⏳ VALIDAR |
| D-014 | 2026-12-19 | **Estilo Mestre obrigatório:** todo vídeo da OpenMind segue o DNA de design, ritmo e criativo extraído dos 16 vídeos da FONTE-004, adaptado à marca ([Estilo Mestre](../14-estilo-mestre/README.md)) | Pedido explícito do dono: "nenhum vídeo simples, todos nesse nível de design" | ✅ Ativa |
| D-015 | 2026-12-19 | **Padrão "nada simples"** é eliminatório no Gate 3, antes do scorecard ([critérios](../14-estilo-mestre/08-padrao-nada-simples.md)) | Garantir na prática a D-014, com metas numéricas medidas nas referências | ✅ Ativa |
| D-016 | 2026-12-19 | Prompt de toda produção = OM-00 + **OM-06** + formato + brief ([OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)) | Levar o estilo para dentro da IA de produção | ✅ Ativa |
| D-017 | 2026-12-19 | Vídeos de referência passam pelo [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md) (frames a cada 50 ms + transcrição + métricas) e ganham dossiê no molde | Padronizar o aprendizado contínuo com material novo | ✅ Ativa |
| D-018 | 2026-12-20 | Peças no padrão das referências são renderizadas pelo **motor** ([`ferramentas/motor/`](../ferramentas/motor/README.md): Node + canvas, porta revisada do kit FONTE-008) com estilos de camada de After Effects em todo texto; o render HTML/Playwright fica para peças simples e carrosséis | Os quadros em HTML foram reprovados pelo dono ("horríveis"); o motor reproduz luz, volume, motion blur e 3D no nível do V11 | ♻️ Substituída por D-024 (o motor canvas fica como legado) |
| D-019 | 2026-12-20 | **Auditoria pesada** obrigatória antes do Padrão "nada simples": `auditar.py video` (regras G1–G9 contra o envelope medido em 60 quadros das referências), folha lado a lado, linha do tempo e checklist dedo a dedo ([Auditoria](../ferramentas/auditoria/README.md)) | Pedido explícito do dono: "coloque uma auditoria pesada… preciso que fique no mesmo nível de design das referências" | ✅ Ativa |
| D-020 | 2026-12-20 | A logo vem **só** dos arquivos oficiais da FONTE-009 recortados com alpha (`assets/marca/logos/`); o Orbe da logo é o Orbe dos vídeos | Pedido do dono ("Use as logos"); acaba com logos redesenhadas ou deformadas | ✅ Ativa |
| D-021 | 2026-12-20 | Objetos-herói são **3D reais** renderizados no Blender (bpy, Cycles, câmera ortográfica, luz do mundo); ícone chapado não substitui objeto | Lição do kit e do V11: o objeto físico é parte central do "nível" visual | ✅ Ativa |
| D-022 | 2026-12-20 | A biblioteca de 28 paletas (`paletas.json` v1) e os combos v1/v2 foram **aposentados**. Cor = estilo medido das referências: tela clara neutra, 1 acento pelo assunto (0,3–4,5 % da tela), mundos que mudam com a história ([Sistema de Cores](../14-estilo-mestre/10-sistema-de-cores.md), `combos-de-cor.json` v3.0) | O dono reprovou os combos e pediu "fundo branco e cores conforme o que acontece", como nas referências | ✅ Ativa |
| D-023 | 2026-12-20 | Referência **visual** = vídeos só de motion (V03, V09, V10, V11, V04B; V04A é híbrido). Vídeos com pessoas = referência de **conteúdo e técnica** (ganchos, roteiro, edição) | Instrução do dono | ✅ Ativa |
| D-024 | 2026-12-20 | O motor de motion passa a ser o **EffectCraft** (clone open source do After Effects em Rust, licença MIT OR Apache-2.0), operado pela camada `orbita_ec` + `ec.py` ([EffectCraft na ÓRBITA](../ferramentas/effectcraft/README.md)). A IA monta a cena em Python ou em ExtendScript (.jsx, o DOM real do AE) e o EffectCraft renderiza | Pedido do dono: "faça uma engenharia reversa [do After Effects] e transforme em um app que uma IA consiga operar fácil… usa esse GitHub"; os vídeos do motor canvas foram reprovados | ✅ Ativa |
| D-025 | 2026-12-20 | O **v1 da OM-R000** (teclas 3D "Ctrl + C", "Copiar.") **não é base**. A ideia foi vista como criativa e o vídeo melhorou, mas ainda está ruim e tem vários pontos de atenção. Serve para aprender com os erros, não como molde | Parecer do dono: "o vídeo não deve virar base porque ainda está ruim, mas já melhorou, tem vários pontos de atenção" | ✅ Ativa |
| D-026 | 2026-12-20 | Os vídeos têm **~40 s em média** e todo vídeo **apresenta a OpenMind** ([RV-70](../04-motor-viral/06-livro-de-regras-virais.md)). Substitui o padrão antigo de 15–45 s e o "padrão de 15 s" da retenção | Instrução do dono: "você deve apresentar a OpenMind e o vídeo ser mais longo… os vídeos devem ser de em média 40 segundos" | ✅ Ativa |
| D-027 | 2026-12-20 | **Quem assiste é o empresário, e ele quer resultado:** quanto aquilo vale a pena e quanto a empresa vai crescer. O roteiro nasce dessa pessoa ([Avatar & Público](../01-fundacao/02-avatar-e-publico.md) §0) e a dor é dita no estilo **"isso não escala"** ([Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) §4.1). Número de resultado só com dado real da OpenMind (`[PREENCHER]`) | Instrução do dono: "empresário hoje em dia quer saber de resultado, o quanto aquilo vale a pena e o quanto vai crescer na empresa, pense e imagine no tipo de pessoa que assistiria" | ✅ Ativa (o retrato da persona é hipótese até ser validado) |
| D-028 | 2026-12-20 | **Produção de vídeos pausada** até estudar os vídeos do YouTube que o dono vai mandar (modo 3, [Estudo de Vídeo](../ferramentas/estudo-de-video/README.md)). Vídeo do YouTube entra como **arquivo**: o YouTube bloqueia o download feito do servidor na nuvem | Instrução do dono: "para de fazer os vídeos por um minuto, vou te passar alguns vídeos do YouTube… para aprender como fazer" | ✅ Ativa |

### Modelo para nova decisão

```markdown
| D-0XX | AAAA-MM-DD | <o que foi decidido> | <por quê / dado que embasa> | ✅ Ativa / ⏳ VALIDAR / ♻️ Substituída por D-0YY |
```

---

## 2. Changelog

### v0.4 — 2026-12-20 · EffectCraft (After Effects por engenharia reversa) e nova direção de conteúdo
- **EffectCraft** ativado e adaptado para a IA operar: camada `orbita_ec` (cena em Python com validação pelo catálogo de 308 efeitos, 766 comandos e 76 presets), CLI única `ec.py` (doutor, construir, quadros, render, produzir com auditoria) e ExtendScript `.jsx` ([EffectCraft na ÓRBITA](../ferramentas/effectcraft/README.md)). Decisão D-024.
- **Parecer do dono sobre o v1 da OM-R000:** criativo e melhor, mas ainda ruim; não é base (D-025).
- **Nova direção de conteúdo:** vídeos de ~40 s em média que apresentam a OpenMind (D-026), falando com o empresário que quer resultado, no estilo "isso não escala" (D-027). RV-70, retenção, algoritmo e formatos atualizados; persona em [Avatar & Público](../01-fundacao/02-avatar-e-publico.md) §0; ganchos no [Banco de Ganchos](../04-motor-viral/03-banco-de-ganchos.md) §4.1.
- **Pausa na produção** para estudar os vídeos do YouTube do dono (D-028).

### v0.3 — 2026-12-20 · Motor, auditoria pesada, logos oficiais e método do vídeo viral
- **Motor de render** portado do kit (FONTE-008), revisado e documentado: estilos de camada do AE, motion blur por amostragem, fila dinâmica de workers, retomada (`--pular`), zoom rápido (`fxPasso`), Blender para objetos 3D (teclas, clima de luz por mundo).
- **Auditoria pesada** (`ferramentas/auditoria/`): envelope medido nas referências por mundo, regras G1–G9, folhas lado a lado e linha do tempo, checklist dedo a dedo, modo recriação.
- **Logos oficiais** (FONTE-009) recortadas com alpha.
- **OM-R000**: peça de calibração interna (13 s) feita do zero no motor, auditada e documentada como exemplo resolvido.
- **Estilo Mestre:** [Método do Vídeo Viral](../14-estilo-mestre/15-metodo-do-video-viral.md) e documentos do DNA.
- Decisões D-018 a D-023.

### v0.2 — 2026-12-19 · Estilo Mestre (FONTE-004)
- **FONTE-004** integrada: 16 gravações de tela de Reels → **10.710 frames** (1 a cada 50 ms), 16 transcrições com tempo por palavra e métricas de ritmo e cor ([Registro](../12-referencias/00-registro-de-fontes.md)).
- Novo módulo **[14 · Estilo Mestre](../14-estilo-mestre/README.md)**: 16 dossiês de vídeo (frames, falas, textos, shots, medidas, lições, receita de replicação e prompt técnico OpenMind) + DNA visual, de movimento, tipografia, método criativo, arquétipos, dicas de viralização, tradução OpenMind, Padrão "nada simples" e biblioteca de elementos.
- Nova camada de prompt **[OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md)**. Fábrica passa a ter 4 camadas.
- Nova ferramenta **[Estudo de Vídeo](../ferramentas/estudo-de-video/README.md)**. Decisões D-014 a D-017.

### v0.1 — 2026-12-19 · Arquitetura inicial
- Estrutura completa criada: 14 módulos, mapa no [README](../README.md), manual do agente em [CLAUDE.md](../CLAUDE.md).
- **FONTE-001** integrada: 6 prompts base (P1–P6) preservados + resumos em PT-BR + 10 imagens de referência salvas e analisadas na [Galeria](../12-referencias/01-galeria-prompt-base.md).
- **FONTE-002** integrada: logo OpenMind → paleta extraída por medição + diagnóstico do arquivo (sem canal alpha, xadrez embutido).
- **FONTE-003** integrada: dados do Instagram verificados em 2026-12-19 (sinais de ranking, skip rate, grade 3:4, safe zones, Trial Reels).
- Camada de marca [OM-00](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) + prompts de formato OM-01 a OM-05.
- Ferramenta [`progresso.py`](../ferramentas/progresso.py) para acompanhar o preenchimento.

### Modelo de entrada

```markdown
### vX.Y — AAAA-MM-DD · <título curto>
- <o que mudou> (fonte: FONTE-0XX / K## / D-0XX)
```

---
### ✅ Critério de pronto
- [ ] Todas as decisões ⏳ VALIDAR aprovadas ou substituídas
- [ ] Toda mudança relevante desde v0.1 registrada no changelog
- [ ] Nenhuma decisão contradiz outra ativa
