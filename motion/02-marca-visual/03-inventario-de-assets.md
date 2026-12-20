# 💎 Inventário de Assets

> **Módulo:** 02 · Marca Visual · **Status:** 🔴 Vazio (faltam arquivos) · 🔵 estrutura pronta
> **Para que serve:** o inventário de tudo de que a ÓRBITA precisa para produzir: o que já temos, o que está com defeito e o que falta pedir.
> **Depende de:** [Brand Bible](01-brand-bible.md) · [Protocolo de Entrada](../00-comando/06-protocolo-de-entrada.md) · **Alimenta:** [Stack & Setup](../07-producao/03-stack-e-setup.md) · [OM-00 · Camada de marca](../06-fabrica-de-prompts/openmind/OM-00-camada-de-marca.md) · [OM-04 · Sound Design](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md) · [Universo 3D](02-universo-3d.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-19

---

## 1. ⚠️ Alerta: o arquivo atual da logo não serve para vídeo

![Logo atual da OpenMind](../../Logotipo%20OpenMind%20em%20Vidro%20Azul.png)

**Verificado em 2026-12-19** no arquivo `Logotipo OpenMind em Vidro Azul.png` (raiz do repositório):

| Checagem | Resultado |
|---|---|
| Dimensões | 1695 × 928 px |
| Modo de cor | **RGB, sem canal alpha** (não há transparência de verdade) |
| Fundo | **Xadrez de “transparência” desenhado na imagem** (quadrados brancos e cinza-claros) |
| Consequência | Sobre o fundo navy dos vídeos, o xadrez **aparece**. O arquivo não serve para composição, só como referência visual |

**Enquanto o arquivo certo não chega:**
- Usar a imagem atual só como **referência** de forma, cor e material (ela já alimentou a paleta da [Brand Bible](01-brand-bible.md)).
- **Nunca** redesenhar o wordmark OPENMIND em fonte parecida. O wordmark vem sempre do arquivo oficial.
- Recorte automático como paliativo: possível, mas o anel de vidro translúcido e os brilhos ficariam com franjas **[VALIDAR antes de usar]**.

---

## 2. Inventário

Legenda: ✅ ok · ⚠️ com defeito · ❌ falta · ⏳ a baixar · ❓ não sabemos se existe

| # | Asset | Arquivo / local | Status | Ação | Responsável |
|---|---|---|---|---|---|
| A01 | Logo completa (símbolo + wordmark) | `Logotipo OpenMind em Vidro Azul.png` (raiz) | ⚠️ sem alpha, com xadrez embutido | Pedir **PNG com alpha real**, ≥ 3840 px de largura | [PREENCHER: nome] |
| A02 | Logo vetorial (SVG / AI / PDF) | — | ❌ | Pedir o arquivo-fonte do designer | [PREENCHER: nome] |
| A03 | Símbolo isolado (orbe + estrela de 4 pontas + anel), PNG alpha 4K | — | ❌ | Pedir; é a referência do herói 3D ([Universo 3D](02-universo-3d.md)) | [PREENCHER: nome] |
| A04 | Versão monocromática / branca | — | ❌ | Pedir; serve para fundos fotográficos e marca d’água sutil | [PREENCHER: nome] |
| A05 | Avatar 1:1 (perfil do Instagram) | — | ❌ | 1080×1080 com o símbolo centralizado **[VALIDAR]** | [PREENCHER: nome] |
| A06 | Arquivo 3D do símbolo (.glb / .blend / .c4d) | — | ❓ [PREENCHER: existe?] | Se existir, acelera e padroniza o 3D | [PREENCHER: nome] |
| A07 | Fontes: Inter Tight, Inter, Anton, Instrument Serif (Google Fonts, OFL) | `motion/assets/fontes/` (a criar) | ⏳ [VALIDAR escolha] | Baixar e servir localmente no render ([Stack & Setup](../07-producao/03-stack-e-setup.md)) | Claude |
| A08 | Fonte original do wordmark | — | ❓ [PREENCHER: nome da fonte da logo, se houver] | Só para referência; o wordmark sempre vem do arquivo | [PREENCHER: nome] |
| A09 | Biblioteca de SFX (**gravações reais**) | — | ❌ [PREENCHER: fonte e licença] | O [P6](../06-fabrica-de-prompts/base/P6-sound-design.md) exige as gravações enviadas, não substitutos gerados | [PREENCHER: nome] |
| A10 | Trilhas / músicas licenciadas | — | ❌ [PREENCHER: biblioteca e licença] | Contas comerciais têm biblioteca musical restrita no Instagram [VERIFICAR] | [PREENCHER: nome] |
| A11 | Footage talking-head | — | ❌ [PREENCHER: quem grava e onde fica] | Seguir o [guia de gravação](../07-producao/03-stack-e-setup.md#5-guia-de-gravação-talking-head) | [PREENCHER: nome] |
| A12 | Telas e gravações de tela do produto | — | ❌ [PREENCHER] | Viram texturas das telas de celular e widgets ([P1](../06-fabrica-de-prompts/base/P1-launch-film-1m.md)) | [PREENCHER: nome] |
| A13 | Fotos de equipe, bastidores e produto | — | ❌ [PREENCHER] | Conteúdo de conexão e prova | [PREENCHER: nome] |
| A14 | Provas reais (depoimentos, prints, números autorizados) | — | ❌ [PREENCHER] | Nunca inventar prova; guardar a autorização de uso | [PREENCHER: nome] |
| A15 | Ícones de UI (chips e botões) | — | ⏳ [PREENCHER: biblioteca escolhida] [VALIDAR] | Uma biblioteca só, traço consistente | Claude |
| A16 | Referências do prompt base (10 imagens) | `motion/assets/referencias-prompt-base/` | ✅ JPEG q92, resolução original | Análise na [Galeria do Prompt Base](../12-referencias/01-galeria-prompt-base.md) | — |
| A17 | Prompts base (6) | `motion/06-fabrica-de-prompts/base/` | ✅ texto original preservado | Ver [Fábrica de Prompts](../06-fabrica-de-prompts/README.md) | — |
| A18 | Paleta e tokens de cor | [Brand Bible](01-brand-bible.md) | 🔵 proposta [VALIDAR] | Aprovar ou ajustar os 7 tokens `om.*` | [PREENCHER: nome] |

---

## 3. Pedido pronto (copie e envie para quem tem os arquivos)

```text
Oi! Para a nossa divisão de motion produzir vídeos com a marca OpenMind, preciso dos arquivos abaixo:
1. Logo completa em PNG com fundo transparente de verdade (canal alpha), com pelo menos 3840 px de largura
2. Logo em vetor (SVG, AI ou PDF)
3. Só o símbolo (orbe + estrela + anel), em PNG transparente, 4K
4. Versão branca / monocromática da logo
5. Se existir: o arquivo 3D do símbolo (.glb, .blend ou .c4d) e o nome da fonte usada no wordmark
Obs.: o arquivo que temos hoje tem o “xadrez” de transparência desenhado no fundo, então não dá para usar em vídeo.
```

---

## 4. Convenção de nomes

Padrão: `om_<tipo>_<descricao>_<variante>_<largura>.<ext>`, em minúsculas, sem espaço e sem acento. Use hífen dentro da descrição e underline entre campos.

| Tipo | *Exemplos* |
|---|---|
| Logo | `om_logo_completa_alpha_3840.png` · `om_logo_completa_vetor.svg` · `om_logo_branca_alpha_3840.png` |
| Símbolo | `om_simbolo_orbe-anel-estrela_alpha_2048.png` |
| SFX | `om_sfx_whoosh-orbital_01.wav` · `om_sfx_clique-vidro_02.wav` |
| Música | `om_musica_<titulo>_<licenca>.wav` |
| Footage | `om_footage_OM-R001_take02.mov` |
| Telas do produto | `om_ui_<tela>_<data>.png` |

---

## 5. Onde cada coisa mora

| Tipo de arquivo | Onde | Por quê |
|---|---|---|
| Documentos, prompts, código das cenas, imagens leves (< 5 MB) **[VALIDAR]** | Este repositório (git) | Versionado e legível pelo Claude |
| Footage, masters, WAV, arquivos-fonte pesados | [PREENCHER: Google Drive / Dropbox / outro] · link: [PREENCHER: link da pasta] | O git não é lugar de vídeo (o GitHub recusa arquivos acima de 100 MB) |
| Frames e renders intermediários | `13-producoes/<ID>/frames` e `/render` (fora do git) | Descartáveis e regeneráveis |

---

## 6. Como enviar assets novos

1. **Arquivos leves:** suba pelo GitHub (botão *Add file → Upload files*) na pasta `motion/_entrada/`. O limite por arquivo no upload pelo navegador é de 25 MB [VERIFICAR].
2. **Arquivos pesados:** suba no armazenamento externo e cole o link em `motion/_entrada/`.
3. Diga ao Claude: *“chegaram assets novos na entrada”*. Ele confere, renomeia no padrão, move para o lugar certo e atualiza esta tabela. Detalhes em [Protocolo de Entrada](../00-comando/06-protocolo-de-entrada.md) e em [`_entrada/`](../_entrada/README.md).

---
### ✅ Critério de pronto
- [ ] Logo PNG com alpha real (≥ 3840 px) e vetor recebidos e catalogados
- [ ] Símbolo isolado e versão monocromática recebidos
- [ ] Fontes validadas, baixadas e carregando no render
- [ ] Biblioteca de SFX e fonte de músicas licenciadas definidas
- [ ] Armazenamento externo definido, com link nesta página
