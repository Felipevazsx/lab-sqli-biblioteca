#!/bin/bash
# Monta as duas versões do site (vulnerável e corrigida). Precisa de internet só nesta etapa.
set -eu
cd "$(dirname "$0")"
for versao in vulneravel corrigida; do
  docker build -f Dockerfile --build-arg VERSAO=$versao -t biblioteca:$versao .
done
echo "PRONTO: as duas versões foram montadas."
