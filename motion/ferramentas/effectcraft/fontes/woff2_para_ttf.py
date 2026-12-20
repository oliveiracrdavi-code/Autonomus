#!/usr/bin/env python3
"""Converte as WOFF2 OFL do motor (motion/ferramentas/motor/fontes/) em TTF/OTF instaláveis para o EffectCraft.

O EffectCraft lê as fontes instaladas no sistema. As WOFF2 do repositório são subconjuntos do @fontsource com
nomes de família incompletos; aqui elas viram TTF/OTF com família, estilo e peso certos.

Uso (o instalar.sh já faz isto, num venv com fonttools + brotli):
    python -I woff2_para_ttf.py ORIGEM DESTINO

Licença das fontes: SIL OFL 1.1 (LICENSE-OFL.txt em cada pasta de origem). A conversão roda na máquina de quem
instala e o resultado fica fora do git: o repositório só distribui as WOFF2 originais, com a licença.
"""
import sys, os, glob, re
from fontTools.ttLib import TTFont
FAMILIAS = {"montserrat": "Montserrat", "inter-tight": "Inter Tight", "instrument-serif": "Instrument Serif",
            "archivo-black": "Archivo Black", "bricolage-grotesque": "Bricolage Grotesque"}
PESOS = {100: "Thin", 200: "ExtraLight", 300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold",
         700: "Bold", 800: "ExtraBold", 900: "Black"}
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
n = 0
for p in sorted(glob.glob(os.path.join(src, "**", "*.woff2"), recursive=True)):
    pasta = os.path.basename(os.path.dirname(p))
    fam = FAMILIAS.get(pasta)
    m = re.search(r"-(\d{3})-(normal|italic)\.woff2$", p)
    if not fam or not m:
        print("pulado:", p); continue
    peso, ital = int(m.group(1)), m.group(2) == "italic"
    wname = PESOS[peso]
    estilo = (wname if wname != "Regular" or not ital else "") + (" Italic" if ital else "")
    estilo = estilo.strip() or "Regular"
    f = TTFont(p); f.flavor = None
    nm = f["name"]
    ribbi = peso in (400, 700)
    leg_fam = fam if ribbi else f"{fam} {wname}"
    leg_sty = ("Bold" if peso == 700 else "Regular") if ribbi else "Regular"
    if ital: leg_sty = "Bold Italic" if (ribbi and peso == 700) else "Italic"
    full = f"{fam} {estilo}".replace(" Regular", "") if estilo != "Regular" else fam
    ps = (fam.replace(" ", "") + "-" + estilo.replace(" ", ""))
    for rec in list(nm.names):
        if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22):
            nm.removeNames(nameID=rec.nameID)
    for nid, val in ((1, leg_fam), (2, leg_sty), (3, f"{ps};orbita"), (4, full), (6, ps), (16, fam), (17, estilo)):
        nm.setName(val, nid, 3, 1, 0x409)
        nm.setName(val, nid, 1, 0, 0)
    f["OS/2"].usWeightClass = peso
    ext = ".otf" if "CFF " in f else ".ttf"
    out = os.path.join(dst, f"{ps}{ext}")
    f.save(out); n += 1
    print(f"{os.path.basename(out):40} família={fam!r} estilo={estilo!r}")
print("convertidas:", n)
