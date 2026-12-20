# -*- coding: utf-8 -*-
"""Receitas do Estilo Mestre em After Effects de verdade (EffectCraft).

Cada receita é a combinação de recursos do AE que as referências usaram, com os números medidos nos
dossiês (doc 14 · Efeitos de After Effects). Todas devolvem o que criaram, para você ajustar depois.

Convenção: t0 = início em segundos da comp; dur = duração em segundos; posições em pixels da comp.
"""
from .catalogo import ErroOrbita


# =============================================================== TEXTO
def revelar_palavras(cam, t0, dur=0.7, blur=18, escala=112, dy=40, largura=35, ease_baixo=50,
                     por="palavras", ease="desacelera"):
    """Text Animator (Opacity 0 + Blur + Scale + Position) com Range Selector por palavra, forma Ramp Up,
    Offset de −largura → 100. A palavra nasce desfocada, um pouco maior e mais baixa, e assenta.
    Medido: V03 blur 12 → 0, escala 108 → 100 %; V10 160 ms por palavra, blur 10 → 0."""
    an = cam.animador({"opacity": 0, "blur": [blur, blur], "scale": [escala, escala, 100], "position": [0, dy, 0]})
    an.seletor(inicio=0, fim=largura, baseado=por, forma="rampa_sobe", ease_baixo=ease_baixo)
    an.key_seletor("offset", t0, -largura)
    an.key_seletor("offset", t0 + dur, 100, ease=ease)
    return an


def revelar_letras(cam, t0, letras_por_quadro=2.0, quadros_por_letra=3, blur=7, dy=22, escala=100):
    """Letra a letra como no V11: ~2 letras por quadro, cada letra completa em 3 quadros, blur 7–8, sobe 22 px.
    A duração sai do tamanho do texto. Devolve (animador, duração em s)."""
    n = max(1, len(getattr(cam, "texto", "") or "x"))
    fps = cam.comp.fps
    largura = min(100.0, 100.0 * quadros_por_letra * letras_por_quadro / n)
    quadros = (100.0 + largura) * n / (100.0 * letras_por_quadro)
    dur = quadros / fps
    an = cam.animador({"opacity": 0, "blur": [blur, blur], "position": [0, dy, 0], "scale": [escala, escala, 100]})
    an.seletor(inicio=0, fim=largura, baseado="caracteres", forma="rampa_sobe")
    an.key_seletor("offset", t0, -largura)
    an.key_seletor("offset", t0 + dur, 100, ease="linear")
    return an, dur


def digitar(cam, t0, cps=20.0):
    """Typewriter: caracteres aparecem 1 a 1, sem suavizar (Range Selector quadrado, Start 0 → 100 linear).
    Medido: V03 28 car/s (56 no autocompletar); V11 ≈ 20 car/s. Devolve (animador, duração em s)."""
    n = max(1, len(getattr(cam, "texto", "") or "x"))
    dur = n / float(cps)
    an = cam.animador({"opacity": 0})
    an.seletor(inicio=0, fim=100, baseado="caracteres", forma="quadrado")
    an.key_seletor("start", t0, 0)
    an.key_seletor("start", t0 + dur, 100, ease="linear")
    return an, dur


def contador(cam, t0, t1, de, ate, casas=0, prefixo="", sufixo="", curva="desacelera"):
    """Slider + Math.round no Source Text: o número conta e desacelera até a batida. Formato pt-BR (1.240,5).
    Use só com número real e com fonte (regra: sem dado, sem número na tela)."""
    potencia = {"desacelera": 3, "linear": 1}.get(curva, 3)
    expr = (
        f"var u = Math.min(1, Math.max(0, (time - {t0}) / {max(1e-6, t1 - t0)}));\n"
        + ("u = 1 - Math.pow(1 - u, %d);\n" % potencia if potencia > 1 else "")
        + f"var v = {de} + ({ate} - ({de})) * u;\n"
        f"var p = v.toFixed({int(casas)}).split('.');\n"
        "p[0] = p[0].replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.');\n"
        f"'{prefixo}' + p.join(',') + '{sufixo}'"
    )
    cam.expressao("text/sourceText", expr)
    return cam


