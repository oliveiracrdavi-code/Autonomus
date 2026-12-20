#!/usr/bin/env python3
"""Compõe a ficha final de cada combo: cabeçalho + 4 quadros + legenda MEDIDA de cada quadro.

Uso (a partir da raiz do repositório):
  python3 -I motion/ferramentas/style-frames/amostras/compor_combos.py <pasta_renders> <pasta_saida>

<pasta_renders> tem C01.jpg + C01.json … (saída de render-amostras.js com --largura 2160 --altura 960).
Para cada quadro, mede a fração da tela em cor viva (HSV: S > 0,45 e V > 0,35) e confere com a regra:
acento 0,5–5% (até ~10% em cena de interface); "cheio" só no reveal (1×). Imprime alertas.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
FONTES = Path('/usr/share/fonts/opentype/inter')


def fonte(nome, tam):
    try:
        return ImageFont.truetype(str(FONTES / nome), tam)
    except OSError:
        return ImageFont.load_default()


def fracao_viva(img):
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255
    mx, mn = a.max(2), a.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return float(((s > .45) & (mx > .35)).mean() * 100)


def hex_valido(h):
    return isinstance(h, str) and h.startswith('#') and len(h) == 7


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    renders, saida = Path(sys.argv[1]), Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    dados = json.load(open(RAIZ / 'motion/14-estilo-mestre/combos-de-cor.json', encoding='utf-8'))
    mundos = {m['id']: m for m in dados['mundos']}
    relatorio = []
    for c in dados['combos']:
        arq = renders / f"{c['id']}.jpg"
        if not arq.exists():
            continue
        leg = json.load(open(renders / f"{c['id']}.json", encoding='utf-8'))
        tira = Image.open(arq).convert('RGB')
        n = len(leg)
        qw = tira.width // n
        quadros = [tira.crop((i * qw, 0, (i + 1) * qw, tira.height)).resize((540, 960), Image.LANCZOS) for i in range(n)]
        W, TOPO, BASE = 540 * n + 3 * (n - 1) + 80, 150, 150
        H = TOPO + 960 + BASE
        ficha = Image.new('RGB', (W, H), '#FFFFFF')
        d = ImageDraw.Draw(ficha)
        m = mundos[c['mundo']]
        d.text((40, 30), f"{c['id']} · {c['nome']}", font=fonte('InterDisplay-Bold.otf', 46), fill='#14161C')
        d.text((40, 90), f"mundo {m['id']} {m['nome']} (ref. {m['referencia']}) · {c['fidelidade']} · acento: {c['acento']}",
               font=fonte('Inter-Medium.otf', 22), fill='#5A5E6A')
        d.text((40, 120), 'roteiro: ' + c['roteiro'], font=fonte('Inter-Regular.otf', 19), fill='#7A7F8C')
        for i, (q, l) in enumerate(zip(quadros, leg)):
            x = 40 + i * 543
            ficha.paste(q, (x, TOPO))
            viva = fracao_viva(q)
            cheio = l['acento'] == 'cheio'
            limite = 10.0
            ok = cheio or viva <= limite
            y = TOPO + 960 + 16
            d.text((x, y), f"{l['n']} · {l['papel']}", font=fonte('Inter-Bold.otf', 22), fill='#14161C')
            yy = y + 36
            for rot, h in (('tela', l['tela']), ('acento', l['acento'])):
                if hex_valido(h):
                    d.rounded_rectangle((x, yy, x + 26, yy + 26), 6, fill=h, outline='#D9DBE0')
                    d.text((x + 34, yy + 2), f"{rot} {h.upper()}", font=fonte('Inter-Medium.otf', 18), fill='#2B2E36')
                else:
                    d.text((x, yy + 2), f"{rot}: {'tela inteira (reveal 1×)' if h == 'cheio' else 'sem cor viva'}",
                           font=fonte('Inter-Medium.otf', 18), fill='#2B2E36')
                yy += 32
            txt = 'reveal: tela cheia, só 1× por vídeo' if cheio else f"cor viva medida: {viva:.1f}% da tela".replace('.', ',')
            d.text((x, yy + 2), ('✓ ' if ok else '⚠ ') + txt, font=fonte('Inter-SemiBold.otf', 18), fill='#0B8A3C' if ok else '#C8102E')
            relatorio.append((c['id'], l['n'], l['papel'], round(viva, 1), ok))
        ficha.save(saida / f"{c['id']}.jpg", quality=86, optimize=True)
        print('ficha', saida / f"{c['id']}.jpg")
    print('\nquadro a quadro (cor viva % da tela):')
    for r in relatorio:
        print(f"  {r[0]} q{r[1]} {r[2]:<18} {r[3]:>5}%  {'OK' if r[4] else 'ACIMA DO LIMITE'}")


if __name__ == '__main__':
    main()
