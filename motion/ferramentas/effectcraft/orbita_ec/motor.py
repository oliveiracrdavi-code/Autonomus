# -*- coding: utf-8 -*-
"""Executor: acha o effectcraft-cli, roda comandos, renderiza quadros e vídeos, fala MCP.

Só biblioteca padrão. A folha de contato usa Pillow se houver; senão, o ffmpeg (filtro tile).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from .catalogo import ErroOrbita

VERSAO_FIXADA = "0.26.0"


def binario():
    """Caminho do effectcraft-cli: $EFFECTCRAFT_CLI, PATH, ~/.local/bin ou o cache do instalar.sh."""
    candidatos = [os.environ.get("EFFECTCRAFT_CLI"), shutil.which("effectcraft-cli"),
                  os.path.expanduser("~/.local/bin/effectcraft-cli")]
    cache = os.path.expanduser(os.environ.get("ORBITA_EC_CACHE", "~/.cache/orbita-effectcraft"))
    if os.path.isdir(cache):
        for raiz, _, arquivos in os.walk(cache):
            if "effectcraft-cli" in arquivos:
                candidatos.append(os.path.join(raiz, "effectcraft-cli"))
    for c in candidatos:
        if c and os.path.isfile(c) and os.access(c, os.X_OK):
            return c
    raise ErroOrbita(
        "effectcraft-cli não encontrado. Instale com `bash motion/ferramentas/effectcraft/instalar.sh` "
        "(baixa a versão fixada, confere o SHA-256 e prepara as fontes)."
    )


def rodar(args, entrada=None, tempo=None):
    """Roda o CLI e devolve (código, stdout, stderr)."""
    p = subprocess.run([binario()] + list(args), input=entrada, capture_output=True, text=True, timeout=tempo)
    return p.returncode, p.stdout, p.stderr


def versao():
    cod, out, err = rodar(["info", "--empty", "--json"], tempo=60)
    try:
        return json.loads(out)
    except ValueError:
        return {"saida": (out or err).strip()}


def executar_passos(passos, projeto_saida, projeto_base=None, tempo=600):
    """Roda uma lista de passos {command, params} e salva o .ecproj. Devolve o JSON do CLI.

    Em erro, levanta ErroOrbita com o índice do passo (base 0), para quem chamou apontar a linha da cena.
    """
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as f:
        for p in passos:
            f.write(json.dumps({"command": p["command"], "params": p["params"]}, ensure_ascii=False) + "\n")
        caminho = f.name
    try:
        base = ["--project", projeto_base] if projeto_base else ["--empty"]
        cod, out, err = rodar(["run", "--commands", caminho] + base + ["--save-as", os.path.abspath(projeto_saida), "--json"],
                              tempo=tempo)
    finally:
        os.unlink(caminho)
    dados = None
    for linha in (out or "").splitlines():
        linha = linha.strip()
        if linha.startswith("{"):
            try:
                dados = json.loads(linha)
            except ValueError:
                pass
    if cod != 0 or not dados or "error" in dados:
        msg = (dados or {}).get("error") or (err or out or "").strip()
        erro = ErroOrbita(msg)
        m = re.search(r"\(step (\d+)\)", msg or "")
        erro.passo = int(m.group(1)) if m else None
        raise erro
    return dados


def rodar_jsx(arquivo_jsx, projeto_saida, projeto_base=None, tempo=600):
    """Roda um script .jsx (DOM do After Effects) e salva o .ecproj."""
    base = [projeto_base] if projeto_base else ["--empty"]
    cod, out, err = rodar(["script", os.path.abspath(arquivo_jsx)] + base + ["--save-as", os.path.abspath(projeto_saida)],
                          tempo=tempo)
    if cod != 0:
        raise ErroOrbita((err or out).strip())
    return (out or "").strip()


TICKS_POR_SEGUNDO = 254016000000  # unidade de tempo interna do .ecproj


def comps(projeto):
    """Lista as composições de um .ecproj (nome, tamanho, fps, duração em s, nº de camadas)."""
    with open(projeto, encoding="utf-8") as f:
        d = json.load(f)
    itens = d.get("items") or {}
    itens = itens.values() if isinstance(itens, dict) else itens
    saida = []
    for it in itens:
        k = it.get("kind") or {}
        if k.get("type") != "Comp":
            continue
        fr = k.get("frame_rate") or {}
        fps = fr.get("num", 0) / max(1, fr.get("den", 1)) if isinstance(fr, dict) else fr
        saida.append({"nome": it.get("name"), "largura": k.get("width"), "altura": k.get("height"), "fps": fps,
                      "duracao": round((k.get("duration") or 0) / TICKS_POR_SEGUNDO, 4),
                      "camadas": len(k.get("layers") or []), "ativa": it.get("id") == d.get("activeComp")})
    return saida


def quadro(projeto, comp, t, saida_png, lado=960, tempo=300):
    cod, out, err = rodar(["render-frame", "--project", projeto, "--comp", comp, "--time", f"{t:.4f}",
                           "--max-side", str(int(lado)), "--out", os.path.abspath(saida_png)], tempo=tempo)
    if cod != 0 or not os.path.exists(saida_png):
        raise ErroOrbita(f"render-frame falhou em t={t}: {(err or out).strip()[-600:]}")
    return saida_png


def video(projeto, comp, saida, formato="h264", inicio=None, fim=None, tempo=7200, extra=None):
    args = ["render", "--project", projeto, "--comp", comp, "--out", os.path.abspath(saida), "--format", formato]
    if inicio is not None:
        args += ["--start", str(inicio)]
    if fim is not None:
        args += ["--end", str(fim)]
    args += list(extra or [])
    cod, out, err = rodar(args, tempo=tempo)
    if cod != 0 or not os.path.exists(saida):
        raise ErroOrbita(f"render falhou: {(err or out).strip()[-800:]}")
    # Instagram: moov no início (faststart). Remux sem recodificar, se houver ffmpeg.
    if formato == "h264" and shutil.which("ffmpeg") and saida.lower().endswith(".mp4"):
        tmp = saida + ".fs.mp4"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", saida, "-c", "copy", "-movflags", "+faststart", tmp],
                           capture_output=True, text=True)
        if r.returncode == 0:
            os.replace(tmp, saida)
        elif os.path.exists(tmp):
            os.unlink(tmp)
    return saida


def folha(pngs, rotulos, saida_jpg, largura_celula=270, colunas=None):
    """Folha de contato (contact sheet) com rótulos. Pillow se houver; senão ffmpeg tile (sem rótulos)."""
    colunas = colunas or len(pngs)
    try:
        from PIL import Image, ImageDraw  # noqa: WPS433
    except ImportError:
        Image = None
    if Image is not None:
        ims = [Image.open(p).convert("RGB") for p in pngs]
        esc = [largura_celula / im.width for im in ims]
        ims = [im.resize((largura_celula, max(1, round(im.height * e)))) for im, e in zip(ims, esc)]
        alt = max(im.height for im in ims)
        linhas = (len(ims) + colunas - 1) // colunas
        topo, margem = 22, 8
        W = colunas * largura_celula + (colunas + 1) * margem
        H = linhas * (alt + topo) + (linhas + 1) * margem
        tela = Image.new("RGB", (W, H), (24, 24, 26))
        d = ImageDraw.Draw(tela)
        for i, (im, r) in enumerate(zip(ims, rotulos)):
            x = margem + (i % colunas) * (largura_celula + margem)
            y = margem + (i // colunas) * (alt + topo + margem)
            d.text((x + 2, y + 4), str(r), fill=(220, 220, 220))
            tela.paste(im, (x, y + topo))
        tela.save(saida_jpg, quality=88)
        return saida_jpg
    if not shutil.which("ffmpeg"):
        raise ErroOrbita("para a folha de contato instale Pillow (pip install pillow) ou ffmpeg")
    lista = tempfile.mkdtemp()
    for i, p in enumerate(pngs):
        shutil.copy(p, os.path.join(lista, f"q{i:03d}.png"))
    linhas = (len(pngs) + colunas - 1) // colunas
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(lista, "q%03d.png"), "-vf",
                    f"scale={largura_celula}:-1,tile={colunas}x{linhas}:padding=8:margin=8:color=0x18181a",
                    "-frames:v", "1", saida_jpg], check=True)
    shutil.rmtree(lista, ignore_errors=True)
    return saida_jpg


# ---------------------------------------------------------------------- MCP
class ClienteMCP:
    """Cliente MCP mínimo (JSON-RPC por stdio) para o servidor do EffectCraft."""

    def __init__(self, raiz_leitura, raiz_escrita):
        self.p = subprocess.Popen(
            [binario(), "mcp", "--automation-read-root", raiz_leitura, "--automation-write-root", raiz_escrita],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
        self.n = 0
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                "clientInfo": {"name": "orbita-ec", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        self.p.stdin.flush()

    def rpc(self, metodo, params):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": metodo, "params": params}) + "\n")
        self.p.stdin.flush()
        while True:
            linha = self.p.stdout.readline()
            if not linha:
                raise ErroOrbita("o servidor MCP fechou: " + self.p.stderr.read()[-1500:])
            msg = json.loads(linha)
            if msg.get("id") == self.n:
                if "error" in msg:
                    raise ErroOrbita(f"MCP {metodo}: {msg['error']}")
                return msg["result"]

    def ferramenta(self, nome, **args):
        r = self.rpc("tools/call", {"name": nome, "arguments": args})
        textos = [c["text"] for c in r.get("content", []) if c.get("type") == "text"]
        if r.get("isError"):
            raise ErroOrbita(f"{nome}: {' '.join(textos)[:1500]}")
        return "\n".join(textos)

    def fechar(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=30)
        except Exception:  # noqa: BLE001
            self.p.kill()


def gerar_catalogo(pasta_saida):
    """Regera ../catalogo a partir do binário instalado (MCP + DOM de script)."""
    os.makedirs(pasta_saida, exist_ok=True)
    tmp = tempfile.mkdtemp()
    cli = ClienteMCP(tmp, tmp)
    try:
        efeitos = json.loads(cli.ferramenta("list_effects"))
        comandos = json.loads(cli.ferramenta("list_commands"))
    finally:
        cli.fechar()
    # matchNames do After Effects (app.effects), presets de animação e de texto
    cod, out, err = rodar(["script", "--eval",
                           'var a=app.effects,o=[];for(var i=0;i<a.length;i++){o.push(a[i].displayName+"\\t"+a[i].matchName);}writeLn(o.join("\\n"));',
                           "--empty"], tempo=120)
    match = {}
    for linha in out.splitlines():
        if "\t" in linha:
            nome, mn = linha.split("\t", 1)
            match[nome.strip()] = mn.strip()
    presets = []
    for cmd, cat_padrao in (("anim.builtinPresets", None), ("text.presets", "Text (layer.applyTextPreset)")):
        cod, out, err = rodar(["exec", cmd, "--empty", "--json"], tempo=120)
        for p in json.loads(out):
            presets.append({"id": p.get("id"), "nome": p.get("name"), "categoria": p.get("category") or cat_padrao,
                            "direcao": p.get("direction"), "descricao": p.get("description"),
                            "comando": "anim.applyBuiltinPreset" if cmd == "anim.builtinPresets" else "layer.applyTextPreset"})
    info = versao()

    def param(p):
        q = {"id": p["id"], "nome": p.get("name"), "tipo": p.get("type")}
        for a, b in (("default", "padrao"), ("min", "min"), ("max", "max")):
            if a in p:
                q[b] = p[a]
        if "options" in p:
            q["opcoes"] = [{"label": o["label"], "value": o["value"]} for o in p["options"]]
        return q

    with open(os.path.join(pasta_saida, "efeitos.jsonl"), "w", encoding="utf-8") as f:
        for e in sorted(efeitos, key=lambda x: (x.get("category", ""), x["name"])):
            linha = {"nome": e["name"], "id": e["id"], "matchName": match.get(e["name"], e["id"]),
                     "categoria": e.get("category"), "gpu": e.get("gpu"), "params": [param(p) for p in e.get("params", [])]}
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    with open(os.path.join(pasta_saida, "comandos.jsonl"), "w", encoding="utf-8") as f:
        for c in sorted(comandos, key=lambda x: x["id"]):
            linha = {"id": c["id"], "rotulo": c.get("label"), "menu": c.get("menu"), "params": c.get("params")}
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    with open(os.path.join(pasta_saida, "presets.jsonl"), "w", encoding="utf-8") as f:
        for p in presets:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    with open(os.path.join(pasta_saida, "versao.json"), "w", encoding="utf-8") as f:
        import datetime
        json.dump({"effectcraft": info.get("version") or info, "gerado_em": datetime.date.today().isoformat(),
                   "efeitos": len(efeitos), "comandos": len(comandos), "presets": len(presets),
                   "origem": "list_effects/list_commands (MCP), app.effects (script), anim.builtinPresets, text.presets"},
                  f, ensure_ascii=False, indent=1)
    shutil.rmtree(tmp, ignore_errors=True)
    return len(efeitos), len(comandos), len(presets)


if __name__ == "__main__":  # pragma: no cover
    print(binario())
    sys.exit(0)
