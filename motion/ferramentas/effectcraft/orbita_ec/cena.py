# -*- coding: utf-8 -*-
"""Construtor de cenas com o vocabulário do After Effects, em PT-BR.

    from orbita_ec import Projeto
    p = Projeto()
    c = p.comp("Gancho", duracao=4, fundo="#F6F4EF")
    t = c.texto("Todo santo dia.", tamanho=140, estilo="ExtraBold", pos=(540, 960))
    t.key("posicao", 0.2, (540, 1100)).key("posicao", 0.7, (540, 960), ease="expo")
    t.efeito("Glow", threshold=40, radius=24)

Cada chamada vira um comando do motor do EffectCraft (os mesmos 766 que o menu do app usa) e guarda
de qual linha da sua cena veio: se o motor recusar um passo, o erro aponta a sua linha.

Coordenadas: SEMPRE em pixels da composição (0,0 no canto superior esquerdo), inclusive nos caminhos
e máscaras; o construtor converte para o espaço da camada. Tempos em segundos.
Camadas novas entram POR CIMA das anteriores (como no AE): crie do fundo para a frente.
"""
import inspect
import json
import math
import os
import sys

from .catalogo import CATALOGO, ErroOrbita, hex_para_rgba

PASTA_PACOTE = os.path.dirname(os.path.abspath(__file__))

# Atalhos de propriedade → caminho do motor
ATALHOS = {
    "posicao": "transform/position", "position": "transform/position", "pos": "transform/position",
    "escala": "transform/scale", "scale": "transform/scale",
    "opacidade": "transform/opacity", "opacity": "transform/opacity",
    "rotacao": "transform/rotation", "rotation": "transform/rotation",
    "ancora": "transform/anchor", "anchor": "transform/anchor",
    "orientacao": "transform/orientation",
    "rotacao_x": "transform/rotationX", "rotacao_y": "transform/rotationY",
}

# Easing nomeado → (influência de SAÍDA do 1º key, influência de ENTRADA do 2º key), velocidade 0.
# "desacelera" = chega devagar (ease-out do CSS). "acelera" = sai devagar e chega rápido (ease-in).
EASES = {
    "suave": (33.33, 33.33),        # Easy Ease do AE (F9)
    "desacelera": (12.0, 75.0),
    "acelera": (75.0, 12.0),
    "expo": (6.0, 92.0),            # saída forte: chegada muito macia (slam, chicote que pousa)
    "expo_in": (92.0, 6.0),         # mergulho: começa parado e explode no fim
    "forte": (60.0, 85.0),          # S forte (in-out)
    "linear": None,
}

MODOS_MISTURA = ["Normal", "Dissolve", "Darken", "Multiply", "Color Burn", "Linear Burn", "Darker Color",
                 "Add", "Lighten", "Screen", "Color Dodge", "Linear Dodge", "Lighter Color", "Overlay",
                 "Soft Light", "Hard Light", "Linear Light", "Vivid Light", "Pin Light", "Hard Mix",
                 "Difference", "Exclusion", "Subtract", "Divide", "Hue", "Saturation", "Color", "Luminosity",
                 "Stencil Alpha", "Stencil Luma", "Silhouette Alpha", "Silhouette Luma", "Alpha Add",
                 "Luminescent Premul"]
APELIDOS_MISTURA = {"tela": "Screen", "adicao": "Add", "adicionar": "Add", "multiplicar": "Multiply",
                    "sobrepor": "Overlay", "luzsuave": "Soft Light", "diferenca": "Difference"}


def _origem():
    """'arquivo:linha' da primeira chamada fora deste pacote (a linha da cena do usuário)."""
    for fr in inspect.stack()[2:]:
        if not os.path.abspath(fr.filename).startswith(PASTA_PACOTE):
            return f"{os.path.basename(fr.filename)}:{fr.lineno}"
    return "?"


