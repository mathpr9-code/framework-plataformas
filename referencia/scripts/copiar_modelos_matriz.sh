#!/usr/bin/env bash
# Copia os modelos da Matriz de Segurança para docs/seguranca/, fixando o commit da Matriz usado.
# Uso: bash scripts/copiar_modelos_matriz.sh <commit-da-matriz>
# Não sobrescreve arquivo já preenchido (sem o marcador MODELO-PENDENTE).
set -euo pipefail
commit="${1:?informe o commit da Matriz (git ls-remote https://github.com/mathpr9-code/matriz-seguranca main)}"
base="https://raw.githubusercontent.com/mathpr9-code/matriz-seguranca/${commit}/modelos"
copiar() { # $1 modelo, $2 destino
  if [ -f "$2" ] && ! grep -q "MODELO-PENDENTE" "$2"; then
    echo "mantido (já preenchido): $2"; return
  fi
  curl -fsSL "$base/$1" -o "$2.tmp"
  sed "s/<commit do matriz-seguranca usado>/${commit}/; s/<commit do matriz-seguranca>/${commit}/" "$2.tmp" > "$2"
  rm -f "$2.tmp"
  echo "copiado: $1 -> $2"
}
mkdir -p docs/seguranca/evidencias docs/seguranca/revisoes docs/seguranca/modelos
copiar matriz-da-plataforma.md docs/seguranca/matriz.md
copiar modelo-de-ameacas.md docs/seguranca/modelo-de-ameacas.md
curl -fsSL "$base/evidencia.md" -o docs/seguranca/modelos/evidencia.md
curl -fsSL "$base/revisao.md" -o docs/seguranca/modelos/revisao.md
echo "Matriz ${commit}: anote o commit em docs/seguranca/matriz.md e em docs/historico.md."