# ============================================================= FORMAS
def tracar(cam, t0, dur=0.3, ease="desacelera", de=0, ate=100, campo="end"):
    """Trim Paths: o traço se desenha (sublinhado 300 ms, check 200 ms, gráfico 300–600 ms, linha de luz 800 ms)."""
    trim = cam.trim
    cam.key(f"{trim}/{campo}", t0, de)
    cam.key(f"{trim}/{campo}", t0 + dur, ate, ease=ease)
    return cam


def pop_mola(cam, t0, de=0, ate=100, freq=2.2, amort=0.5, prop="escala"):
    """Pop com overshoot de mola (expressão, determinística). Medido: V03 f ≈ 2,4 Hz, ζ ≈ 0,42;
    V11 f 2,0–2,4 Hz, ζ 0,45–0,5. Nunca use o easing 'back' genérico (cara de IA)."""
    if not 0 < amort < 1:
        raise ErroOrbita("amort (ζ) precisa estar entre 0 e 1 para ter overshoot")
    corpo = (
        f"var t = time - {t0};\n"
        f"var w = 2 * Math.PI * {freq}, z = {amort};\n"
        "var wd = w * Math.sqrt(1 - z * z);\n"
        "var p = t <= 0 ? 0 : 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t));\n"
        f"var s = {de} + ({ate} - ({de})) * p;\n"
    )
    if prop in ("escala", "scale"):
        cam.expressao("transform/scale", corpo + "[s, s, 100]")
    elif prop in ("opacidade", "opacity"):
        cam.expressao("transform/opacity", corpo + "s")
    else:
        cam.expressao(prop, corpo + "s")
    return cam


# ============================================================ MOVIMENTO
def chicote(cam, t0, de, ate, dur=0.2, ease="expo"):
    """Whip / slam: posição de `de` → `ate` com chegada expo (o motion blur da comp faz o rastro).
    Medido: slam 100 ms (−400 px → 0, V04); chicote entre cenas 150–250 ms (V09, V11)."""
    cam.key("posicao", t0, list(de))
    cam.key("posicao", t0 + dur, list(ate), ease=ease)
    return cam


def mergulho(cam, t0, dur=0.15, de=100, ate=600):
    """Câmera mergulha (escala enorme, ease expo_in). Medido: V11 1 → 6× em 150 ms. Use num Null pai de tudo."""
    cam.key("escala", t0, [de, de, 100])
    cam.key("escala", t0 + dur, [ate, ate, 100], ease="expo_in")
    return cam


def empurrao_camera(comp, filhos, t0=0.0, t1=None, de=100.0, ate=106.0, flutuar_px=8.0, flutuar_hz=0.2,
                    nome="Câmera 2D"):
    """Câmera viva sem câmera 3D: um Null pai de tudo, escala lenta (push +6 a +7,5 % por cena, OM-R000) e um
    flutuar senoidal. As referências nunca ficam com a câmera parada."""
    t1 = comp.duracao if t1 is None else t1
    nulo = comp.nulo(nome)
    for f in filhos:
        f.pai(nulo, compensar=True)
    nulo.key("escala", t0, [de, de, 100])
    nulo.key("escala", t1, [ate, ate, 100], ease="suave")
    if flutuar_px:
        nulo.expressao("posicao", f"value + [0, -{flutuar_px} * Math.sin(time * {flutuar_hz} * 2 * Math.PI)]")
    return nulo


# ======================================================= BLUR, LUZ, LENTE
def blur_entrada(cam, t0, dur=0.35, de=30, ease="expo"):
    """Foco que entra: Gaussian Blur de → 0 (V08: 30 → 0 em 350 ms, ease-out expo)."""
    fx = cam.efeito("Gaussian Blur", blurriness=de, repeatEdge=True)
    fx.key("blurriness", t0, de).key("blurriness", t0 + dur, 0, ease=ease)
    return fx


