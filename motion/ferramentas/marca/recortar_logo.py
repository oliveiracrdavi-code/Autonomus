"""ÓRBITA · recortar_logo.py: tira o "xadrez de transparência" impresso nas logos oficiais (JPG sem alfa) e gera PNG
com alfa de verdade, inclusive o brilho/halo semitransparente, para compor a logo em fundo claro OU escuro.

Por que existe: as logos oficiais (FONTE-009) chegaram como JPG com o xadrez cinza/branco do "fundo transparente"
desenhado DENTRO da imagem. Colocar esse JPG num vídeo mostra o xadrez; recortar no olho deixa franja branca no escuro.

Método (desmistura de cor, igual ao "unmult" do After Effects, com o fundo conhecido):
  1. fundo B ≈ cinza neutro claro (medido nas bordas da imagem).
  2. alfa suave α = clamp((|P − B| − piso) / D): quanto mais a cor se afasta do cinza do fundo, mais opaca.
  3. núcleo: a região da logo (pixels saturados) + furos AZULADOS preenchidos (brilhos brancos dentro do vidro e a
     estrela: medido azul − vermelho ≥ 2,8) + disco da orbe; furos NEUTROS ficam vazios (miolo das letras, vão do anel:
     medido azul − vermelho ≤ 1,2).
  4. cor desmisturada C = B + (P − B) / α: o halo azul vira azul semitransparente (funciona sobre qualquer fundo).
  5. componentes sem pixel saturado (ruído do falso fundo) são descartados.
Uso: python3 -I recortar_logo.py ENTRADA.jpg SAIDA.png [--piso 16] [--D 150] [--tinto 2.0] [--orbe auto|nao|cx,cy,r]
Requer numpy, scipy, Pillow.
"""
import argparse, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ap = argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('saida')
ap.add_argument('--piso', type=float, default=16.0, help='desvio do fundo abaixo do qual é fundo puro (variação do xadrez)')
ap.add_argument('--D', type=float, default=150.0, help='desvio a partir do qual o pixel é totalmente opaco')
ap.add_argument('--tinto', type=float, default=2.0, help='furo com média (azul − vermelho) acima disto é brilho da logo (preenche); abaixo é fundo')
ap.add_argument('--margem', type=int, default=24)
ap.add_argument('--orbe', default='auto', help="'auto' = acha o disco da orbe por RANSAC e o trata como opaco; 'nao' = desliga; ou cx,cy,r")
ap.add_argument('--furo-max', dest='furo_max', type=int, default=900, help='área máx. (px) de furo cercado que vira opaco')
ap.add_argument('--orbe-xmax', type=float, default=1.0, help='procura a orbe só em x < fração da largura (logo horizontal: 0.33)')
a = ap.parse_args()

P = np.asarray(Image.open(a.entrada).convert('RGB')).astype(np.float32)
H, W, _ = P.shape
borda = np.concatenate([P[:30].reshape(-1, 3), P[-30:].reshape(-1, 3), P[:, :30].reshape(-1, 3), P[:, -30:].reshape(-1, 3)])
neutros = borda[(borda.max(1) - borda.min(1)) < 6]
Bv = float(np.median(neutros))
B = np.full(3, Bv, np.float32)
dev = np.sqrt(((P - B) ** 2).sum(2))
sat = P.max(2) - P.min(2)

# núcleo: pixels claramente da logo (saturados ou escuros), limpos e com furos pequenos preenchidos
logo = (sat > 28) | (P.min(2) < Bv - 60)
logo = nd.binary_opening(logo, iterations=1)
logo_top = logo.copy()          # topologia dos furos: SEM o filtro de ruído (o filtro apaga trechos claros do anel e funde vãos)
lab, n = nd.label(logo)
if n:
    area = nd.sum(np.ones_like(lab), lab, index=np.arange(1, n + 1))
    satmax = nd.maximum(sat, lab, index=np.arange(1, n + 1))
    keep = np.zeros(n + 1, bool); keep[1:] = (area > 400) & (satmax > 80)
    logo = keep[lab]
