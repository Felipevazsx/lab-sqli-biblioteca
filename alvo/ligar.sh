#!/bin/bash
# Liga as duas versões, só nesta máquina (127.0.0.1). Não precisa de internet.
set -eu
cd "$(dirname "$0")"
ligar() {
  docker rm -f "biblioteca-$1" >/dev/null 2>&1 || true
  docker run -d --name "biblioteca-$1" -p "127.0.0.1:$2:5000" --env-file biblioteca.env \
    -e "NOME_COOKIE=biblioteca_$1" --read-only --tmpfs /tmp --cap-drop ALL \
    --security-opt no-new-privileges "biblioteca:$1" >/dev/null
}
ligar vulneravel 5010
ligar corrigida 5011
sleep 3
docker ps