def brilho(cam, raio=24, intensidade=1.0, limiar=50, operacao="Add"):
    """Glow com parcimônia: só na palavra-sentido ou na luz do mundo (V09: raio 20–80, intensidade 40–100 %)."""
    return cam.efeito("Glow", threshold=limiar, radius=raio, intensity=intensidade, glowOperation=operacao)


def varredura_luz(cam, t0, dur=0.35, largura=60, angulo=-30, intensidade=120, cor="#FFFFFF", y=0.5):
    """Light Sweep (CC Light Sweep) atravessando a camada. 1× por vídeo (logo ou botão final). V04: 350 ms."""
    fx = cam.efeito("Light Sweep", direction=angulo, width=largura, sweepIntensity=intensidade, lightColor=cor,
                    shape="Smooth")
    fx.key("center", t0, [-0.25, y]).key("center", t0 + dur, [1.25, y], ease="suave")
    return fx


def eco(cam, n=6, dt=-0.033, decai=0.7, intensidade=1.0, operador="Composite In Back"):
    """Echo: rastro de cópias atrasadas. Medido: V04 Echo Time −0,033 s, 6 ecos, decay 0,7."""
    return cam.efeito("Echo", echoTime=dt, numberOfEchoes=n, startingIntensity=intensidade, decay=decai,
                      echoOperator=operador)


def blur_direcional(cam, t0, dur=0.1, de=80, angulo=90, ease="expo"):
    """Directional Blur que some (slam 80 → 0 em 100 ms). Prefira o motion blur da comp quando há movimento real."""
    fx = cam.efeito("Directional Blur", direction=angulo, length=min(100, de))
    fx.key("length", t0, min(100, de)).key("length", t0 + dur, 0, ease=ease)
    return fx


def blur_radial(cam, t0, dur=0.2, de=30, centro=(0.5, 0.5), ease="expo"):
    """Radial Blur (Zoom) no punch-in. V09: 200 ms, força ≈ 30; V10: 60 → 0."""
    fx = cam.efeito("Radial Blur", amount=de, center=list(centro), type="Zoom", antialiasing="High")
    fx.key("amount", t0, de).key("amount", t0 + dur, 0, ease=ease)
    return fx


def wipe_linear(cam, t0, dur=0.4, angulo=90, pena=60, de=100, ate=0, ease="desacelera"):
    """Linear Wipe com feather (V10: feather 60 px). de 100 = escondida, 0 = inteira."""
    fx = cam.efeito("Linear Wipe", angle=angulo, feather=pena, completion=de)
    fx.key("completion", t0, de).key("completion", t0 + dur, ate, ease=ease)
    return fx


def flash(comp, t, quadros=2, cor="#FFFFFF", pico=100):
    """Flash de 1–2 quadros (V11 14,60; V14 11,05: 66 ms)."""
    s = comp.solido(cor, nome="Flash")
    s.tempo(entrada=t, saida=t + (quadros + 1) / comp.fps)
    s.key("opacidade", t, pico).key("opacidade", t + quadros / comp.fps, 0, ease="linear")
    return s


# =========================================================== MUNDOS
def luz_de_canto(comp, cor, x, y, rx, ry, pena=420, opacidade=60, modo="Screen", nome="Luz"):
    """Luz de uma fonte só: sólido com máscara elíptica de borda muito suave em Screen/Add.
    Mundo escuro do V11 = base tingida + 1 luz forte num canto + 1 fraca + brilho neutro atrás do texto."""
    s = comp.solido(cor, nome=nome)
    s.motion_blur(False)
    s.mascara_elipse(x, y, rx, ry, pena=pena)
    s.opacidade(opacidade)
    s.mistura(modo)
    return s