# furos: o vão de fundo (miolo das letras, volta do anel) é CINZA NEUTRO (azul − vermelho ≤ 1,2 medido);
# o brilho da logo (estrela, aro de luz, reflexos) é levemente AZULADO (azul − vermelho ≥ 2,8 medido). Só o azulado
# é preenchido. O fechamento (closing) transforma frestas finas entre anel e orbe em furos que podem ser avaliados.
tinto = (P[..., 2] - P[..., 0])
fechado = nd.binary_closing(logo_top, iterations=4) | logo_top
lab2, n2 = nd.label(~fechado)
nucleo = logo.copy()
if n2:
    idx = np.arange(1, n2 + 1)
    media_tinto = nd.mean(tinto, lab2, index=idx)
    toca_borda = np.zeros(n2 + 1, bool)
    for e in (lab2[0], lab2[-1], lab2[:, 0], lab2[:, -1]): toca_borda[np.unique(e)] = True
    preencher = np.zeros(n2 + 1, bool); preencher[1:] = media_tinto > a.tinto
    preencher &= ~toca_borda; preencher[0] = False
    nucleo |= preencher[lab2]
nucleo |= (fechado & ~logo_top) & (tinto > a.tinto) & nd.binary_dilation(logo, iterations=6)
# disco da orbe: os brilhos brancos internos (aro de luz, estrela) têm a cor do fundo e não são "furos pequenos";
# a orbe é uma esfera opaca na arte, então o disco inteiro entra no núcleo (círculo achado por RANSAC na borda externa)
disco = None
if a.orbe != 'nao':
    if a.orbe != 'auto':
        cx, cy, r = map(float, a.orbe.split(','))
    else:
        dentro_ok = logo | (tinto > a.tinto)                       # pixel que pode estar dentro da orbe
        bd = logo & ~nd.binary_erosion(logo, iterations=1)
        yy, xx = np.nonzero(bd); m = xx < a.orbe_xmax * W; yy, xx = yy[m].astype(np.float64), xx[m].astype(np.float64)
        rng = np.random.default_rng(7); cands = []
        for _ in range(4000):
            i = rng.choice(len(xx), 3, replace=False); (x1_, y1_), (x2_, y2_), (x3_, y3_) = zip(xx[i], yy[i])
            d = 2 * (x1_ * (y2_ - y3_) + x2_ * (y3_ - y1_) + x3_ * (y1_ - y2_))
            if abs(d) < 1e-6: continue
            ux = ((x1_**2 + y1_**2) * (y2_ - y3_) + (x2_**2 + y2_**2) * (y3_ - y1_) + (x3_**2 + y3_**2) * (y1_ - y2_)) / d
            uy = ((x1_**2 + y1_**2) * (x3_ - x2_) + (x2_**2 + y2_**2) * (x1_ - x3_) + (x3_**2 + y3_**2) * (x2_ - x1_)) / d
            rr = np.hypot(x1_ - ux, y1_ - uy)
            if rr < 0.12 * min(H, W) or rr > 0.6 * max(H, W): continue
            inl = np.count_nonzero(np.abs(np.hypot(xx - ux, yy - uy) - rr) < 2.0)
            cands.append((inl, ux, uy, rr))
        # valida: o interior do círculo tem que ser quase todo logo (o círculo da curva do ANEL contém fundo neutro)
        melhor = None
        for inl, ux, uy, rr in sorted(cands, reverse=True)[:60]:
            ys_, xs_ = np.mgrid[max(0, int(uy - rr)):min(H, int(uy + rr)):3, max(0, int(ux - rr)):min(W, int(ux + rr)):3]
            m_ = np.hypot(xs_ - ux, ys_ - uy) < rr - 3
            if m_.sum() == 0: continue
            frac = dentro_ok[ys_[m_], xs_[m_]].mean()
            if frac > 0.9: melhor = (ux, uy, rr, frac); break
        if melhor is None: raise SystemExit('orbe não encontrada: use --orbe nao ou --orbe cx,cy,r')
        cx, cy, r, _ = melhor
    Y, X = np.mgrid[0:H, 0:W]
    disco = np.hypot(X - cx, Y - cy) <= r - 2.5
    nucleo = nucleo | disco
    print(json.dumps({'orbe_disco': [round(cx, 1), round(cy, 1), round(r, 1)]}))
