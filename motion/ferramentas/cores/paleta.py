#!/usr/bin/env python3
"""ÓRBITA · ferramenta de cor da OpenMind.

Gera, confere e desenha paletas. Implementa:
  • Método V12 (a "regrinha" do vídeo de referência V12, FONTE-004), com os valores conferidos nos frames:
        principal  H, S, B
        destaque   H − 137,5°  (ângulo áureo)        · S igual · B = 95
        claro      H           · S × 0,382 (= S − 61,8 quando S = 100) · B = 81
        escuro     H           · S igual              · B × 0,382
    Exemplo do vídeo: #003BB2 (220°, 100, 70) → #97F200 · #8099CF · #001745.
  • Método V02 ("base que combina + cor sacana"): duas cores que combinam (60/30) + um acento inesperado (10).
  • Harmonias clássicas (complementar, análogas, tríade, complementar dividida).
  • Validação: contraste WCAG por papel, vibração, "cara de IA", preto/branco puros, ponte com a OpenMind.
  • Desenho de amostras (PNG): mini-cartazes dos combos.

A biblioteca é a de COMBOS v3.0 (14-estilo-mestre/combos-de-cor.json: mundo × acento, no estilo medido das referências).
A antiga biblioteca de 28 paletas "60/30/10" foi aposentada pelo dono (decisão D-022) e não existe mais.

Uso (a partir da raiz do repositório):
  python3 -I motion/ferramentas/cores/paleta.py v12 --base "#114BC2" [--png saida.png]   # peça SOBRE cor (método C)
  python3 -I motion/ferramentas/cores/paleta.py harmonias --base "#3178E6"
  python3 -I motion/ferramentas/cores/paleta.py sacana --base1 "#F2E9DD" --base2 "#F3B9C6"  # peça SOBRE cor (método A)
  python3 -I motion/ferramentas/cores/paleta.py validar --id C01        # um combo
  python3 -I motion/ferramentas/cores/paleta.py validar --todas         # os 12 combos
  python3 -I motion/ferramentas/cores/paleta.py medir --img quadro.png --id C01   # acento 0,3–5 % e tela ≥ 50 %
  python3 -I motion/ferramentas/cores/paleta.py folha                   # mini-cartazes dos combos
"""
from __future__ import annotations

import argparse
import colorsys
import json
import math
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]  # .../motion
BIBLIOTECA = RAIZ / "14-estilo-mestre" / "combos-de-cor.json"
DOC_CORES = RAIZ / "14-estilo-mestre" / "10-sistema-de-cores.md"
SAIDA_AMOSTRAS = RAIZ / "assets" / "estilo-mestre" / "combos"
FONTES = Path("/usr/share/fonts/opentype/inter")

# Azuis oficiais da logo (Brand Bible): a "ponte azul" de toda paleta.
AZUIS_LOGO = {
    "om.royal": "#114BC2",
    "om.blue": "#3178E6",
    "om.glow": "#4F93F5",
    "om.ice": "#A4CEFC",
}

# ---------------------------------------------------------------- conversões

def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def rgb_hex(rgb) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def hex_hsb(h: str) -> tuple[float, float, float]:
    """HSB/HSV em graus e porcentagem (como no seletor de cor do V12)."""
    r, g, b = (c / 255 for c in hex_rgb(h))
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    return hh * 360.0, s * 100.0, v * 100.0


def hsb_hex(hh: float, s: float, b: float) -> str:
    hh = hh % 360.0
    s = max(0.0, min(100.0, s))
    b = max(0.0, min(100.0, b))
    r, g, bl = colorsys.hsv_to_rgb(hh / 360.0, s / 100.0, b / 100.0)
    return rgb_hex((r * 255, g * 255, bl * 255))


def luminancia(h: str) -> float:
    def canal(c: float) -> float:
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_rgb(h)
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def contraste(a: str, b: str) -> float:
    la, lb = luminancia(a), luminancia(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hex_lab(h: str) -> tuple[float, float, float]:
    r, g, b = (c / 255 for c in hex_rgb(h))
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = (r * 0.2126 + g * 0.7152 + b * 0.0722)
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883
    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a: str, b: str) -> float:
    la, lb = hex_lab(a), hex_lab(b)
    return math.dist(la, lb)


def melhor_texto(sobre: str) -> str:
    """Preto-tinta ou branco-gelo: o que contrastar mais sobre a cor dada."""
    escuro, claro = "#111318", "#F7F8FA"
    return escuro if contraste(escuro, sobre) >= contraste(claro, sobre) else claro

# ---------------------------------------------------------------- métodos