def mundo_escuro(comp, base_luz="#8A0B16", segunda_luz="#3A060B", brilho_texto="#241418", canto="inf_esq"):
    """Mundo escuro do V11 (já calibrado no teste T3): base tingida (defina fundo da comp ≈ '#0B0406'),
    luz forte num canto, luz fraca no canto oposto e um brilho neutro atrás do texto."""
    w, h = comp.largura, comp.altura
    cantos = {"inf_esq": (0.06 * w, 0.97 * h, 0.89 * w, 0.06 * h), "inf_dir": (0.94 * w, 0.97 * h, 0.11 * w, 0.06 * h),
              "sup_esq": (0.06 * w, 0.03 * h, 0.89 * w, 0.94 * h), "sup_dir": (0.94 * w, 0.03 * h, 0.11 * w, 0.94 * h)}
    x1, y1, x2, y2 = cantos[canto]
    luzes = [luz_de_canto(comp, base_luz, x1, y1, 0.56 * w, 0.27 * h, pena=460, opacidade=62, nome="Luz principal"),
             luz_de_canto(comp, segunda_luz, x2, y2, 0.41 * w, 0.19 * h, pena=340, opacidade=45, nome="Luz fraca"),
             luz_de_canto(comp, brilho_texto, w / 2, h * 0.52, 0.57 * w, 0.22 * h, pena=380, opacidade=40,
                          nome="Brilho do texto")]
    return luzes


def mundo_claro(comp, luz="#FFFFFF", sombra="#E7E2D8", grade=True, passo=54, cor_grade="#0E1116",
                opacidade_grade=5):
    """Mundo claro (a casa da OpenMind, regra G6/G9): base clara da comp + luz suave no centro-alto + cantos um
    pouco mais escuros + grade fraca. Nunca chapado."""
    w, h = comp.largura, comp.altura
    camadas = []
    s = comp.solido(sombra, nome="Cantos")
    s.motion_blur(False)
    s.mascara_elipse(w / 2, h * 0.45, w * 0.78, h * 0.55, pena=520, invertida=True)
    s.opacidade(70)
    s.mistura("Multiply")
    camadas.append(s)
    camadas.append(luz_de_canto(comp, luz, w * 0.5, h * 0.36, w * 0.62, h * 0.3, pena=480, opacidade=85,
                                modo="Screen", nome="Luz do mundo"))
    if grade:
        g = comp.solido(cor_grade, nome="Grade")
        g.motion_blur(False)
        g.efeito("Grid", sizeFrom="Width Slider", width=passo, border=2, color=cor_grade, opacity=100,
                 blendingMode="None")
        g.opacidade(opacidade_grade)
        camadas.append(g)
    return camadas


def grade_pontos(comp, passo=28, raio=1.6, cor="#14161C", opacidade=8, margem=2, nome="Grade de pontos"):
    """Grade fraca de pontos (Shape Repeater ×2), como no V11 (passo 28 px, 8 %). Parenteie no Null da câmera para
    ela andar com o empurrão (dá profundidade e tira o 'parado')."""
    import math
    nx = int(math.ceil(comp.largura / passo)) + 2 * margem
    ny = int(math.ceil(comp.altura / passo)) + 2 * margem
    g = comp.forma("ellipse", nome=nome, tamanho=(2 * raio, 2 * raio), cor=cor,
                   pos=(-margem * passo + (comp.largura - (nx - 1) * passo) / 2 + margem * passo,
                        -margem * passo + (comp.altura - (ny - 1) * passo) / 2 + margem * passo))
    r1 = g.item("repeater")
    g.set(f"{r1}/copies", nx).set(f"{r1}/transform/position", [passo, 0])
    r2 = g.item("repeater")
    g.set(f"{r2}/copies", ny).set(f"{r2}/transform/position", [0, passo])
    g.opacidade(opacidade)
    g.motion_blur(False)
    return g


def acabamento(comp, vinheta=30, grao=2.0, nome="Acabamento"):
    """Camada de ajuste final: Vignette + Noise monocromático (o grão tira o 'liso de IA')."""
    aj = comp.ajuste(nome)
    if vinheta:
        aj.efeito("Vignette", amount=vinheta)
    if grao:
        aj.efeito("Noise", amount=grao, color=False)
    return aj
