#!/usr/bin/env bash
# Gera os sprites 3D de teclas usados pela peça de calibração (OM-R000). Uso: gerar_teclas.sh PYTHON_COM_BPY [PASTA_SAIDA]
set -euo pipefail
PY="$1"; OUT="${2:-$(cd "$(dirname "$0")/../../../assets/3d/teclas" && pwd)}"; T="$(dirname "$0")/tecla.py"
mkdir -p "$OUT"
r() { "$PY" -I "$T" "$@" >/dev/null 2>&1 || { echo "falhou: $*"; exit 1; }; }
# heróis (luz de estúdio, mundo claro)
r --rotulo C    --cor branca --res 1100 --amostras 128 --saida "$OUT/tecla_C_branca.png" &
r --rotulo V    --cor branca --res 1100 --amostras 128 --saida "$OUT/tecla_V_branca.png" ; wait
r --rotulo Ctrl --cor azul --largura 1.5 --res 1100 --amostras 128 --saida "$OUT/tecla_Ctrl_azul.png" &
r --rotulo C    --cor branca --res 1100 --amostras 128 --incl 70 --giro 8 --saida "$OUT/tecla_C_branca_topo.png" ; wait
# chuva no mundo escuro (luz vermelha já no objeto)
i=0
for spec in "C,grafite,25,10,-30" "V,grafite,-15,30,40" "Ctrl,grafite,40,-20,10" "C,branca,10,45,-60" "V,branca,-30,-15,75" "Ctrl,branca,20,25,-15"; do
  IFS=, read -r ro co x y z <<<"$spec"; lg=1.0; [ "$ro" = Ctrl ] && lg=1.5
  r --rotulo "$ro" --cor "$co" --largura $lg --rot="$x,$y,$z" --clima escuro-vermelho --res 640 --amostras 64 --saida "$OUT/chuva_${i}.png" &
  i=$((i+1)); [ $((i % 2)) -eq 0 ] && wait
done; wait
echo "ok: $OUT"
