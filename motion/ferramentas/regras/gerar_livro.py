#!/usr/bin/env python3
"""Gera o Livro de Regras Virais (Markdown) a partir de regras-virais.json.

O JSON é a FONTE DA VERDADE. Nunca edite o .md à mão: edite o JSON e rode
    python3 -I motion/ferramentas/regras/gerar_livro.py
a partir da raiz do repositório.

Também gera o bloco compacto "LEI VIRAL" (uma linha por regra), usado nos
prompts OM-06 e nos templates.
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]          # .../motion
JSON_PATH = RAIZ / "04-motor-viral" / "regras-virais.json"
MD_PATH = RAIZ / "04-motor-viral" / "06-livro-de-regras-virais.md"
DOSSIES = RAIZ / "14-estilo-mestre" / "dossies"

FORCA_ROTULO = {
    "plataforma": "🟦 Plataforma",
    "referencia": "🟩 Referência viral",
    "mercado": "🟨 Mercado",
    "hipotese": "🟪 Hipótese [VALIDAR]",
}


def link_video(ref: str) -> str:
    """Link para o dossiê do vídeo, se já existir (caminho relativo a 04-motor-viral/)."""
    if not ref.startswith("V"):
        return ref
    achados = sorted(DOSSIES.glob(f"{ref}-*.md"))
    if achados:
        return f"[{ref}](../14-estilo-mestre/dossies/{achados[0].name})"
    return ref


def fmt_fonte(f: dict) -> str:
    tipo = f.get("tipo")
    nota = f.get("nota", "")
    if tipo == "video":
        tempo = f" ({f['tempo']})" if f.get("tempo") else ""
        base = f"🎞️ {link_video(f['ref'])}{tempo}"
    elif tipo == "web":
        base = f"🌐 <{f['url']}>"
    elif tipo == "prompt":
        base = f"⚙️ Prompt base {f['ref']}"
    elif tipo == "dado":
        base = f"📏 Dado medido: {f['ref']}"
    elif tipo == "dono":
        base = "🗣️ Dono da OpenMind"
    else:
        base = tipo or "?"
    return f"{base}: {nota}" if nota else base


def gerar() -> str:
    d = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    regras = d["regras"]
    etapas = d["etapas"]
    por_etapa = {e["id"]: [r for r in regras if r["etapa"] == e["id"]] for e in etapas}

    L: list[str] = []
    a = L.append
    a("# 🚀 Livro de Regras Virais")
    a("")
    a("> **Módulo:** 04 · Motor Viral · **Status:** 🔵 Base pronta")
    a("> **Para que serve:** a LEI de viralização da ÓRBITA. São regras numeradas (RV-xx), cada uma com fonte, porquê, como aplicar, como checar e o erro que a IA costuma cometer. Junta o que os 16 vídeos virais de referência ensinam (FONTE-004) com o que o Instagram confirmou e com pesquisa de mercado.")
    a("> **Depende de:** [Algoritmo do Instagram](05-algoritmo-instagram.md), [Dossiês dos vídeos](../14-estilo-mestre/README.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md), [OM-06 · Camada Estilo Mestre](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md), [Templates](../14-estilo-mestre/templates/README.md), [Scorecard](../08-qualidade/01-scorecard.md)")
    a(f"> **Dono(a):** [PREENCHER: nome] · **Última revisão:** {d['atualizado_em']}")
    a("")
    a("> ⚙️ **Arquivo gerado.** A fonte da verdade é [`regras-virais.json`](regras-virais.json). Para mudar uma regra, edite o JSON e rode `python3 -I motion/ferramentas/regras/gerar_livro.py` a partir da raiz do repositório. Não edite este `.md` à mão.")
    a("")
    a("## 1. Como a IA usa este livro")
    a("")
    a("1. **Leia a etapa certa na hora certa.** As regras estão em ordem de produção (E0 → E7). No brief, aplique E0; no roteiro, E1, E2, E4 e E5; nos style frames e na animação, E3; na exportação, E6; depois de publicar, E7.")
    a("2. **Regra ⛔ eliminatória que falha = o vídeo não sai.** Ela reprova no Gate 3, antes até do Scorecard.")
    a("3. **Na ficha de produção, preencha a tabela de conformidade:** `RV-xx | aplicada como | checada (sim/não)`. Toda regra ⛔ precisa de uma linha.")
    a("4. **Nunca invente dados para cumprir uma regra.** Se a regra pede prova e não há dado real, demonstre (UI, processo, antes × depois) e marque `[PREENCHER: …]`.")
    a("5. **Força da regra:** " + " · ".join(f"{FORCA_ROTULO[k]}: {v}" for k, v in d["niveis_de_forca"].items()))
    a("")
    a("## 2. Mapa das etapas")
    a("")
    a("| Etapa | Nome | Quando | Regras |")
    a("|---|---|---|---|")
    for e in etapas:
        ids = ", ".join(r["id"] for r in por_etapa[e["id"]])
        a(f"| {e['id']} | {e['nome']} | {e['quando']} | {ids} |")
    a("")
    a("## 3. Checklist eliminatório (Gate 3)")
    a("")
    a("Copie para a ficha de produção. Qualquer caixa vazia = o vídeo volta.")
    a("")
    for r in regras:
        if r["eliminatoria"]:
            a(f"- [ ] **{r['id']} · {r['titulo']}**: {r['como_checar']}")
    a("")
    a("## 4. As regras, etapa por etapa")
    a("")
    for e in etapas:
        a(f"### {e['id']} · {e['nome']}")
        a("")
        a(f"*Quando:* {e['quando']}")
        a("")
        for r in por_etapa[e["id"]]:
            elim = " ⛔ eliminatória" if r["eliminatoria"] else ""
            a(f"#### {r['id']} · {r['titulo']}{elim}")
            a("")
            a(f"**Regra.** {r['regra']}")
            a("")
            a(f"**Por quê.** {r['por_que']}")
            a("")
            a("**Como aplicar.**")
            for passo in r["como_aplicar"]:
                a(f"- {passo}")
            a("")
            a(f"**Como checar.** {r['como_checar']}")
            a("")
            if r.get("exemplo_openmind") and r["exemplo_openmind"] != "—":
                a(f"**Exemplo OpenMind.** {r['exemplo_openmind']}")
                a("")
            a(f"**Erro comum da IA.** {r['erro_comum']}")
            a("")
            a(f"**Força:** {FORCA_ROTULO[r['forca']]} · **Fontes:** " + " · ".join(fmt_fonte(f) for f in r["fontes"]))
            if r.get("liga_com"):
                links = ", ".join(f"[{Path(x).stem}]({x})" for x in r["liga_com"])
                a(f"  ")
                a(f"**Ligações:** {links}")
            a("")
    a("## 5. Bloco compacto LEI VIRAL (para colar em prompts)")
    a("")
    a("Os prompts [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) e os [Templates](../14-estilo-mestre/templates/README.md) já trazem este bloco. Se colar à parte, cole inteiro.")
    a("")
    a("```text")
    a("LEI VIRAL ÓRBITA (aplique todas; ⛔ = eliminatória; nunca invente dados: sem dado real, demonstre e marque [PREENCHER])")
    for e in etapas:
        a(f"[{e['id']} · {e['nome'].upper()}]")
        for r in por_etapa[e["id"]]:
            marca = "⛔ " if r["eliminatoria"] else ""
            a(f"{marca}{r['id']} {r['titulo']}: {r['regra']}")
    a("```")
    a("")
    a("## 6. Fontes (acesso em 2026-12-19)")
    a("")
    urls = []
    for r in regras:
        for f in r["fontes"]:
            if f.get("tipo") == "web" and f["url"] not in urls:
                urls.append(f["url"])
    for u in urls:
        a(f"- <{u}>")
    a("- Vídeos de referência: [Registro de Fontes · FONTE-004](../12-referencias/00-registro-de-fontes.md) e [Dossiês](../14-estilo-mestre/README.md).")
    a("")
    a("---")
    a("### ✅ Critério de pronto")
    a("- [ ] Toda regra tem fonte, como aplicar e como checar")
    a("- [ ] O bloco LEI VIRAL está atualizado no OM-06 e nos templates (rode o gerador depois de mudar o JSON)")
    a("- [ ] Revisão mensal das regras 🟦 Plataforma feita em [Algoritmo do Instagram](05-algoritmo-instagram.md)")
    a("- [ ] Regras 🟪 Hipótese validadas ou descartadas com dados de 30 dias")
    a("")
    return "\n".join(L)


def lei_viral_texto() -> str:
    """Só o bloco LEI VIRAL (para embutir em prompts)."""
    md = gerar()
    ini = md.index("```text\nLEI VIRAL")
    fim = md.index("```", ini + 7)
    return md[ini + len("```text\n"):fim].rstrip() + "\n"


if __name__ == "__main__":
    import sys
    if "--lei" in sys.argv:
        print(lei_viral_texto(), end="")
    else:
        MD_PATH.write_text(gerar(), encoding="utf-8")
        print(f"ok: {MD_PATH.relative_to(RAIZ.parent)}")
