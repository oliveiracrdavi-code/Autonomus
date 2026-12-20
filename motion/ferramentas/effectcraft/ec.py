#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ec.py: o painel único da ÓRBITA para operar o EffectCraft (After Effects open source) por IA.

    python3 motion/ferramentas/effectcraft/ec.py doutor                 # está tudo instalado?
    python3 motion/ferramentas/effectcraft/ec.py produzir CENA.py       # constrói → folha → MP4 → auditoria
    python3 motion/ferramentas/effectcraft/ec.py construir CENA.py|.jsx|.jsonl
    python3 motion/ferramentas/effectcraft/ec.py quadros CENA|PROJ.ecproj [--n 8 | --tempos 0.5,1.2]
    python3 motion/ferramentas/effectcraft/ec.py render CENA|PROJ.ecproj [--saida video.mp4]
    python3 motion/ferramentas/effectcraft/ec.py auditar video.mp4
    python3 motion/ferramentas/effectcraft/ec.py efeitos [TERMO] | efeito NOME | comandos [TERMO] | comando ID
    python3 motion/ferramentas/effectcraft/ec.py presets [TERMO] | fontes [TERMO] | props PROJ COMP CAMADA
    python3 motion/ferramentas/effectcraft/ec.py catalogo --atualizar

Cenas .py usam a biblioteca orbita_ec (ver README). Cenas .jsx são scripts do After Effects (ExtendScript,
o mesmo DOM do AE: app.project, layers.addText, property("ADBE …")). .jsonl são comandos crus do motor.
"""
import argparse
import json
import os
import runpy
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from orbita_ec import CATALOGO, ErroOrbita, Projeto  # noqa: E402
from orbita_ec import motor  # noqa: E402

AUDITOR = os.path.normpath(os.path.join(AQUI, "..", "auditoria", "auditar.py"))
FAMILIAS_ORBITA = ["Montserrat", "Inter Tight", "Inter", "Instrument Serif", "Archivo Black", "Bricolage Grotesque"]


def _p(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ cenas
def carregar_cena_py(caminho):
    """Roda a cena .py e devolve (Projeto, nome da comp principal)."""
    ns = runpy.run_path(caminho, run_name="__cena__")
    proj = ns.get("PROJETO")
    if proj is None and callable(ns.get("cena")):
        proj = ns["cena"]()
    if not isinstance(proj, Projeto):
        raise ErroOrbita(f"{caminho}: defina PROJETO = Projeto(...) ou uma função cena() que devolve o Projeto")
    principal = ns.get("PRINCIPAL") or next(iter(proj.comps), None)
    return proj, principal


def construir(cena, saida=None):
    """Constrói o .ecproj a partir de .py, .jsx ou .jsonl. Devolve (caminho do .ecproj, comp principal)."""
    cena = os.path.abspath(cena)
    base, ext = os.path.splitext(cena)
    ext = ext.lower()
    if ext == ".ecproj":
        return cena, None
    pasta = os.path.abspath(saida or os.path.join(os.path.dirname(cena), "render"))
    os.makedirs(pasta, exist_ok=True)
    nome = os.path.basename(base)
    proj_saida = os.path.join(pasta, nome + ".ecproj")
    principal = None
    if ext == ".py":
        proj, principal = carregar_cena_py(cena)
        proj.salvar_jsonl(os.path.join(pasta, nome + ".jsonl"))
        try:
            motor.executar_passos(proj.passos, proj_saida)
        except ErroOrbita as e:
            i = getattr(e, "passo", None)
            if i is not None and 0 <= i < len(proj.passos):
                ps = proj.passos[i]
                raise ErroOrbita(f"passo {i} ({ps['origem']}) {ps['command']} "
                                 f"{json.dumps(ps['params'], ensure_ascii=False)[:400]}\n   motor: {e}") from None
            raise
        _p(f"✅ construída: {proj_saida}  ({len(proj.passos)} passos)")
    elif ext == ".jsx":
        out = motor.rodar_jsx(cena, proj_saida)
        if out:
            _p(out)
        _p(f"✅ construída: {proj_saida}  (script do After Effects)")
    elif ext in (".jsonl", ".json"):
        with open(cena, encoding="utf-8") as f:
            txt = f.read().strip()
        passos = json.loads(txt) if txt.startswith("[") else [json.loads(x) for x in txt.splitlines() if x.strip()]
        passos = [{"command": p.get("command") or p.get("id"), "params": p.get("params", {})} for p in passos]
        motor.executar_passos(passos, proj_saida)
        _p(f"✅ construída: {proj_saida}  ({len(passos)} passos crus)")
    else:
        raise ErroOrbita(f"tipo de cena não suportado: {ext} (use .py, .jsx, .jsonl ou .ecproj)")
    return proj_saida, principal


def escolher_comp(projeto, pedida=None, principal=None):
    cs = motor.comps(projeto)
    if not cs:
        raise ErroOrbita(f"{projeto} não tem composição")
    for alvo in (pedida, principal):
        if alvo:
            for c in cs:
                if c["nome"] == alvo:
                    return c
            if alvo == pedida:
                raise ErroOrbita(f"comp {pedida!r} não existe. Comps: {', '.join(c['nome'] for c in cs)}")
    ativas = [c for c in cs if c.get("ativa")]
    return ativas[0] if ativas else cs[0]


def quadros(projeto, comp, tempos=None, n=8, lado=960, pasta=None, colunas=None):
    pasta = pasta or os.path.join(os.path.dirname(projeto), "quadros")
    os.makedirs(pasta, exist_ok=True)
    dur = float(comp["duracao"] or 1)
    if not tempos:
        tempos = [round(dur * (i + 0.5) / n, 3) for i in range(n)]
    pngs = []
    for t in tempos:
        png = os.path.join(pasta, f"q-{t:07.3f}s.png")
        motor.quadro(projeto, comp["nome"], t, png, lado=lado)
        pngs.append(png)
    folha = os.path.join(pasta, f"folha-{comp['nome']}.jpg".replace(" ", "_"))
    motor.folha(pngs, [f"{t:.2f}s" for t in tempos], folha, largura_celula=270,
                colunas=colunas or min(len(pngs), 8))
    _p(f"🖼️  {len(pngs)} quadros em {pasta}")
    _p(f"🖼️  folha de contato: {folha}")
    return pngs, folha


def render(projeto, comp, saida=None, formato="h264", inicio=None, fim=None):
    saida = saida or os.path.join(os.path.dirname(projeto), f"{comp['nome']}.mp4".replace(" ", "_"))
    motor.video(projeto, comp["nome"], saida, formato=formato, inicio=inicio, fim=fim)
    _p(f"🎬 vídeo: {saida}")
    return saida


def auditar(video, pasta=None):
    if not os.path.exists(AUDITOR):
        raise ErroOrbita(f"auditor não encontrado em {AUDITOR}")
    pasta = pasta or os.path.join(os.path.dirname(os.path.abspath(video)), "auditoria")
    os.makedirs(pasta, exist_ok=True)
    r = subprocess.run([sys.executable, "-I", AUDITOR, "video", os.path.abspath(video), "--saida", pasta],
                       capture_output=True, text=True)
    _p(r.stdout.strip())
    if r.returncode not in (0, 1) and r.stderr:
        _p(r.stderr.strip()[-1500:])
    return r.returncode, pasta


# ------------------------------------------------------------- consultas
def mostrar_efeito(e, completo=True):
    _p(f"■ {e['nome']}  ·  id {e['id']}  ·  matchName {e.get('matchName')}  ·  {e.get('categoria')}"
       + ("  · GPU" if e.get("gpu") else ""))
    if not completo:
        return
    for p in e["params"]:
        s = f"   {p['id']:<28} {p.get('tipo', ''):<7} {p.get('nome', '')}"
        if "padrao" in p:
            s += f"  = {json.dumps(p['padrao'], ensure_ascii=False)}"
        if p.get("tipo") == "scalar" and "min" in p:
            s += f"  [{p['min']} … {p['max']}]"
        if "opcoes" in p:
            s += "  {" + ", ".join(f"{o['label']}={o['value']}" for o in p["opcoes"]) + "}"
        _p(s)
    _p("   uso: camada.efeito(\"%s\", %s)" % (e["nome"], ", ".join(
        f"{p['id'].split('/')[-1]}=…" for p in e["params"][:3] if "/" not in p["id"])))


def fontes(termo=""):
    if not shutil.which("fc-list"):
        raise ErroOrbita("fc-list não encontrado (fontconfig)")
    out = subprocess.run(["fc-list", ":", "family", "style"], capture_output=True, text=True).stdout
    fam = {}
    for linha in out.splitlines():
        partes = linha.split(":")
        f = partes[0].split(",")[0].strip()
        st = partes[1].replace("style=", "").split(",")[0].strip() if len(partes) > 1 else ""
        if termo.lower() in f.lower():
            fam.setdefault(f, set()).add(st)
    return {k: sorted(v) for k, v in sorted(fam.items())}


def doutor():
    ok = True
    try:
        b = motor.binario()
        info = motor.versao()
        v = (info.get("engine") or {}).get("version") or info.get("version") or info
        _p(f"✅ effectcraft-cli: {b}")
        _p(f"   versão: {json.dumps(v, ensure_ascii=False)[:200]} (fixada no instalar.sh: {motor.VERSAO_FIXADA})")
    except ErroOrbita as e:
        ok = False
        _p(f"❌ {e}")
    try:
        _p(f"✅ catálogo: {len(CATALOGO.efeitos)} efeitos · {len(CATALOGO.comandos)} comandos · "
           f"{len(CATALOGO.presets)} presets")
    except ErroOrbita as e:
        ok = False
        _p(f"❌ {e}")
    try:
        fam = fontes()
        faltam = [f for f in FAMILIAS_ORBITA if f not in fam]
        _p("✅ fontes da ÓRBITA instaladas" if not faltam else f"⚠️  fontes faltando: {', '.join(faltam)} "
           "(rode instalar.sh)")
    except ErroOrbita as e:
        _p(f"⚠️  {e}")
    for nome in ("ffmpeg", "ffprobe"):
        _p(("✅ " if shutil.which(nome) else "⚠️  sem ") + nome)
    try:
        import PIL  # noqa: F401
        _p("✅ Pillow (folha de contato com rótulos)")
    except ImportError:
        _p("⚠️  sem Pillow: a folha de contato sai sem rótulos (via ffmpeg)")
    _p(("✅ auditor: " if os.path.exists(AUDITOR) else "❌ auditor ausente: ") + AUDITOR)
    return 0 if ok else 1


# --------------------------------------------------------------------- CLI
def main(argv=None):
    if hasattr(__import__("signal"), "SIGPIPE"):
        import signal
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)   # `ec.py efeitos | head` sem traceback
    ap = argparse.ArgumentParser(prog="ec.py", description="Operar o EffectCraft (After Effects open source) por IA")
    sub = ap.add_subparsers(dest="acao", required=True)

    sub.add_parser("doutor", help="confere instalação, catálogo, fontes, ffmpeg e auditor")

    s = sub.add_parser("construir", help="cena .py/.jsx/.jsonl → projeto .ecproj")
    s.add_argument("cena")
    s.add_argument("--saida")

    for nome in ("quadros", "render", "produzir"):
        s = sub.add_parser(nome)
        s.add_argument("cena", help=".py, .jsx, .jsonl ou .ecproj")
        s.add_argument("--comp")
        s.add_argument("--saida", help="pasta (quadros/produzir) ou arquivo de vídeo (render)")
        if nome in ("quadros", "produzir"):
            s.add_argument("--n", type=int, default=8)
            s.add_argument("--tempos", help="lista em segundos: 0.3,0.8,1.5")
            s.add_argument("--lado", type=int, default=960, help="maior lado do quadro em px")
        if nome in ("render", "produzir"):
            s.add_argument("--formato", default="h264")
            s.add_argument("--inicio", type=float)
            s.add_argument("--fim", type=float)
        if nome == "produzir":
            s.add_argument("--sem-video", action="store_true")
            s.add_argument("--sem-auditoria", action="store_true")

    s = sub.add_parser("auditar", help="auditoria pesada (G1–G9) de um vídeo")
    s.add_argument("video")
    s.add_argument("--saida")

    s = sub.add_parser("efeitos", help="busca efeitos (nome do AE, matchName, apelido PT-BR, categoria)")
    s.add_argument("termo", nargs="?", default="")
    s.add_argument("--categoria")
    s = sub.add_parser("efeito", help="todos os parâmetros de um efeito")
    s.add_argument("nome")
    s = sub.add_parser("comandos", help="busca comandos do motor")
    s.add_argument("termo", nargs="?", default="")
    s = sub.add_parser("comando", help="documentação de um comando do motor")
    s.add_argument("id")
    s = sub.add_parser("presets", help="presets embutidos (animação e texto)")
    s.add_argument("termo", nargs="?", default="")
    s = sub.add_parser("fontes", help="famílias de fonte instaladas")
    s.add_argument("termo", nargs="?", default="")
    s = sub.add_parser("props", help="árvore de propriedades de uma camada (caminhos para set/key)")
    s.add_argument("projeto")
    s.add_argument("comp")
    s.add_argument("camada")
    s.add_argument("--tempo", type=float)
    s = sub.add_parser("catalogo", help="regera catalogo/ a partir do binário instalado")
    s.add_argument("--atualizar", action="store_true", required=True)

    a = ap.parse_args(argv)
    try:
        if a.acao == "doutor":
            return doutor()
        if a.acao == "construir":
            construir(a.cena, a.saida)
            return 0
        if a.acao in ("quadros", "render", "produzir"):
            pasta = a.saida if a.acao != "render" else None
            proj, principal = construir(a.cena, pasta)
            comp = escolher_comp(proj, a.comp, principal)
            _p(f"   comp: {comp['nome']} · {comp['largura']}×{comp['altura']} · {comp['fps']} fps · "
               f"{comp['duracao']} s · {comp['camadas']} camadas")
            tempos = [float(x) for x in a.tempos.split(",")] if getattr(a, "tempos", None) else None
            if a.acao == "quadros":
                quadros(proj, comp, tempos, a.n, a.lado)
                return 0
            if a.acao == "render":
                render(proj, comp, a.saida, a.formato, a.inicio, a.fim)
                return 0
            quadros(proj, comp, tempos, a.n, a.lado)
            if a.sem_video:
                return 0
            video = render(proj, comp, None, a.formato, a.inicio, a.fim)
            if not a.sem_auditoria:
                cod, _ = auditar(video)
                return cod
            return 0
        if a.acao == "auditar":
            return auditar(a.video, a.saida)[0]
        if a.acao == "efeitos":
            res = CATALOGO.buscar_efeitos(a.termo, a.categoria)
            for e in res:
                mostrar_efeito(e, completo=False)
            _p(f"({len(res)} efeito(s); detalhes: ec.py efeito NOME)")
            return 0
        if a.acao == "efeito":
            mostrar_efeito(CATALOGO.efeito(a.nome))
            return 0
        if a.acao == "comandos":
            res = CATALOGO.buscar_comandos(a.termo)
            for c in res:
                _p(f"■ {c['id']:<34} {c.get('rotulo') or ''}")
            _p(f"({len(res)} comando(s); detalhes: ec.py comando ID)")
            return 0
        if a.acao == "comando":
            c = CATALOGO.comando(a.id)
            _p(f"■ {c['id']}  ·  {c.get('rotulo')}  ·  menu: {' › '.join(c.get('menu') or []) or '—'}")
            _p(f"   params: {c.get('params') or '(nenhum)'}")
            _p(f"   uso: projeto.cmd(\"{c['id']}\", ...)  (dentro da comp ativa)")
            return 0
        if a.acao == "presets":
            for p in CATALOGO.buscar_presets(a.termo):
                _p(f"■ {p.get('id'):<22} {p.get('categoria') or '':<28} {p.get('descricao') or ''}")
            return 0
        if a.acao == "fontes":
            for f, st in fontes(a.termo).items():
                _p(f"■ {f}: {', '.join(x for x in st if x)}")
            return 0
        if a.acao == "props":
            args = ["props", a.comp, a.camada, "--project", a.projeto, "--flat"]
            if a.tempo is not None:
                args += ["--time", str(a.tempo)]
            cod, out, err = motor.rodar(args, tempo=120)
            _p(out or err)
            return cod
        if a.acao == "catalogo":
            n = motor.gerar_catalogo(os.path.join(AQUI, "catalogo"))
            _p(f"✅ catálogo regerado: {n[0]} efeitos · {n[1]} comandos · {n[2]} presets")
            return 0
    except ErroOrbita as e:
        _p(f"❌ {e}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
