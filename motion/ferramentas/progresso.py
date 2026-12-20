#!/usr/bin/env python3
"""
progresso.py · Medidor de preenchimento da ÓRBITA (Divisão de Motion da OpenMind)

Varre todos os arquivos .md dentro de motion/ e mostra, por módulo:
  • o status declarado no cabeçalho de cada documento
      🔴 Vazio · 🟡 Em preenchimento · 🟢 Completo · 🔵 Base pronta · — sem status
  • quantos marcadores ainda existem em cada documento:
      [PREENCHER …]  informação que só a OpenMind tem
      [VALIDAR …]    proposta do Claude esperando aprovação
      [VERIFICAR …]  fato externo que pode mudar (conferir antes de usar)
  • a PRONTIDÃO geral = % de documentos sem nenhum [PREENCHER

Uso (a partir da raiz do repositório):
  python3 motion/ferramentas/progresso.py               # painel por módulo
  python3 motion/ferramentas/progresso.py --todo        # cada [PREENCHER como arquivo:linha: texto
  python3 motion/ferramentas/progresso.py --validar     # cada [VALIDAR
  python3 motion/ferramentas/progresso.py --verificar   # cada [VERIFICAR
  python3 motion/ferramentas/progresso.py --modulo 04   # filtra um módulo (combina com as opções acima)

Modelos (arquivos dentro de pastas _TEMPLATE) aparecem no painel, mas não entram
na Prontidão, porque os campos deles são preenchidos a cada produção.
Só usa a biblioteca padrão do Python 3.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # .../motion
REPO = BASE.parent

MARCADORES = {
    "PREENCHER": re.compile(r"\[PREENCHER"),
    "VALIDAR": re.compile(r"\[VALIDAR"),
    "VERIFICAR": re.compile(r"\[VERIFICAR"),
}
STATUS_EMOJIS = ("🔴", "🟡", "🟢", "🔵")
LEGENDA = "🔴 Vazio · 🟡 Em preenchimento · 🟢 Completo · 🔵 Base pronta · — sem status"


def largura(texto):
    """Largura aproximada no terminal (emoji e caracteres largos ocupam 2 colunas)."""
    total = 0
    for ch in texto:
        if unicodedata.category(ch) in ("Mn", "Me", "Cf"):
            continue
        total += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return total


def ajusta(texto, n, direita=False):
    espaco = " " * max(0, n - largura(texto))
    return espaco + texto if direita else texto + espaco


def modulo_de(caminho):
    partes = caminho.relative_to(BASE).parts
    return partes[0] if len(partes) > 1 else "raiz"


def eh_modelo(caminho):
    return "_TEMPLATE" in caminho.relative_to(BASE).parts


def ler(caminho):
    try:
        return caminho.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as erro:
        print(f"aviso: não consegui ler {caminho}: {erro}", file=sys.stderr)
        return []


def status_de(linhas):
    for linha in linhas[:25]:
        if "**Status:**" in linha:
            resto = linha.split("**Status:**", 1)[1]
            achados = [(resto.find(e), e) for e in STATUS_EMOJIS if e in resto]
            if achados:
                return min(achados)[1]
            return "—"
    return "—"


def coletar(filtro):
    docs = []
    if not BASE.is_dir():
        return docs
    for caminho in sorted(BASE.rglob("*.md")):
        if "node_modules" in caminho.parts:  # dependências de terceiros (motor, style-frames) não são documentos da ÓRBITA
            continue
        rel = caminho.relative_to(BASE)
        if any(parte.startswith(".") for parte in rel.parts):
            continue
        modulo = modulo_de(caminho)
        if filtro and not modulo.startswith(filtro):
            continue
        linhas = ler(caminho)
        contagem = {nome: 0 for nome in MARCADORES}
        ocorrencias = {nome: [] for nome in MARCADORES}
        for numero, linha in enumerate(linhas, 1):
            for nome, regex in MARCADORES.items():
                quantos = len(regex.findall(linha))
                if quantos:
                    contagem[nome] += quantos
                    ocorrencias[nome].append((numero, linha.strip()))
        docs.append({
            "caminho": caminho,
            "modulo": modulo,
            "nome": str(Path(*rel.parts[1:])) if modulo != "raiz" else rel.name,
            "status": status_de(linhas),
            "modelo": eh_modelo(caminho),
            "contagem": contagem,
            "ocorrencias": ocorrencias,
        })
    return docs


def barra(pct, tamanho=24):
    cheio = round(pct / 100 * tamanho)
    return "█" * cheio + "░" * (tamanho - cheio)


def painel(docs, filtro):
    titulo = "ÓRBITA · Painel de preenchimento (motion/)"
    if filtro:
        titulo += f" · módulo {filtro}"
    print(titulo)
    print("Legenda:", LEGENDA)
    if not docs:
        print("\nNenhum documento encontrado.")
        return
    col_nome = max(34, max(largura(d["nome"]) + (9 if d["modelo"] else 0) for d in docs) + 2)
    cab = (ajusta("Documento", col_nome) + ajusta("Status", 8)
           + ajusta("PREENCHER", 11, True) + ajusta("VALIDAR", 9, True) + ajusta("VERIFICAR", 11, True))
    modulo_atual = None
    for d in docs:
        if d["modulo"] != modulo_atual:
            modulo_atual = d["modulo"]
            print(f"\n▸ {modulo_atual}")
            print("  " + cab)
        nome = d["nome"] + (" (modelo)" if d["modelo"] else "")
        c = d["contagem"]
        print("  " + ajusta(nome, col_nome) + ajusta(d["status"], 8)
              + ajusta(str(c["PREENCHER"]), 11, True)
              + ajusta(str(c["VALIDAR"]), 9, True)
              + ajusta(str(c["VERIFICAR"]), 11, True))

    reais = [d for d in docs if not d["modelo"]]
    por_status = {e: sum(1 for d in reais if d["status"] == e) for e in STATUS_EMOJIS + ("—",)}
    totais = {nome: sum(d["contagem"][nome] for d in (reais if nome == "PREENCHER" else docs))
              for nome in MARCADORES}
    prontos = sum(1 for d in reais if d["contagem"]["PREENCHER"] == 0)
    pct = round(100 * prontos / len(reais)) if reais else 0

    print("\n" + "─" * 72)
    print(f"Documentos: {len(reais)} (+ {len(docs) - len(reais)} modelo(s))  ·  "
          + "  ".join(f"{e} {n}" for e, n in por_status.items()))
    print(f"Marcadores: PREENCHER {totais['PREENCHER']}  ·  VALIDAR {totais['VALIDAR']}"
          f"  ·  VERIFICAR {totais['VERIFICAR']}")
    print(f"PRONTIDÃO: {prontos}/{len(reais)} documentos sem [PREENCHER]  {barra(pct)}  {pct}%")
    print("Dica: --todo lista cada pendência · --validar lista as propostas para aprovar")


def listar(docs, nome):
    # campos [PREENCHER] de modelos (_TEMPLATE) são preenchidos a cada produção: ficam fora da lista
    alvo = [d for d in docs if not (d["modelo"] and nome == "PREENCHER")]
    total = sum(d["contagem"][nome] for d in alvo)
    print(f"\n[{nome}] · {total} ocorrência(s)")
    for d in alvo:
        for numero, texto in d["ocorrencias"][nome]:
            if len(texto) > 170:
                texto = texto[:167] + "..."
            print(f"{d['caminho'].relative_to(REPO)}:{numero}: {texto}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(errors="replace")
        except (ValueError, OSError):
            pass
    parser = argparse.ArgumentParser(description="Painel de preenchimento da ÓRBITA (motion/).")
    parser.add_argument("--todo", action="store_true", help="lista cada [PREENCHER] (arquivo:linha: texto)")
    parser.add_argument("--validar", action="store_true", help="lista cada [VALIDAR]")
    parser.add_argument("--verificar", action="store_true", help="lista cada [VERIFICAR]")
    parser.add_argument("--modulo", metavar="NN", help="filtra por módulo (ex.: 04, ou 'raiz')")
    args = parser.parse_args()

    if not BASE.is_dir():
        print(f"Pasta motion/ não encontrada em {BASE}", file=sys.stderr)
        return 1

    docs = coletar(args.modulo)
    pedidos = [("PREENCHER", args.todo), ("VALIDAR", args.validar), ("VERIFICAR", args.verificar)]
    if any(ativo for _, ativo in pedidos):
        if not docs:
            print("Nenhum documento encontrado.")
        for nome, ativo in pedidos:
            if ativo:
                listar(docs, nome)
    else:
        painel(docs, args.modulo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
