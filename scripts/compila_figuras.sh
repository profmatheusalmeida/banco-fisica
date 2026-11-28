#!/bin/bash
# Compila figuras TikZ (figuras/src/NOME.tex) em SVG para o player (player/data/figs/NOME.svg).
# uso: scripts/compila_figuras.sh [NOME ...]   (sem nomes: todas)
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; T="$R/figuras/_build"; mkdir -p "$T" "$R/player/data/figs"
cd "$T"
nomes="$@"; [ -z "$nomes" ] && nomes=$(cd "$R/figuras/src" && ls *.tex | sed 's/\.tex$//')
for n in $nomes; do
  cat > "_$n.tex" <<EOT
\documentclass[border=3pt]{standalone}
\input{../estilo.tex}\input{../biblioteca.tex}\usepackage{etoolbox}\input{../estilo-flat.tex}\input{../biblioteca-flat.tex}
\def\ink{black}\def\fundo{white}
\begin{document}\color{\ink}\input{../src/$n.tex}\end{document}
EOT
  xelatex -interaction=nonstopmode -halt-on-error "_$n.tex" > "_$n.out" 2>&1 || { echo "ERRO $n"; grep -A4 "^!" "_$n.log" | head -12; exit 1; }
  pdftocairo -svg "_$n.pdf" "$R/player/data/figs/$n.svg"
  echo "ok $n"
done
