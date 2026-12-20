# -*- coding: utf-8 -*-
"""Catálogo offline do EffectCraft: efeitos, comandos e presets, com busca e validação.

Os arquivos em ../catalogo/ são gerados do próprio EffectCraft (`ec.py catalogo --atualizar`):
- efeitos.jsonl  : 1 efeito por linha (nome do After Effects, id, matchName, categoria, parâmetros)
- comandos.jsonl : 1 comando do motor por linha (id, rótulo, menu, parâmetros documentados)
- presets.jsonl  : presets de animação e de texto embutidos

Tudo aqui é só biblioteca padrão do Python. Os erros sempre sugerem o nome mais parecido,
para a IA corrigir sozinha ("Você quis dizer: Light Sweep?").
"""
import difflib
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_CATALOGO = os.path.join(os.path.dirname(AQUI), "catalogo")


class ErroOrbita(Exception):
    """Erro com mensagem em PT-BR pensada para a IA ler e corrigir a cena."""


def norm(s):
    """Normaliza um nome para comparar: minúsculas, sem acento, só letras e números."""
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", s.lower())


# Apelidos em português (descritivos, não são a tradução oficial do After Effects em PT-BR).
APELIDOS_EFEITOS = {
    "desfoquegaussiano": "Gaussian Blur",
    "blurgaussiano": "Gaussian Blur",
    "desfoquedirecional": "Directional Blur",
    "blurdirecional": "Directional Blur",
    "desfoqueradial": "Radial Blur",
    "blurradial": "Radial Blur",
    "desfoquedelente": "Camera Lens Blur",
    "brilho": "Glow",
    "neon": "Glow",
    "varreduradeluz": "Light Sweep",
    "varredura": "Light Sweep",
    "vinheta": "Vignette",
    "ruido": "Noise",
    "grao": "Add Grain",
    "eco": "Echo",
    "rastro": "Echo",
    "sombraprojetada": "Drop Shadow",
    "sombra": "Drop Shadow",
    "preenchimento": "Fill",
    "degrade": "Gradient Ramp",
    "rampadegradiente": "Gradient Ramp",
    "wipelinear": "Linear Wipe",
    "limpezalinear": "Linear Wipe",
    "persianas": "Venetian Blinds",
    "deslocamentoturbulento": "Turbulent Displace",
    "ruidofractal": "Fractal Noise",
    "transformar": "Transform",
    "exposicao": "Exposure",
    "niveis": "Levels",
    "curvas": "Curves",
    "matizsaturacao": "Hue/Saturation",
    "tingir": "Tint",
    "raiosdeluz": "Light Rays",
    "reflexodelente": "Lens Flare",
    "estilhacar": "Shatter",
    "particulas": "CC Particle World",
    "ondulacao": "Wave Warp",
    "deslocarcanais": "Shift Channels",
    "escrever": "Write-on",
}


def _ler_jsonl(caminho):
    itens = []
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                itens.append(json.loads(linha))
    return itens


def _sugerir(alvo, candidatos, n=5):
    mapa = {}
    for c in candidatos:
        mapa.setdefault(norm(c), c)
    achados = difflib.get_close_matches(norm(alvo), list(mapa), n=n, cutoff=0.5)
    # também aceita quem contém o termo
    contem = [k for k in mapa if norm(alvo) and norm(alvo) in k and k not in achados]
    return [mapa[k] for k in achados + contem[: max(0, n - len(achados))]]