def metodo_v12(base: str, s_min_destaque: float | None = None) -> dict:
    """Regrinha do V12. Retorna os 4 tons e o passo a passo."""
    h, s, b = hex_hsb(base)
    s_dest = s if s_min_destaque is None else max(s, s_min_destaque)
    destaque = hsb_hex(h - 137.5, s_dest, 95)
    claro = hsb_hex(h, s * 0.382, 81)
    escuro = hsb_hex(h, s, b * 0.382)
    return {
        "principal": base.upper(),
        "destaque": destaque,
        "claro": claro,
        "escuro": escuro,
        "passos": [
            f"principal: H {h:.1f}° · S {s:.0f}% · B {b:.0f}%",
            f"destaque: H {h:.1f} − 137,5 = {(h - 137.5) % 360:.1f}° · S {s_dest:.0f}% · B 95%",
            f"claro: H {h:.1f}° · S {s:.0f} × 0,382 = {s * 0.382:.1f}% · B 81%",
            f"escuro: H {h:.1f}° · S {s:.0f}% · B {b:.0f} × 0,382 = {b * 0.382:.1f}%",
        ],
        # Montagem: o V12 usa a principal como fundo porque o azul dele é escuro (luminância 0,06).
        # Com principal média ou clara (luminância > 0,1), destaque e fundo ficam com o mesmo brilho e VIBRAM:
        # aí o fundo vira o ESCURO e a principal desce para o apoio.
        "montagem": "direta (como no V12)" if luminancia(base) <= 0.1 else "invertida (escuro no fundo)",
        "papeis_sugeridos": ({
            "fundo": base.upper(), "apoio": claro, "acento": destaque,
            "texto": melhor_texto(base), "texto_2": claro, "texto_sobre_apoio": escuro,
        } if luminancia(base) <= 0.1 else {
            "fundo": escuro, "apoio": base.upper(), "acento": destaque,
            "texto": "#F7F8FA", "texto_2": claro, "texto_sobre_apoio": melhor_texto(base),
        }),
    }


def harmonias(base: str) -> dict:
    h, s, b = hex_hsb(base)
    return {
        "complementar": [hsb_hex(h + 180, s, b)],
        "analogas": [hsb_hex(h - 30, s, b), hsb_hex(h + 30, s, b)],
        "triade": [hsb_hex(h + 120, s, b), hsb_hex(h + 240, s, b)],
        "complementar_dividida": [hsb_hex(h + 150, s, b), hsb_hex(h + 210, s, b)],
        "angulo_aureo_v12": [hsb_hex(h - 137.5, s, 95)],
    }


def metodo_sacana(base1: str, base2: str) -> list[dict]:
    """Método V02 (confirmado pelo V12): dado um par que combina, propõe o acento "intruso".

    Medido nas aulas: o intruso mora entre −117° e −150° do matiz da DOMINANTE (a mais saturada do par),
    com S 95–100 % e B ≥ 66 %: rosa 339° → azul 222° (−117°), verde 146° → vermelho 4° (−142°),
    azul 226° → lima 76° (−150°); o V12 crava −137,5° (ângulo áureo). O lado + é alternativa, não regra.
    """
    hb1, sb1, _ = hex_hsb(base1)
    hb2, sb2, _ = hex_hsb(base2)
    dom, h = (base1, hb1) if sb1 >= sb2 else (base2, hb2)
    candidatos = [
        ("V02 −117°", h - 117, "regra"), ("V12 −137,5°", h - 137.5, "regra"), ("V02 −150°", h - 150, "regra"),
        ("+117°", h + 117, "alternativa"), ("+137,5°", h + 137.5, "alternativa"), ("+150°", h + 150, "alternativa"),
        ("azul da ponte OpenMind", hex_hsb(AZUIS_LOGO["om.blue"])[0], "ponte"),
    ]
    saida = []
    for nome, hh, tipo in candidatos:
        for sat, bri in ((100, 95), (100, 70)):
            cor = hsb_hex(hh, sat, bri)
            ponte, _ = ponte_azul([cor])
            saida.append({
                "nome": nome, "tipo": tipo, "acento": cor, "matiz": round(hh % 360, 1),
                "dominante": dom,
                "contraste_com_base1": round(contraste(cor, base1), 2),
                "contraste_com_base2": round(contraste(cor, base2), 2),
                "e_ponte_azul": ponte,
            })
    ordem = {"regra": 0, "ponte": 1, "alternativa": 2}
    saida.sort(key=lambda d: (ordem[d["tipo"]], -min(max(d["contraste_com_base1"], d["contraste_com_base2"]), 4.5)))
    return saida