def largura_estimada(texto, tamanho, estilo="Bold", tracking=0, maiusculas=False):
    """Largura aproximada (px) da linha mais larga, para sans geométrica (Montserrat, Inter Tight).

    É estimativa (±10 %), não medida: serve para avisar texto que vai vazar da tela.
    """
    pesado = any(k in (estilo or "") for k in ("Bold", "Black", "Heavy"))
    base = 0.62 if pesado else 0.56
    maior = 0.0
    for linha in str(texto).split("\n"):
        w = 0.0
        for ch in (linha.upper() if maiusculas else linha):
            if ch == " ":
                f = 0.28
            elif ch in "il.,;:!|'’":
                f = 0.30
            elif ch in "mwMW":
                f = base * 1.45
            elif ch.isupper():
                f = base * 1.18
            else:
                f = base
            w += f * tamanho + (tracking or 0) / 1000.0 * tamanho
        maior = max(maior, w)
    return maior


def _num(v):
    if isinstance(v, (list, tuple)):
        return [_num(x) for x in v]
    if isinstance(v, float):
        return round(v, 5)
    return v


def _cor_cmd(cor):
    """Cor para parâmetros de comando que aceitam '#hex'."""
    if cor is None:
        return None
    if isinstance(cor, str):
        return cor if cor.startswith("#") else "#" + cor
    r, g, b = hex_para_rgba(cor)[:3]
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


class Projeto:
    """Um projeto do EffectCraft descrito em Python. Gera passos (comandos do motor) em ordem."""

    def __init__(self):
        self.passos = []
        self.comps = {}
        self._ativa = None

    # --------------------------------------------------------------- comandos
    def cmd(self, comando, **params):
        """Escape: qualquer um dos 766 comandos do motor (`ec.py comandos TERMO` para achar)."""
        CATALOGO.comando(comando)
        params = {k: _num(v) for k, v in params.items() if v is not None}
        self.passos.append({"command": comando, "params": params, "origem": _origem()})
        return len(self.passos) - 1

    def _ativar(self, nome):
        if self._ativa != nome:
            self.cmd("comp.open", comp=nome)
            self._ativa = nome

    def comp(self, nome, largura=1080, altura=1920, fps=30, duracao=6.0, fundo="#F6F4EF", motion_blur=True,
             obturador=180, amostras=16, fase=None, renderizador=None):
        """Nova composição. Padrão ÓRBITA: 1080×1920, 30 fps, motion blur ligado (180°, 16 amostras).

        fundo nunca deve ser preto puro (regra G2 da auditoria): use base tingida, ex. '#0B0406'.
        renderizador: None (Classic 3D) ou 'advanced3D'.
        """
        if nome in self.comps:
            raise ErroOrbita(f"já existe uma composição chamada {nome!r}")
        self.cmd("comp.new", name=nome, width=largura, height=altura, frameRate=fps, duration=duracao,
                 background=_cor_cmd(fundo), shutterAngle=obturador, shutterPhase=fase,
                 motionBlurSamples=amostras, renderer=renderizador)
        self._ativa = nome
        c = Comp(self, nome, largura, altura, fps, duracao)
        self.comps[nome] = c
        if motion_blur:
            c._cmd("comp.setSwitch", switch="motionBlur", value=True)
        c.motion_blur_ligado = bool(motion_blur)
        return c

    # ----------------------------------------------------------------- saída
    def jsonl(self):
        return "\n".join(json.dumps({"command": p["command"], "params": p["params"]}, ensure_ascii=False)
                         for p in self.passos) + "\n"

    def salvar_jsonl(self, caminho):
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(self.jsonl())
        return caminho


