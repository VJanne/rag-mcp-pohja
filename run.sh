#!/usr/bin/env bash
# Apuskripti tehtäväpohjan komennoille.
#
#   ./run.sh lisaa              tallentaa docs/-kansion dokumentit Chromaan
#   ./run.sh hae "kysymys"      testaa hakua ilman kielimallia
#   ./run.sh inspector          avaa MCP Inspectorin (vaatii Node.js:n)
set -euo pipefail
cd "$(dirname "$0")"

case "${1:-}" in
  lisaa)
    uv run lisaa.py
    ;;
  hae)
    shift
    uv run hae.py "$@"
    ;;
  inspector)
    npx -y @modelcontextprotocol/inspector uv run palvelin.py
    ;;
  *)
    echo "Käyttö: ./run.sh lisaa | hae \"kysymys\" | inspector"
    exit 1
    ;;
esac