def cobertura(img_path: str, papeis: dict, lado: int = 96) -> dict:
    """Quanto da imagem cai em cada papel (cor mais próxima por ΔE). Para conferir o 60/30/10 de um style frame."""
    from PIL import Image
    im = Image.open(img_path).convert("RGB")
    im.thumbnail((lado, lado * 2))
    cores = {k: v for k, v in papeis.items() if isinstance(v, str) and v.startswith("#")}
    # cada papel conta também com a sua sombra (B × 0,5) e a sua luz (S × 0,5, B + 20): sombreado e reflexo
    # de 3D, vidro e desfoque continuam sendo o mesmo papel
    labs = []
    for k, v in cores.items():
        hh, ss, bb = hex_hsb(v)
        for var in (v, hsb_hex(hh, ss, bb * 0.5), hsb_hex(hh, ss * 0.5, min(100, bb + 20))):
            labs.append((k, hex_lab(var)))
    cont = {k: 0 for k in cores}
    cont["fora da paleta"] = 0

    def dist(l1, l2):  # ΔE com a luminosidade pesando a metade (como o CMC 2:1)
        return math.sqrt(((l1[0] - l2[0]) / 2) ** 2 + (l1[1] - l2[1]) ** 2 + (l1[2] - l2[2]) ** 2)
    px = list(im.getdata()) if not hasattr(im, "get_flattened_data") else list(im.get_flattened_data())
    cache = {}
    for rgb in px:
        q = (rgb[0] // 8, rgb[1] // 8, rgb[2] // 8)
        if q not in cache:
            lab = hex_lab(rgb_hex(rgb))
            melhor, menor = None, 1e9
            for k, l2 in labs:
                dd = dist(lab, l2)
                if dd < menor:
                    melhor, menor = k, dd
            cache[q] = melhor if menor <= 25 else "fora da paleta"
        cont[cache[q]] += 1
    tot = max(1, len(px))
    return {k: round(100 * v / tot, 1) for k, v in sorted(cont.items(), key=lambda kv: -kv[1])}


def folha_testes(img_path: str, destino: Path) -> Path:
    """Os 3 testes do Gate 2 lado a lado: polegar (180×320), desfoque (12 px) e cinza."""
    from PIL import Image, ImageDraw, ImageFilter, ImageOps
    im = Image.open(img_path).convert("RGB")
    base = im.resize((540, 960))
    polegar = im.resize((180, 320)).resize((540, 960), Image.NEAREST)
    desfoque = base.filter(ImageFilter.GaussianBlur(12))
    cinza = ImageOps.grayscale(base).convert("RGB")
    W = 540 * 4 + 50
    folha = Image.new("RGB", (W, 1020), hex_rgb("#EDEDEA"))
    d = ImageDraw.Draw(folha)
    for i, (rot, quadro) in enumerate((("original", base), ("polegar 180×320", polegar),
                                       ("desfoque 12 px", desfoque), ("cinza", cinza))):
        x = 10 + i * 550
        folha.paste(quadro, (x, 50))
        d.text((x, 12), rot, fill=hex_rgb("#111111"), font=_fonte("bold", 24))
    destino.parent.mkdir(parents=True, exist_ok=True)
    folha.save(destino, quality=88)
    return destino

# ---------------------------------------------------------------- validação

def familia_matiz(h: str) -> str:
    hh, s, b = hex_hsb(h)
    if s < 12 or b < 8:
        return "neutro"
    faixas = [(15, "vermelho"), (45, "laranja"), (70, "amarelo"), (160, "verde"), (200, "ciano/petróleo"),
              (250, "azul"), (290, "violeta"), (335, "magenta/rosa"), (361, "vermelho")]
    for lim, nome in faixas:
        if hh < lim:
            return nome
    return "vermelho"


def ponte_azul(cores: list[str]) -> tuple[bool, str]:
    """Há um azul da família da logo? (ΔE < 18 de um token, ou matiz 205–235° com S ≥ 45%)."""
    for c in cores:
        for nome, ref in AZUIS_LOGO.items():
            if delta_e(c, ref) < 18:
                return True, f"{c} ≈ {nome} {ref} (ΔE {delta_e(c, ref):.1f})"
        hh, s, b = hex_hsb(c)
        if 205 <= hh <= 235 and s >= 45 and b >= 35:
            return True, f"{c} é azul da família da logo (H {hh:.0f}°)"
    return False, "nenhum azul da logo nos papéis"


def validar(p: dict) -> dict:
    papeis = p["papeis"]
    f, a, ac, t = papeis["fundo"], papeis["apoio"], papeis["acento"], papeis["texto"]
    t2 = papeis.get("texto_2", t)
    res = {"id": p.get("id", "?"), "ok": True, "alertas": [], "medidas": {}}
    m = res["medidas"]
    m["texto/fundo"] = round(contraste(t, f), 2)
    m["texto_2/fundo"] = round(contraste(t2, f), 2)
    m["acento/fundo"] = round(contraste(ac, f), 2)
    m["texto/apoio"] = round(contraste(t, a), 2)
    m["acento/apoio"] = round(contraste(ac, a), 2)
    m["ΔE apoio×fundo"] = round(delta_e(a, f), 1)
    m["texto_sobre_acento"] = melhor_texto(ac)
    m["contraste texto_sobre_acento"] = round(contraste(melhor_texto(ac), ac), 2)
    no_fundo = ("texto e forma" if m["acento/fundo"] >= 4.5 else
                "texto grande (≥ 48 px) e forma" if m["acento/fundo"] >= 3 else
                "só forma ou marca-texto atrás do texto")
    if m["acento/fundo"] < 4.5 and m["acento/apoio"] >= 4.5:
        no_fundo += "; sobre o apoio: texto e forma"
    m["uso do acento"] = no_fundo
    tsa = papeis.get("texto_sobre_apoio")
    if tsa:
        m["texto_sobre_apoio/apoio"] = round(contraste(tsa, a), 2)

    def falha(msg):
        res["ok"] = False
        res["alertas"].append("⛔ " + msg)

    def aviso(msg):
        res["alertas"].append("⚠️ " + msg)

    if m["texto/fundo"] < 4.5:
        falha(f"texto sobre fundo {m['texto/fundo']} < 4,5 (WCAG AA)")
    elif m["texto/fundo"] < 7:
        aviso(f"texto sobre fundo {m['texto/fundo']}: ok para AA; para legenda pequena prefira ≥ 7")
    if tsa and m["texto_sobre_apoio/apoio"] < 3:
        falha(f"texto_sobre_apoio sobre o apoio {m['texto_sobre_apoio/apoio']} < 3")
    elif tsa and m["texto_sobre_apoio/apoio"] < 4.5:
        aviso(f"texto_sobre_apoio sobre o apoio {m['texto_sobre_apoio/apoio']}: só texto grande (≥ 48 px, bold)")
    if m["texto_2/fundo"] < 3:
        falha(f"texto_2 sobre fundo {m['texto_2/fundo']} < 3 (nem texto grande lê)")
    if m["acento/fundo"] < 3:
        aviso(f"acento sobre fundo {m['acento/fundo']} < 3: use o acento em formas grandes ou sobre o apoio, nunca em texto fino direto no fundo")
    if m["ΔE apoio×fundo"] < 8:
        aviso(f"apoio quase igual ao fundo (ΔE {m['ΔE apoio×fundo']}): camadas vão sumir")
    # vibração: matizes opostos, saturados, com luminância parecida
    hf, sf, bf = hex_hsb(f)
    ha, sa, ba = hex_hsb(ac)
    dist = abs((hf - ha + 180) % 360 - 180)
    if dist > 140 and sf > 60 and sa > 60 and m["acento/fundo"] < 1.8:
        aviso("acento e fundo complementares, saturados e de mesma luminância: vão VIBRAR; separe com contorno ou mude o brilho")
    # cara de IA: violeta/índigo neon + ciano em fundo escuro
    cores = [f, a, ac, t, t2]
    viol = [c for c in cores if 255 <= hex_hsb(c)[0] <= 290 and hex_hsb(c)[1] > 55 and hex_hsb(c)[2] > 45]
    ciano = [c for c in cores if 175 <= hex_hsb(c)[0] <= 200 and hex_hsb(c)[1] > 55 and hex_hsb(c)[2] > 60]
    if viol and (ciano or luminancia(f) < 0.03):
        aviso("violeta neon em fundo escuro (± ciano): é a paleta-clichê de 'IA'; só com motivo forte")
    for c in (f, t):
        if c.upper() in ("#000000", "#FFFFFF"):
            aviso(f"{c} puro: prefira preto/branco tingidos (ex.: #0B0C0F, #F7F8FA) para não ficar duro")
    tem, como = ponte_azul([f, a, ac, t, t2, p.get("ponte", {}).get("cor", "#000000")])
    m["ponte"] = como
    if not tem and p.get("ponte", {}).get("tipo") != "vidro":
        falha("sem ponte com a OpenMind: inclua um azul da logo (ponte.cor) ou declare ponte 'vidro'")
    return res

# ---------------------------------------------------------------- desenho

def _fonte(peso: str, tam: int):
    from PIL import ImageFont
    nomes = {"bold": "Inter-Bold.otf", "semi": "Inter-SemiBold.otf", "reg": "Inter-Regular.otf",
             "disp": "InterDisplay-Black.otf"}
    try:
        return ImageFont.truetype(str(FONTES / nomes[peso]), tam)
    except OSError:
        return ImageFont.load_default()


def desenhar_amostra(p: dict, destino: Path, largura: int = 1200) -> Path:
    """Amostra: faixa de papéis na proporção 60/30/10 + mini-cartaz aplicado + medidas."""
    from PIL import Image, ImageDraw
    papeis = p["papeis"]
    f, a, ac, t = papeis["fundo"], papeis["apoio"], papeis["acento"], papeis["texto"]
    t2 = papeis.get("texto_2", t)
    ponte = p.get("ponte", {}).get("cor")
    H = 420
    img = Image.new("RGB", (largura, H), hex_rgb("#F4F4F2"))
    d = ImageDraw.Draw(img)
    # faixa 60/30/10
    x0, y0, w, h = 30, 70, 640, 190
    blocos = [(f, 0.6, "fundo 60"), (a, 0.3, "apoio 30"), (ac, 0.1, "acento 10")]
    x = x0
    for cor, frac, rot in blocos:
        ww = round(w * frac)
        d.rectangle([x, y0, x + ww, y0 + h], fill=hex_rgb(cor))
        tc = melhor_texto(cor)
        if ww >= 120:
            d.text((x + 10, y0 + h - 52), rot, fill=hex_rgb(tc), font=_fonte("semi", 18))
            d.text((x + 10, y0 + h - 28), cor.upper(), fill=hex_rgb(tc), font=_fonte("reg", 17))
        else:  # bloco estreito (acento 10%): rótulo acima da faixa
            d.text((x - 40, y0 - 24), f"{rot} {cor.upper()}", fill=hex_rgb("#222222"), font=_fonte("semi", 16))
        x += ww
    # chips de texto
    cy = y0 + h + 16
    for cor, rot in ((t, "texto"), (t2, "texto_2")) + (((ponte, "ponte"),) if ponte else tuple()):
        d.rectangle([x0, cy, x0 + 26, cy + 26], fill=hex_rgb(cor), outline=hex_rgb("#BBBBBB"))
        d.text((x0 + 34, cy + 3), f"{rot} {cor.upper()}", fill=hex_rgb("#222222"), font=_fonte("reg", 17))
        x0 += 210
    # mini-cartaz 9:16 aplicado
    px, py, pw, ph = 720, 30, 200, 356
    d.rectangle([px, py, px + pw, py + ph], fill=hex_rgb(f))
    d.rounded_rectangle([px + 18, py + 150, px + pw - 18, py + 250], radius=14, fill=hex_rgb(a))
    tsa = papeis.get("texto_sobre_apoio") or melhor_texto(a)
    d.text((px + 30, py + 160), "card de apoio", fill=hex_rgb(tsa), font=_fonte("semi", 15))
    if contraste(ac, f) < 3 and contraste(ac, a) >= 3:  # o acento mora em cima do apoio
        d.text((px + 30, py + 190), "acento", fill=hex_rgb(ac), font=_fonte("disp", 30))
    d.text((px + 18, py + 40), "TÍTULO", fill=hex_rgb(t), font=_fonte("disp", 34))
    if contraste(ac, f) >= 3:
        d.text((px + 18, py + 80), "palavra", fill=hex_rgb(ac), font=_fonte("disp", 34))
    else:  # acento fraco sobre o fundo = marca-texto atrás do texto
        d.rectangle([px + 14, py + 88, px + 158, py + 118], fill=hex_rgb(ac))
        d.text((px + 18, py + 80), "palavra", fill=hex_rgb(t), font=_fonte("disp", 34))
    d.text((px + 18, py + 122), "kicker de apoio", fill=hex_rgb(t2), font=_fonte("reg", 15))
    d.rounded_rectangle([px + 18, py + ph - 70, px + 140, py + ph - 30], radius=20, fill=hex_rgb(ac))
    d.text((px + 34, py + ph - 61), "CTA", fill=hex_rgb(melhor_texto(ac)), font=_fonte("bold", 18))
    if ponte:
        cx, cy2, r = px + pw - 34, py + 44, 12   # estrela de 4 pontas (micro-assinatura)
        d.polygon([(cx, cy2 - r), (cx + r * 0.28, cy2 - r * 0.28), (cx + r, cy2), (cx + r * 0.28, cy2 + r * 0.28),
                   (cx, cy2 + r), (cx - r * 0.28, cy2 + r * 0.28), (cx - r, cy2), (cx - r * 0.28, cy2 - r * 0.28)],
                  fill=hex_rgb(ponte))
    # cabeçalho e medidas
    titulo, tam = f"{p.get('id', '')} · {p.get('nome', '')}", 30
    while tam > 16 and d.textlength(titulo, font=_fonte("bold", tam)) > 680:  # não invade o mini-cartaz
        tam -= 1
    d.text((30, 18 + (30 - tam) // 2), titulo, fill=hex_rgb("#111111"), font=_fonte("bold", tam))
    v = validar(p)
    mx = 950
    linhas = [f"texto/fundo {v['medidas']['texto/fundo']}", f"texto_2/fundo {v['medidas']['texto_2/fundo']}",
              f"acento/fundo {v['medidas']['acento/fundo']}", f"acento/apoio {v['medidas']['acento/apoio']}",
              f"{p.get('luminosidade', '')} · {p.get('temperatura', '')}", f"família: {p.get('familia', '')}"]
    for i, ln in enumerate(linhas):
        d.text((mx, 40 + i * 30), ln, fill=hex_rgb("#333333"), font=_fonte("reg", 18))
    d.text((mx, 40 + len(linhas) * 30 + 8), "✓ aprovada" if v["ok"] else "✗ reprovada",
           fill=hex_rgb("#1A7F37" if v["ok"] else "#C62828"), font=_fonte("bold", 20))
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, quality=88)
    return destino


def folha_geral(paletas: list[dict], destino: Path, colunas: int = 4) -> Path:
    """Folha com todas as paletas em miniatura (mini-cartazes) para comparar a variedade."""
    from PIL import Image, ImageDraw
    cw, ch = 300, 260
    linhas = math.ceil(len(paletas) / colunas)
    img = Image.new("RGB", (colunas * cw, linhas * ch), hex_rgb("#EDEDEA"))
    d = ImageDraw.Draw(img)
    for i, p in enumerate(paletas):
        cx, cy = (i % colunas) * cw, (i // colunas) * ch
        pp = p["papeis"]
        d.rectangle([cx + 10, cy + 34, cx + cw - 10, cy + ch - 10], fill=hex_rgb(pp["fundo"]))
        d.rounded_rectangle([cx + 26, cy + 140, cx + cw - 26, cy + 200], radius=10, fill=hex_rgb(pp["apoio"]))
        if contraste(pp["acento"], pp["fundo"]) < 3 and contraste(pp["acento"], pp["apoio"]) >= 3:
            d.text((cx + 40, cy + 148), "acento", fill=hex_rgb(pp["acento"]), font=_fonte("disp", 30))
        d.text((cx + 26, cy + 52), "Título", fill=hex_rgb(pp["texto"]), font=_fonte("disp", 34))
        if contraste(pp["acento"], pp["fundo"]) >= 3:
            d.text((cx + 26, cy + 92), "acento", fill=hex_rgb(pp["acento"]), font=_fonte("disp", 30))
        else:  # acento fraco = marca-texto
            d.rectangle([cx + 22, cy + 100, cx + 142, cy + 128], fill=hex_rgb(pp["acento"]))
            d.text((cx + 26, cy + 92), "acento", fill=hex_rgb(pp["texto"]), font=_fonte("disp", 30))
        d.rounded_rectangle([cx + 26, cy + 212, cx + 120, cy + 240], radius=14, fill=hex_rgb(pp["acento"]))
        d.text((cx + 10, cy + 8), f"{p['id']} {p['nome']}", fill=hex_rgb("#111111"), font=_fonte("semi", 17))
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, quality=88)
    return destino

# ---------------------------------------------------------------- tabela Markdown

def _n(x: float) -> str:
    return f"{x:.1f}".replace(".", ",")


def tabela_markdown(paletas: list[dict]) -> str:
    """Tabela dos combos com contrastes calculados (gerado: não edite à mão; edite o combos-de-cor.json)."""
    out = ["<!-- gerado por ferramentas/cores/paleta.py tabela --atualizar: edite o combos-de-cor.json, não este bloco -->", "",
           "| Combo | Mundo · acento | Tela · outra tela · acento · tinta | texto/tela | acento/tela | Uso do acento | Limite |",
           "|---|---|---|---|---|---|---|"]
    for p in paletas:
        pp, m = p["papeis"], validar(p)["medidas"]
        out.append(f"| {p['id']} · {p['nome']} | {p['familia']} | `{pp['fundo']}` · `{pp['apoio']}` · `{pp['acento']}` · `{pp['texto']}` | "
                   f"{_n(m['texto/fundo'])} | {_n(m['acento/fundo'])} | {m['uso do acento']} | {p.get('limite') or '—'} |")
    return "\n".join(out).rstrip() + "\n"

# ---------------------------------------------------------------- CLI

def _hex(v) -> str | None:
    """Só aceita '#RRGGBB' (os campos do JSON às vezes trazem texto como 'tingida pelo assunto')."""
    return v if isinstance(v, str) and len(v) == 7 and v.startswith("#") else None


def _tinta(v, acento: str) -> str | None:
    """Tinta do mundo: um hex, ou um texto com exemplos por acento ('#281F49 no violeta, #0E2A6B no azul'):
    nesse caso vale o exemplo de matiz mais próxima do acento do combo."""
    h = _hex(v)
    if h or not isinstance(v, str):
        return h
    cands = re.findall(r"#[0-9A-Fa-f]{6}", v)
    if not cands:
        return None
    ha = hex_hsb(acento)[0]
    return min(cands, key=lambda c: abs((hex_hsb(c)[0] - ha + 180) % 360 - 180))


def combo_para_paleta(c: dict, mundos: dict, acentos: dict) -> dict:
    """Converte um combo v3.0 (mundo × acento) nos papéis que o validador entende.
    fundo = tela do mundo (clara, se existir) · apoio = a outra tela · acento = preenchimento · texto = tinta de maior
    contraste no fundo · texto_2 = o acento como texto (versão para o claro ou para o escuro)."""
    m, ac = mundos[c["mundo"]], acentos[c["acento"]]
    clara = _hex((m.get("tela_clara") or {}).get("cor")) if isinstance(m.get("tela_clara"), dict) else _hex(m.get("tela_clara"))
    escura = _hex((m.get("tela_escura") or {}).get("cor")) if isinstance(m.get("tela_escura"), dict) else None
    escura = escura or _hex(ac.get("escuro_tingido")) or "#0B0B0C"
    fundo = clara or escura
    apoio = escura if clara else (_hex(ac.get("claro")) or "#2C2C2C")
    tintas = [t for t in (_tinta(m.get("tinta"), ac["preenchimento"]), _tinta(m.get("tinta_clara"), ac["preenchimento"])) if t] or ["#111111", "#F4F4F4"]
    texto = max(tintas, key=lambda t: contraste(t, fundo))
    sobre_apoio = max(tintas, key=lambda t: contraste(t, apoio))
    t2 = _hex(ac.get("texto_no_claro")) if clara else None
    texto_2 = t2 or _hex(ac.get("no_escuro")) or texto
    return {"id": c["id"], "nome": c["nome"],
            "papeis": {"fundo": fundo, "apoio": apoio, "acento": ac["preenchimento"], "texto": texto,
                       "texto_2": texto_2, "texto_sobre_apoio": sobre_apoio},
            "ponte": {"tipo": "vidro", "cor": AZUIS_LOGO.get("om.blue", "#3178E6"), "onde": "✦, cursor e end card M0"},
            "familia": f"{c['mundo']} · {c['acento']}", "luminosidade": "claro" if clara else "escuro",
            "temperatura": "", "templates": c.get("templates", []), "limite": c.get("limite"),
            "assuntos": c.get("assuntos", [])}


def carregar_biblioteca() -> dict:
    """Os 12 combos v3.0 já convertidos em papéis (chave 'paletas' mantida por compatibilidade)."""
    d = json.loads(BIBLIOTECA.read_text(encoding="utf-8"))
    mundos = {m["id"]: m for m in d["mundos"]}
    acentos = d["acentos"] if isinstance(d["acentos"], dict) else {a["id"]: a for a in d["acentos"]}
    return {"paletas": [combo_para_paleta(c, mundos, acentos) for c in d["combos"]]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Ferramenta de cor ÓRBITA/OpenMind")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("v12", help="paleta pelo método do V12")
    s1.add_argument("--base", required=True)
    s1.add_argument("--s-min-destaque", type=float, default=None)
    s1.add_argument("--png", default=None)
    s2 = sub.add_parser("harmonias")
    s2.add_argument("--base", required=True)
    s3 = sub.add_parser("sacana", help="método V02: par que combina + acento inesperado")
    s3.add_argument("--base1", required=True, help="cor do fundo (60%)")
    s3.add_argument("--base2", required=True, help="cor de apoio (30%)")
    s4 = sub.add_parser("validar")
    g = s4.add_mutually_exclusive_group(required=True)
    g.add_argument("--id")
    g.add_argument("--todas", action="store_true")
    g.add_argument("--papeis", help="fundo,apoio,acento,texto[,texto_2]")
    sub.add_parser("folha", help="mini-cartazes dos combos em assets/estilo-mestre/combos/")
    s7 = sub.add_parser("medir", help="cobertura de cada papel num quadro (tela ≥ 50 %, acento 0,3–5 %)")
    s7.add_argument("--img", required=True)
    g7 = s7.add_mutually_exclusive_group(required=True)
    g7.add_argument("--id")
    g7.add_argument("--papeis", help="fundo,apoio,acento,texto[,texto_2]")
    s8 = sub.add_parser("testes", help="folha com os testes polegar, desfoque e cinza de um style frame")
    s8.add_argument("--img", required=True)
    s8.add_argument("--saida", required=True)
    s6 = sub.add_parser("tabela", help="tabela dos combos em Markdown")
    s6.add_argument("--atualizar", action="store_true",
                    help=f"reescreve o bloco entre os marcadores em {DOC_CORES.name}")
    a = ap.parse_args(argv)

    if a.cmd == "v12":
        r = metodo_v12(a.base, a.s_min_destaque)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        if a.png:
            p = {"id": "V12", "nome": f"Método V12 sobre {a.base} · montagem {r['montagem']}",
                 "papeis": r["papeis_sugeridos"], "ponte": {"tipo": "detalhe", "cor": AZUIS_LOGO["om.glow"]},
                 "luminosidade": "escuro", "temperatura": "", "familia": "gerada"}
            print(desenhar_amostra(p, Path(a.png)))
    elif a.cmd == "harmonias":
        print(json.dumps(harmonias(a.base), ensure_ascii=False, indent=2))
    elif a.cmd == "sacana":
        print(json.dumps(metodo_sacana(a.base1, a.base2), ensure_ascii=False, indent=2))
    elif a.cmd == "validar":
        if a.papeis:
            cs = a.papeis.split(",")
            p = {"id": "manual", "papeis": {"fundo": cs[0], "apoio": cs[1], "acento": cs[2], "texto": cs[3],
                                            "texto_2": cs[4] if len(cs) > 4 else cs[3]}}
            alvo = [p]
        else:
            bib = carregar_biblioteca()["paletas"]
            alvo = bib if a.todas else [x for x in bib if x["id"] == a.id]
        falhou = 0
        for p in alvo:
            v = validar(p)
            falhou += 0 if v["ok"] else 1
            print(f"{'✓' if v['ok'] else '✗'} {v['id']:7} {p.get('nome', '')}")
            for k, val in v["medidas"].items():
                print(f"      {k}: {val}")
            for al in v["alertas"]:
                print(f"      {al}")
        return 1 if falhou else 0
    elif a.cmd == "medir":
        if a.papeis:
            cs = a.papeis.split(",")
            papeis = dict(zip(("fundo", "apoio", "acento", "texto", "texto_2"), cs))
        else:
            papeis = next(x for x in carregar_biblioteca()["paletas"] if x["id"] == a.id)["papeis"]
        cob = cobertura(a.img, papeis)
        print(json.dumps(cob, ensure_ascii=False, indent=2))
        f, ap_, ac = cob.get("fundo", 0), cob.get("apoio", 0), cob.get("acento", 0)
        # sistema v3.0 (referências medidas): a TELA domina e o acento é um evento de 0,3–5 % (até ~20 % só em cena de interface)
        ok = (f + ap_) >= 50 and ac <= 5
        print(("✓" if ok else "⚠️") + f" tela {f + ap_:.1f}% (≥ 50) · acento {ac}% (0,3–5; até ~20 só quando o acento É a interface: pílula, botão, cartão)")
        if 5 < ac <= 20:
            print("⚠️ acento entre 5 e 20%: só vale em cena de interface ou no momento cheio único do vídeo (reveal)")
        if ac > 20:
            print("⛔ acento acima de 20%: é o vício do perfil antigo (a cor virou fundo); só o reveal cheio, 1× por vídeo, pode isso")
        if cob.get("fora da paleta", 0) > 12:
            print(f"⚠️ {cob['fora da paleta']}% de cores fora da paleta: foto, print ou cor inventada? Fotos e prints ganham moldura no apoio")
        return 0 if ok else 1
    elif a.cmd == "testes":
        print(folha_testes(a.img, Path(a.saida)))
    elif a.cmd == "tabela":
        md = tabela_markdown(carregar_biblioteca()["paletas"])
        if a.atualizar:
            txt = DOC_CORES.read_text(encoding="utf-8")
            ini, fim = "<!-- TABELA-COMBOS:INICIO -->", "<!-- TABELA-COMBOS:FIM -->"
            if ini not in txt or fim not in txt:
                print(f"marcadores não encontrados em {DOC_CORES}", file=sys.stderr)
                return 1
            antes, resto = txt.split(ini, 1)
            _, depois = resto.split(fim, 1)
            DOC_CORES.write_text(antes + ini + "\n" + md + "\n" + fim + depois, encoding="utf-8")
            print(f"atualizado: {DOC_CORES}")
        else:
            print(md)
    elif a.cmd == "folha":
        bib = carregar_biblioteca()["paletas"]
        print(folha_geral(bib, SAIDA_AMOSTRAS / "_combos.jpg"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
