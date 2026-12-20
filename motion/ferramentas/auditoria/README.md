# 🔬 Auditoria pesada: o gate antes de qualquer entrega

> **Módulo:** Ferramentas · Auditoria · **Status:** 🔵 Base pronta
> **Para que serve:** impedir que qualquer quadro ou vídeo chegue ao dono abaixo do nível das referências de motion puro (V03, V04B, V09, V10, V11). O dono pediu "uma auditoria pesada" depois de reprovar quadros chapados. Esta ferramenta mede, compara, reprova e obriga o auditor a olhar.
> **Depende de:** [quadros-chave das referências](../../assets/referencias-videos/) · [Motor](../motor/README.md) · **Alimenta:** [Scorecard](../../08-qualidade/01-scorecard.md) · [Padrão "nada simples"](../../14-estilo-mestre/08-padrao-nada-simples.md) · [Pipeline](../../07-producao/01-pipeline-e-aprovacoes.md)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-20

---

## 1. As três camadas da auditoria
| Camada | O que pega | Como |
|---|---|---|
| **1. Regras duras (automático)** | o que reprova sozinho: resolução, preto absoluto, trecho parado, quadro 1 vazio, cores vivas demais, pouca tela clara, ritmo lento | `auditar.py video` → G1–G7 |
| **2. Envelope de design (automático)** | quadro "fora da família" das referências: luz, contraste, detalhe, bordas, ocupação, vinheta, cor viva, fundo chapado, nitidez. Medido **por mundo** (claro × escuro), porque as referências alternam os dois | `auditar.py envelope` (uma vez) + `video` → G8–G9 |
| **3. Olho humano dedo a dedo (obrigatório)** | o que métrica não vê: hierarquia tipográfica, 3D físico, motion blur sem degrau, verdade dos fatos, zonas seguras, cara de IA | `folha-lado-a-lado.jpg` + `linha-do-tempo.jpg` + checklist de 15 itens no `auditoria.md` |

O gate só abre com **as três** aprovadas. Automático aprovado com checklist incompleto continua reprovado.

## 2. Como rodar (da raiz do repositório; só numpy + Pillow + ffmpeg)
```bash
python3 -I motion/ferramentas/auditoria/auditar.py envelope                       # refaz envelope.json (60 quadros-chave hoje)
python3 -I motion/ferramentas/auditoria/auditar.py video VIDEO.mp4 --saida PASTA    # laudo + folhas
python3 -I motion/ferramentas/auditoria/auditar.py recriacao ORIGINAL.mp4 RECRIACAO.mp4 --saida PASTA   # só engenharia reversa
```

## 3. Regras automáticas
| ID | Regra | Por quê (origem) |
|---|---|---|
| G1 | 1080 × 1920 a 30 fps | [Specs](../../07-producao/02-specs-instagram-e-render.md) |
| G2 | nenhum quadro com > 0,5 % de pixels em preto absoluto (RGB < 8) | mundos escuros do V11 são **tingidos** (o kit mediu: nunca preto) |
| G3 | nenhum trecho estático > 0,25 s | V06: 75,5 % dos quadros com movimento, maior parada 0,25 s |
| G4 | quadro 1 com conteúdo (ocupação ≥ 2 %) | as 4 aulas do lote A e o V11: a primeira palavra existe no primeiro quadro |
| G5 | ≤ 2 cores vivas por quadro em ≥ 95 % dos quadros | tela neutra + tinta + 1 acento (medido em V03–V11) |
| G6 | tela clara ≥ 40 % do tempo | o mundo claro é a casa; escuro é o contraste dramático |
| G7 | ≥ 1,5 evento visual/s | showcases medidos: 3,2–4,1 eventos/s; anúncios: 1 frase = 1 cena de 1,5–3 s |
| G8 | ≤ 2 métricas com mediana fora de p10–p90 do envelope (por mundo) | família visual das referências |
| G9 | mundo claro não chapado (fundo_plano ≤ p90 das refs) | grade de pontos + vinheta + ponto de luz do V11 |

## 4. O que a ferramenta NÃO faz
- Não lê texto (sem OCR): a verdade dos fatos e a hierarquia tipográfica são do checklist.
- Não julga gosto. Mede **distância da família** das referências; quadro dentro do envelope ainda pode ser feio. Por isso a camada 3 é obrigatória.
- Modo `recriacao`: PSNR/SSIM/ΔE só fazem sentido para **recriação** (engenharia reversa). Peça original da OpenMind se audita pelo modo `video`. Nunca use pixels do original na recriação (regra anti-trapaça do kit).

## 5. Limiares do modo recriação (do kit do dono)
PSNR ≥ 30 · SSIM ≥ 0,95 · pior célula (grade 4×6) ≥ 0,85 · ΔE ≤ 3 · F1 de bordas ≥ 0,8 · nitidez 0,75–1,33 · erro temporal ≤ 4. O kit chegou a PSNR 21,5 / SSIM 0,89 e reportou isso honestamente: **relatar o número real, nunca maquiar.**

### ✅ Critério de pronto
`auditoria.md` com automático ✅, 15/15 itens marcados e o parecer escrito, salvo na pasta da produção (`13-producoes/OM-…/auditoria/`).