class Comp:
    def __init__(self, projeto, nome, largura, altura, fps, duracao):
        self.projeto, self.nome = projeto, nome
        self.largura, self.altura, self.fps, self.duracao = largura, altura, fps, duracao
        self.camadas = {}
        self.motion_blur_ligado = True

    def _cmd(self, comando, **params):
        self.projeto._ativar(self.nome)
        return self.projeto.cmd(comando, **params)

    @property
    def centro(self):
        return (self.largura / 2.0, self.altura / 2.0)

    def quadro(self, n):
        """Quadro n → segundos (ex.: c.quadro(3) = 0,1 s a 30 fps)."""
        return n / float(self.fps)

    def _nome(self, base):
        base = (base or "Camada").strip()
        nome, i = base, 2
        while nome in self.camadas:
            nome, i = f"{base} {i}", i + 1
        return nome

    def _registrar(self, nome, tipo, pos=None, **extra):
        cam = Camada(self, nome, tipo, pos)
        for k, v in extra.items():
            setattr(cam, k, v)
        self.camadas[nome] = cam
        if self.motion_blur_ligado and tipo in ("texto", "forma", "imagem", "precomp"):
            cam.motion_blur(True)
        return cam

    def camada(self, nome):
        if nome not in self.camadas:
            raise ErroOrbita(f"não há camada {nome!r} em {self.nome}. Camadas: {', '.join(self.camadas)}")
        return self.camadas[nome]

    # ------------------------------------------------------------- camadas
    def solido(self, cor, nome="Sólido", largura=None, altura=None):
        nome = self._nome(nome)
        self._cmd("layer.newSolid", name=nome, color=_cor_cmd(cor), width=largura, height=altura)
        return self._registrar(nome, "solido", pos=self.centro, origem_camada=(0.0, 0.0))

    def ajuste(self, nome="Ajuste"):
        """Camada de ajuste (Adjustment Layer): efeitos nela valem para tudo o que está abaixo."""
        nome = self._nome(nome)
        self._cmd("layer.newAdjustment", name=nome)
        return self._registrar(nome, "ajuste", pos=self.centro, origem_camada=(0.0, 0.0))

    def nulo(self, nome="Nulo", pos=None):
        """Null Object: para parentear (câmera 2D, órbitas, grupos)."""
        nome = self._nome(nome)
        self._cmd("layer.newNull", name=nome)
        cam = self._registrar(nome, "nulo", pos=self.centro)
        cam.pos(*(pos or self.centro))
        return cam

    def texto(self, texto, nome=None, fonte="Montserrat", estilo="Bold", tamanho=120, cor="#0E1116", pos=None,
              alinhar="center", tracking=0, entrelinha=None, caixa=None, contorno=None, largura_contorno=None,
              maiusculas=False):
        """Camada de texto. `pos` é o ponto de base (baseline) do texto em pixels da comp.

        Fontes instaladas pelo instalar.sh: Montserrat, Inter Tight, Inter, Instrument Serif, Archivo Black,
        Bricolage Grotesque (`ec.py fontes`). estilo: Regular, Medium, SemiBold, Bold, ExtraBold, Black, Italic…
        Regra de margem: o texto inteiro cabe em ~920 px de largura (zona segura do Reel).
        """
        nome = self._nome(nome or texto.replace("\n", " ")[:28])
        pos = pos or self.centro
        if not caixa:
            w = largura_estimada(texto, tamanho, estilo, tracking, maiusculas)
            limite = self.largura * 920.0 / 1080.0
            if w > limite:
                print(f"⚠️  {_origem()}: o texto {nome!r} deve ocupar ~{w:.0f} px de largura; a zona segura é "
                      f"~{limite:.0f} px. Diminua o tamanho, quebre a linha (\\n) ou use caixa=.", file=sys.stderr)
        self._cmd("layer.newText", text=texto, name=nome, position=list(pos), font=fonte, style=estilo, size=tamanho,
                  fill=_cor_cmd(cor), justify=alinhar, tracking=tracking, leading=entrelinha, box=caixa,
                  stroke=_cor_cmd(contorno), applyStroke=True if contorno else None, strokeWidth=largura_contorno,
                  allCaps=True if maiusculas else None)
        return self._registrar(nome, "texto", pos=tuple(pos), texto=texto, tamanho=tamanho)

    def forma(self, tipo="rect", nome=None, tamanho=(200, 200), cor=None, traco=None, largura_traco=None, pos=None,
              raio=None):
        """Shape Layer paramétrica: tipo rect | rounded | ellipse | star | polygon.

        Para retângulo arredondado use tipo='rounded' e `raio` (Roundness)."""
        nome = self._nome(nome or tipo.capitalize())
        pos = pos or self.centro
        self._cmd("layer.newShape", kind=tipo, name=nome, size=list(tamanho), fill=_cor_cmd(cor),
                  stroke=_cor_cmd(traco), strokeWidth=largura_traco, position=list(pos))
        cam = self._registrar(nome, "forma", pos=tuple(pos))
        tipo_item = {"rect": "rect", "rounded": "rect", "ellipse": "ellipse", "star": "star", "polygon": "star"}[tipo]
        cam.grupo = "contents/group"
        cam.forma_param = f"contents/group/contents/{tipo_item}"   # size, position, roundness, points…
        cam.preench = "contents/group/contents/fill"
        cam.contorno = "contents/group/contents/stroke"
        if raio is not None and tipo == "rounded":
            cam.set(f"{cam.forma_param}/roundness", raio)
        return cam

    def caminho(self, pontos, nome=None, fechado=False, traco="#FFFFFF", largura=6, preenchimento=None,
                ponta="round", junta="round", tangentes_entrada=None, tangentes_saida=None, suave=False):
        """Shape Layer desenhada por pontos (Pen Tool). `pontos` em pixels da comp.

        suave=True gera tangentes automáticas (curva Catmull-Rom). Devolve a camada com `.trim` pronto para
        Trim Paths (receitas.tracar). A âncora fica no centro dos pontos (bom para escala e giro).
        """
        nome = self._nome(nome or "Traço")
        xs, ys = [p[0] for p in pontos], [p[1] for p in pontos]
        cx, cy = (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0
        rel = [[p[0] - cx, p[1] - cy] for p in pontos]
        if suave and not tangentes_entrada:
            tangentes_entrada, tangentes_saida = _tangentes_suaves(rel, fechado)
        self._cmd("layer.newShape", kind="none", name=nome, position=[cx, cy])
        cam = self._registrar(nome, "forma", pos=(cx, cy))
        cam._itens = {}
        valor = {"closed": bool(fechado), "vertices": rel,
                 "in_tangents": tangentes_entrada or [[0, 0]] * len(rel),
                 "out_tangents": tangentes_saida or [[0, 0]] * len(rel)}
        cam.item("path")
        cam.set("contents/path/path", valor)
        if preenchimento:
            cam.item("fill")
            cam.set("contents/fill/color", hex_para_rgba(preenchimento))
        if traco:
            cam.item("stroke")
            cam.set("contents/stroke/color", hex_para_rgba(traco))
            cam.set("contents/stroke/width", largura)
            cam.set("contents/stroke/cap", {"butt": 0, "round": 1, "square": 2}.get(ponta, 1))
            cam.set("contents/stroke/join", {"miter": 0, "round": 1, "bevel": 2}.get(junta, 1))
        return cam

    def camera(self, nome="Câmera", lente="35mm", tipo="twoNode", pos=None, alvo=None, dof=False,
               distancia_foco=None, abertura=None, nivel_blur=None):
        """Câmera 3D (só afeta camadas 3D: camada.tres_d()). pos/alvo em [x, y, z]."""
        nome = self._nome(nome)
        self._cmd("layer.newCamera", name=nome, type=tipo, preset=lente, position=pos, poi=alvo, dof=dof or None,
                  focusDistance=distancia_foco, aperture=abertura, blurLevel=nivel_blur)
        return self._registrar(nome, "camera")

    def luz(self, tipo="Point", nome="Luz", cor="#FFFFFF", intensidade=100, pos=None, alvo=None, sombras=False,
            cone=None, pena_cone=None):
        """Luz 3D: Parallel | Spot | Point | Ambient | Environment."""
        nome = self._nome(nome)
        self._cmd("layer.newLight", kind=tipo, name=nome, color=_cor_cmd(cor), intensity=intensidade, position=pos,
                  poi=alvo, castsShadows=sombras or None, coneAngle=cone, coneFeather=pena_cone)
        return self._registrar(nome, "luz")

    def imagem(self, arquivo, nome=None, pos=None, inicio=None, duracao=None):
        """Importa uma imagem/vídeo (PNG com alfa, MP4, sequência…) e põe na comp."""
        caminho = os.path.abspath(arquivo)
        if not os.path.exists(caminho):
            raise ErroOrbita(f"arquivo não encontrado: {caminho}")
        item = os.path.basename(caminho)
        self.projeto.cmd("file.import", paths=[caminho])
        self._cmd("layer.addItem", item=item, position=list(pos) if pos else None, time=inicio, duration=duracao)
        nome_cam = self._nome(nome or os.path.splitext(item)[0])
        if nome_cam != item:
            self._cmd("layer.settings", layer=item, name=nome_cam)
        return self._registrar(nome_cam, "imagem", pos=tuple(pos or self.centro))

    def aninhar(self, outra, inicio=0.0, nome=None, pos=None):
        """Põe outra composição dentro desta (pré-composição / nested comp), começando em `inicio` (s).
        Use uma comp por cena e encadeie as cenas na comp principal; a transição (chicote, corte) anima a camada."""
        if not isinstance(outra, Comp):
            raise ErroOrbita("aninhar() recebe uma Comp criada com projeto.comp(...)")
        self._cmd("layer.addItem", item=outra.nome, time=inicio, position=list(pos) if pos else None)
        nome_cam = outra.nome
        if nome and nome != outra.nome:
            self._cmd("layer.settings", layer=outra.nome, name=nome)
            nome_cam = nome
        return self._registrar(nome_cam, "precomp", pos=tuple(pos or self.centro))


def _tangentes_suaves(pts, fechado, k=1.0 / 6.0):
    n = len(pts)
    tin, tout = [], []
    for i in range(n):
        a = pts[(i - 1) % n] if (fechado or i > 0) else pts[i]
        b = pts[(i + 1) % n] if (fechado or i < n - 1) else pts[i]
        dx, dy = (b[0] - a[0]) * k, (b[1] - a[1]) * k
        tin.append([-dx, -dy])
        tout.append([dx, dy])
    return tin, tout


class Camada:
    def __init__(self, comp, nome, tipo, pos=None):
        self.comp, self.nome, self.tipo = comp, nome, tipo
        self.pos_base = pos
        self._efeitos = 0
        self._animadores = 0
        self._mascaras = 0
        self._itens = {}

    def __repr__(self):
        return f"<Camada {self.nome!r} ({self.tipo}) em {self.comp.nome!r}>"

    def _cmd(self, comando, **params):
        return self.comp._cmd(comando, **params)

    @staticmethod
    def _caminho(c):
        return ATALHOS.get(c, c)

    # ---------------------------------------------------------- propriedades
    def set(self, caminho, valor, t=None):
        """Valor fixo (ou num tempo t sem criar animação nova, se a propriedade já tem keys)."""
        self._cmd("prop.set", layer=self.nome, path=self._caminho(caminho), value=_num(valor), time=t)
        return self

    def key(self, caminho, t, valor, ease=None):
        """Keyframe. ease no key DE CHEGADA: 'suave' | 'desacelera' | 'acelera' | 'expo' | 'expo_in' | 'forte'
        | 'linear' | (influencia_saida_anterior, influencia_entrada) | None (bezier padrão do motor)."""
        caminho = self._caminho(caminho)
        anterior = getattr(self, "_ultimo_key", {}).get(caminho)
        self._cmd("prop.addKey", layer=self.nome, path=caminho, time=t, value=_num(valor))
        if ease is not None and anterior is not None:
            self.ease(caminho, anterior, t, ease)
        self.__dict__.setdefault("_ultimo_key", {})[caminho] = t
        return self

    def keys(self, caminho, pares, ease="suave"):
        """Vários keyframes [(t, valor), ...] com o mesmo ease entre todos."""
        for i, (t, v) in enumerate(pares):
            self.key(caminho, t, v, ease=ease if i else None)
        return self

    def ease(self, caminho, t0, t1, ease="suave"):
        """Ajusta a velocidade/influência entre dois keys existentes (Keyframe Velocity do AE)."""
        caminho = self._caminho(caminho)
        if isinstance(ease, str):
            if ease not in EASES:
                raise ErroOrbita(f"ease {ease!r} não existe. Use: {', '.join(EASES)} ou (saída, entrada)")
            infl = EASES[ease]
        else:
            infl = tuple(ease)
        if infl is None:
            # linear: influência mínima e velocidade média nas duas pontas
            self._cmd("keys.setEase", layer=self.nome, path=caminho, time=t0, side="out", influence=0.1)
            self._cmd("keys.setEase", layer=self.nome, path=caminho, time=t1, side="in", influence=0.1)
            return self
        s, e = infl
        self._cmd("keys.setEase", layer=self.nome, path=caminho, time=t0, side="out", speed=0, influence=s)
        self._cmd("keys.setEase", layer=self.nome, path=caminho, time=t1, side="in", speed=0, influence=e)
        return self

    def expressao(self, caminho, codigo):
        """Expressão (JavaScript do AE: wiggle, loopOut, time, value, thisComp, ease, linear…)."""
        self._cmd("prop.setExpression", layer=self.nome, path=self._caminho(caminho), expression=codigo)
        return self

    # atalhos de transformação
    def pos(self, x, y, z=None):
        return self.set("transform/position", [x, y] if z is None else [x, y, z])

    def escala(self, s, sy=None):
        return self.set("transform/scale", [s, s if sy is None else sy, 100])

    def opacidade(self, o):
        return self.set("transform/opacity", o)

    def rotacao(self, graus):
        return self.set("transform/rotation", graus)

    def ancora(self, x, y):
        return self.set("transform/anchor", [x, y])

    # ------------------------------------------------- chaves, pais, tempo
    def mistura(self, modo):
        """Modo de mistura (Blending Mode): Screen, Add, Multiply, Overlay, Soft Light…"""
        m = APELIDOS_MISTURA.get(modo.lower().replace(" ", ""), modo)
        ok = {x.lower().replace(" ", ""): x for x in MODOS_MISTURA}
        if m.lower().replace(" ", "") not in ok:
            raise ErroOrbita(f"modo de mistura {modo!r} não existe. Use: {', '.join(MODOS_MISTURA)}")
        self._cmd("layer.setBlendMode", layers=[self.nome], mode=ok[m.lower().replace(' ', '')])
        return self

    def motion_blur(self, ligar=True):
        self._cmd("layer.setSwitch", layers=[self.nome], switch="motionBlur", value=bool(ligar))
        return self

    def tres_d(self, ligar=True):
        self._cmd("layer.setSwitch", layers=[self.nome], switch="threeD", value=bool(ligar))
        return self

    def pai(self, outra, compensar=True):
        """Parent: a camada passa a seguir `outra` (Null, câmera 2D, grupo)."""
        self._cmd("layer.setParent", layers=[self.nome], parent=outra.nome if outra else None, compensate=compensar)
        return self

    def tempo(self, entrada=None, saida=None):
        """In/Out point da camada (segundos da comp)."""
        self._cmd("layer.timing", layers=[self.nome], **{"in": entrada, "out": saida})
        return self

    def matte(self, fonte, tipo="alpha"):
        """Track Matte: esta camada aparece só onde `fonte` tem alfa/luma. tipo: alpha | alphaInverted | luma |
        lumaInverted."""
        self._cmd("layer.setTrackMatte", layers=[self.nome], matte=fonte.nome, kind=tipo)
        return self

    # --------------------------------------------------------------- máscaras
    def _para_camada(self, x, y):
        """Pixels da comp → espaço da camada (sólidos/ajustes: iguais; formas: relativos à posição)."""
        if self.tipo in ("solido", "ajuste"):
            return [x, y]
        bx, by = self.pos_base or self.comp.centro
        return [x - bx, y - by]

    def mascara(self, vertices, entrada=None, saida=None, fechada=True, modo="add", pena=0, opacidade=100,
                expansao=0, invertida=False):
        """Máscara (Pen Tool). vertices em pixels da comp. pena = Mask Feather em px (número ou [x, y])."""
        vs = [self._para_camada(*v) for v in vertices]
        self._cmd("mask.new", layer=self.nome, vertices=vs, inTangents=entrada, outTangents=saida, closed=fechada,
                  mode=modo)
        self._mascaras += 1
        base = "masks/mask" + (f"#{self._mascaras}" if self._mascaras > 1 else "")
        if pena:
            self.set(f"{base}/feather", [pena, pena] if not isinstance(pena, (list, tuple)) else list(pena))
        if opacidade != 100:
            self.set(f"{base}/opacity", opacidade)
        if expansao:
            self.set(f"{base}/expansion", expansao)
        if invertida:
            self._cmd("layer.setMask", layer=self.nome, mask=self._mascaras, inverted=True)
        return base

    def mascara_elipse(self, cx, cy, rx, ry, pena=0, **kw):
        k = 0.5523
        v = [[cx, cy - ry], [cx + rx, cy], [cx, cy + ry], [cx - rx, cy]]
        ent = [[-rx * k, 0], [0, -ry * k], [rx * k, 0], [0, ry * k]]
        sai = [[rx * k, 0], [0, ry * k], [-rx * k, 0], [0, -ry * k]]
        return self.mascara(v, ent, sai, True, pena=pena, **kw)

    def mascara_retangulo(self, x, y, w, h, pena=0, **kw):
        return self.mascara([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fechada=True, pena=pena, **kw)

    # ---------------------------------------------------------------- efeitos
    def efeito(self, nome, **params):
        """Aplica um efeito pelo nome do AE ('Glow', 'CC Light Sweep', 'ADBE Glo2', 'desfoque gaussiano').
        params pelo id ('radius') ou nome do AE em snake_case ('glow_radius'). Devolve um Efeito."""
        spec = CATALOGO.efeito(nome)
        self._cmd("effect.apply", effect=spec["id"], layers=[self.nome])
        self._efeitos += 1
        fx = Efeito(self, spec, self._efeitos)
        for k, v in params.items():
            fx.set(k, v)
        return fx

    def preset(self, nome):
        """Preset embutido: de texto (typewriter, blurIn, bounceInWords…) ou de animação (fadeIn, wiggle…)."""
        textos = {"typewriter", "fadeUpCharacters", "bounceInWords", "trackingIn", "scramble", "blurIn", "jitter",
                  "dropInLines"}
        if nome in textos:
            self._cmd("layer.applyTextPreset", layer=self.nome, preset=nome)
        else:
            self._cmd("anim.applyBuiltinPreset", preset=nome, layers=[self.nome])
        return self

    def estilo(self, tipo, **props):
        """Layer Style do AE: dropShadow | innerShadow | outerGlow | innerGlow | bevelEmboss | satin | colorOverlay |
        gradientOverlay | stroke. props pelos nomes do motor (ex.: distance=12, size=30, opacity=35, color='#14161C')."""
        self._cmd("layer.style.add", style=tipo, layers=[self.nome])
        for k, v in props.items():
            if "color" in k.lower() and not isinstance(v, (int, float)):
                v = hex_para_rgba(v)
            self.set(f"layerStyles/{tipo}/{k}", v)
        return self

    # ------------------------------------------------------------------ texto
    def animador(self, propriedades, nome=None):
        """Text Animator com Range Selector. propriedades: {'opacity': 0, 'blur': [18, 18], 'scale': [112, 112, 100],
        'position': [0, 40, 0], 'tracking': 40, 'fillColor': '#FF3355', 'rotation': -8, ...}. Devolve Animador."""
        if self.tipo != "texto":
            raise ErroOrbita(f"animador só em camada de texto ({self.nome} é {self.tipo})")
        self._cmd("layer.addTextAnimator", layer=self.nome, properties=list(propriedades), name=nome)
        self._animadores += 1
        an = Animador(self, self._animadores)
        for k, v in propriedades.items():
            if k in ("fillColor", "strokeColor"):
                v = hex_para_rgba(v)
            if k == "scale" and isinstance(v, (int, float)):
                v = [v, v, 100]
            if k == "position" and isinstance(v, (list, tuple)) and len(v) == 2:
                v = [v[0], v[1], 0]
            if k == "blur" and isinstance(v, (int, float)):
                v = [v, v]
            an.set(k, v)
        return an

    def texto_novo(self, texto):
        """Troca o texto (Source Text)."""
        self._cmd("layer.setText", layer=self.nome, text=texto)
        return self

    # ------------------------------------------------------------ shape items
    def item(self, tipo, grupo=None):
        """Adiciona um item à Shape Layer: path | fill | stroke | gfill | gstroke | trim | repeater | round | offset |
        pucker | twist | zigzag | wiggle | merge | group | rect | ellipse | star | polygon. Devolve o caminho."""
        if self.tipo != "forma":
            raise ErroOrbita(f"item de forma só em Shape Layer ({self.nome} é {self.tipo})")
        self._cmd("layer.addShapeItem", layer=self.nome, kind=tipo, group=grupo)
        n = self._itens.get(tipo, 0) + 1
        self._itens[tipo] = n
        return f"contents/{tipo}" + (f"#{n}" if n > 1 else "")

    @property
    def trim(self):
        """Caminho do Trim Paths (cria na primeira vez)."""
        if "trim" not in self._itens:
            self.item("trim")
        return "contents/trim"


class Efeito:
    def __init__(self, camada, spec, indice):
        self.camada, self.spec, self.indice = camada, spec, indice
        self.caminho = f"effects/#{indice}"

    def __repr__(self):
        return f"<Efeito {self.spec['nome']} {self.caminho} em {self.camada.nome!r}>"

    def _p(self, param):
        return CATALOGO.param(self.spec, param)

    def set(self, param, valor, t=None):
        p = self._p(param)
        self.camada.set(f"{self.caminho}/{p['id']}", CATALOGO.valor(self.spec, p, valor), t=t)
        return self

    def key(self, param, t, valor, ease=None):
        p = self._p(param)
        self.camada.key(f"{self.caminho}/{p['id']}", t, CATALOGO.valor(self.spec, p, valor), ease=ease)
        return self

    def keys(self, param, pares, ease="suave"):
        for i, (t, v) in enumerate(pares):
            self.key(param, t, v, ease=ease if i else None)
        return self

    def expressao(self, param, codigo):
        p = self._p(param)
        self.camada.expressao(f"{self.caminho}/{p['id']}", codigo)
        return self


class Animador:
    """Text Animator + Range Selector (Start/End/Offset, Advanced: Based On, Shape, Ease High/Low…)."""
    BASEADO = {"caracteres": 0, "letras": 0, "chars": 0, "caracteres_sem_espaco": 1, "palavras": 2, "words": 2,
               "linhas": 3, "lines": 3}
    FORMAS = {"quadrado": 0, "square": 0, "rampa_sobe": 1, "ramp_up": 1, "rampa_desce": 2, "ramp_down": 2,
              "triangulo": 3, "redondo": 4, "round": 4, "suave": 5, "smooth": 5}

    def __init__(self, camada, n):
        self.camada = camada
        self.base = "text/animators/animator" + (f"#{n}" if n > 1 else "")
        self.sel = f"{self.base}/selectors/rangeSelector"

    def set(self, prop, valor, t=None):
        self.camada.set(f"{self.base}/properties/{prop}", valor, t=t)
        return self

    def key(self, prop, t, valor, ease=None):
        self.camada.key(f"{self.base}/properties/{prop}", t, valor, ease=ease)
        return self

    def seletor(self, inicio=None, fim=None, deslocamento=None, baseado=None, forma=None, ease_alto=None,
                ease_baixo=None, aleatorio=None, semente=None, quantidade=None, suavidade=None):
        """Range Selector › Start/End/Offset e Advanced (Based On, Shape, Ease High, Ease Low, Randomize Order)."""
        s = self.sel
        c = self.camada
        if inicio is not None:
            c.set(f"{s}/start", inicio)
        if fim is not None:
            c.set(f"{s}/end", fim)
        if deslocamento is not None:
            c.set(f"{s}/offset", deslocamento)
        if baseado is not None:
            c.set(f"{s}/advanced/basedOn", self.BASEADO.get(baseado, baseado))
        if forma is not None:
            c.set(f"{s}/advanced/shape", self.FORMAS.get(forma, forma))
        if ease_alto is not None:
            c.set(f"{s}/advanced/easeHigh", ease_alto)
        if ease_baixo is not None:
            c.set(f"{s}/advanced/easeLow", ease_baixo)
        if quantidade is not None:
            c.set(f"{s}/advanced/amount", quantidade)
        if suavidade is not None:
            c.set(f"{s}/advanced/smoothness", suavidade)
        if aleatorio is not None:
            c.set(f"{s}/advanced/randomize", bool(aleatorio))
        if semente is not None:
            c.set(f"{s}/advanced/randomSeed", semente)
        return self

    def key_seletor(self, campo, t, valor, ease=None):
        """Anima start | end | offset do Range Selector."""
        self.camada.key(f"{self.sel}/{campo}", t, valor, ease=ease)
        return self


def distancia(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])