def hex_para_rgba(cor):
    """'#RRGGBB' ou '#RRGGBBAA' → [r, g, b, a] em 0..1. Listas passam direto (0..1 ou 0..255)."""
    if isinstance(cor, (list, tuple)):
        v = [float(x) for x in cor]
        if any(x > 1.0 for x in v):
            v = [x / 255.0 for x in v]
        if len(v) == 3:
            v.append(1.0)
        return [round(x, 6) for x in v]
    s = str(cor).strip().lstrip("#")
    if len(s) == 3:
        s = "".join(ch * 2 for ch in s)
    if not re.fullmatch(r"[0-9a-fA-F]{6}([0-9a-fA-F]{2})?", s):
        raise ErroOrbita(f"cor inválida: {cor!r} (use '#RRGGBB' ou [r, g, b] de 0 a 1)")
    v = [int(s[i:i + 2], 16) / 255.0 for i in range(0, len(s), 2)]
    if len(v) == 3:
        v.append(1.0)
    return [round(x, 6) for x in v]


class Catalogo:
    def __init__(self, pasta=PASTA_CATALOGO):
        self.pasta = pasta
        self._efeitos = None
        self._comandos = None
        self._presets = None

    # ------------------------------------------------------------------ carga
    def _arquivo(self, nome):
        p = os.path.join(self.pasta, nome)
        if not os.path.exists(p):
            raise ErroOrbita(
                f"catálogo ausente: {p}. Rode `python3 motion/ferramentas/effectcraft/ec.py catalogo --atualizar`."
            )
        return p

    @property
    def efeitos(self):
        if self._efeitos is None:
            self._efeitos = _ler_jsonl(self._arquivo("efeitos.jsonl"))
            self._idx_ef = {}
            for e in self._efeitos:
                for chave in (e["id"], e["nome"], e.get("matchName") or "", re.sub(r"^CC ", "", e["nome"])):
                    if chave:
                        self._idx_ef.setdefault(norm(chave), e)
                # o After Effects chama vários efeitos de "CC …": aceite com e sem o prefixo
                self._idx_ef.setdefault(norm("CC " + e["nome"]), e)
            for apelido, nome in APELIDOS_EFEITOS.items():
                if norm(nome) in self._idx_ef:
                    self._idx_ef.setdefault(apelido, self._idx_ef[norm(nome)])
        return self._efeitos

    @property
    def comandos(self):
        if self._comandos is None:
            self._comandos = _ler_jsonl(self._arquivo("comandos.jsonl"))
            self._idx_cmd = {c["id"]: c for c in self._comandos}
        return self._comandos

    @property
    def presets(self):
        if self._presets is None:
            self._presets = _ler_jsonl(self._arquivo("presets.jsonl"))
        return self._presets

    # ------------------------------------------------------------- consultas
    def efeito(self, nome):
        """Acha um efeito pelo nome do AE ('Glow'), matchName ('ADBE Glo2'), id ('ec.stylize.glow') ou apelido."""
        self.efeitos
        e = self._idx_ef.get(norm(nome))
        if e:
            return e
        sug = _sugerir(nome, [x["nome"] for x in self._efeitos] + list(APELIDOS_EFEITOS))
        raise ErroOrbita(
            f"efeito desconhecido: {nome!r}."
            + (f" Você quis dizer: {', '.join(sug)}?" if sug else "")
            + " Busque com `ec.py efeitos TERMO`."
        )

    def param(self, efeito, chave):
        """Acha um parâmetro do efeito pelo id ('radius'), nome do AE ('Glow Radius') ou forma curta ('glow_radius')."""
        alvo = norm(chave)
        prefixo = norm(efeito["nome"])
        for p in efeito["params"]:
            nomes = {norm(p["id"]), norm(p["id"].split("/")[-1]), norm(p.get("nome", ""))}
            nome_sem_prefixo = norm(p.get("nome", ""))
            if nome_sem_prefixo.startswith(prefixo):
                nomes.add(nome_sem_prefixo[len(prefixo):])
            if alvo in nomes:
                return p
        sug = _sugerir(chave, [p["id"] for p in efeito["params"]] + [p.get("nome", "") for p in efeito["params"]])
        lista = ", ".join(f"{p['id']} ({p.get('nome', '')})" for p in efeito["params"][:24])
        raise ErroOrbita(
            f"o efeito {efeito['nome']} não tem o parâmetro {chave!r}."
            + (f" Você quis dizer: {', '.join(sug)}?" if sug else "")
            + f" Parâmetros: {lista}{' …' if len(efeito['params']) > 24 else ''}"
        )

    def valor(self, efeito, p, v):
        """Converte e confere o valor de um parâmetro (rótulo de menu → número, '#hex' → RGBA, faixa)."""
        tipo = p.get("tipo")
        nome = f"{efeito['nome']} › {p.get('nome', p['id'])}"
        if tipo == "enum":
            if isinstance(v, str):
                for o in p.get("opcoes", []):
                    if norm(o["label"]) == norm(v):
                        return o["value"]
                rot = ", ".join(o["label"] for o in p.get("opcoes", []))
                raise ErroOrbita(f"{nome}: opção {v!r} não existe. Opções: {rot}")
            return v
        if tipo == "color":
            return hex_para_rgba(v)
        if tipo == "bool":
            return bool(v)
        if tipo == "scalar" and isinstance(v, (int, float)):
            lo, hi = p.get("min"), p.get("max")
            if lo is not None and hi is not None and not (lo <= v <= hi):
                raise ErroOrbita(f"{nome}: {v} fora da faixa {lo}..{hi}")
        if tipo == "vec2" and isinstance(v, (list, tuple)) and len(v) == 2:
            return [float(v[0]), float(v[1])]
        return v

    def comando(self, cid):
        self.comandos
        c = self._idx_cmd.get(cid)
        if c:
            return c
        sug = _sugerir(cid, list(self._idx_cmd))
        raise ErroOrbita(
            f"comando desconhecido do motor: {cid!r}."
            + (f" Você quis dizer: {', '.join(sug)}?" if sug else "")
            + " Busque com `ec.py comandos TERMO`."
        )

    # ---------------------------------------------------------------- busca
    @staticmethod
    def _pontua(termo, campos):
        t = norm(termo)
        melhor = 0.0
        for c in campos:
            n = norm(c)
            if not n:
                continue
            if n == t:
                return 3.0
            if n.startswith(t):
                melhor = max(melhor, 2.0)
            elif t in n:
                melhor = max(melhor, 1.5)
            else:
                melhor = max(melhor, difflib.SequenceMatcher(None, t, n).ratio())
        return melhor

    def buscar_efeitos(self, termo="", categoria=None, limite=40):
        res = []
        for e in self.efeitos:
            if categoria and norm(categoria) not in norm(e.get("categoria", "")):
                continue
            campos = [e["nome"], e["id"], e.get("matchName", ""), e.get("categoria", "")]
            campos += [a for a, n in APELIDOS_EFEITOS.items() if n == e["nome"]]
            s = self._pontua(termo, campos) if termo else 1.0
            if s >= 0.75:
                res.append((s, e))
        res.sort(key=lambda x: (-x[0], x[1]["nome"]))
        return [e for _, e in res[:limite]]

    def buscar_comandos(self, termo="", limite=40):
        res = []
        for c in self.comandos:
            campos = [c["id"], c.get("rotulo", ""), " ".join(c.get("menu") or [])]
            s = self._pontua(termo, campos) if termo else 1.0
            if s < 0.75 and termo and norm(termo) in norm(c.get("params") or ""):
                s = 0.8
            if s >= 0.75:
                res.append((s, c))
        res.sort(key=lambda x: (-x[0], x[1]["id"]))
        return [c for _, c in res[:limite]]

    def buscar_presets(self, termo="", limite=80):
        res = []
        for p in self.presets:
            campos = [p.get("id", ""), p.get("nome", ""), p.get("categoria", ""), p.get("descricao", "")]
            s = self._pontua(termo, campos) if termo else 1.0
            if s >= 0.75:
                res.append((s, p))
        res.sort(key=lambda x: (-x[0], x[1].get("categoria", ""), x[1].get("nome", "")))
        return [p for _, p in res[:limite]]


CATALOGO = Catalogo()