nucleo_int = nd.binary_erosion(nucleo, iterations=2)

# o xadrez tem período ~14 px: borrar o desvio antes de virar alfa apaga o padrão no halo
alpha = np.clip((nd.gaussian_filter(dev, 2.5) - a.piso) / (a.D - a.piso), 0, 1)
# halo só perto da logo (descarta ruído distante do falso fundo)
perto = nd.binary_dilation(nucleo, iterations=60)
alpha = np.where(perto, alpha, 0)
alpha = np.maximum(alpha, nucleo_int.astype(np.float32))
alpha = np.maximum(alpha, nd.gaussian_filter(nucleo_int.astype(np.float32), 0.8))

# pontinhos: falhas minúsculas dentro da área opaca (fecho morfológico) recebem a opacidade dos vizinhos
opaco = alpha > 0.5
furinhos = nd.binary_closing(opaco, iterations=2) & ~opaco & nd.binary_dilation(nucleo, iterations=3)
alpha = np.where(furinhos, np.maximum(alpha, nd.grey_dilation(alpha, size=5)), alpha)
# furos pequenos TOTALMENTE cercados por área opaca (brilho branco da borda confundido com o branco do xadrez):
# viram opacos com a cor original. Vãos reais (entre anel e esfera) são grandes e ficam como estão.
opaco = alpha > 0.5
buracos, nb = nd.label(nd.binary_fill_holes(opaco) & ~opaco)
if nb:
    areas = nd.sum(np.ones_like(alpha), buracos, index=np.arange(1, nb + 1))
    pequenos = np.isin(buracos, 1 + np.nonzero(areas < a.furo_max)[0])
    alpha = np.where(pequenos, 1.0, alpha)
    print(json.dumps({'furos_fechados': int((areas < a.furo_max).sum()), 'px': int(pequenos.sum())}))
# pontos isolados semitransparentes cercados (≥ 80 % da vizinhança 5×5 opaca) perto do núcleo: opacos com a cor original
ilhado = (nd.uniform_filter((alpha > 0.9).astype(np.float32), 5) >= 0.8) & (alpha <= 0.9) & nd.binary_dilation(nucleo, iterations=8)
alpha = np.where(ilhado, 1.0, alpha)
C = np.where(alpha[..., None] > 1e-3, B + (P - B) / np.maximum(alpha[..., None], 1e-3), P)
C = np.where(nucleo_int[..., None], P, C)                 # núcleo: cor original intacta (brilhos brancos inclusive)
C = np.clip(C, 0, 255)
out = np.dstack([C, alpha * 255]).astype(np.uint8)
ys, xs = np.where(alpha > 0.02)
y0, y1 = max(0, ys.min() - a.margem), min(H, ys.max() + a.margem + 1)
x0, x1 = max(0, xs.min() - a.margem), min(W, xs.max() + a.margem + 1)
Image.fromarray(out[y0:y1, x0:x1], 'RGBA').save(a.saida, optimize=True)
print(json.dumps({'saida': a.saida, 'fundo_medido': round(Bv, 1), 'tamanho': [int(x1 - x0), int(y1 - y0)], 'recorte_no_original': [int(x0), int(y0), int(x1), int(y1)],
                  'px_opacos': int((alpha > 0.98).sum()), 'px_semitransparentes': int(((alpha > 0.02) & (alpha <= 0.98)).sum())}, ensure_ascii=False))
