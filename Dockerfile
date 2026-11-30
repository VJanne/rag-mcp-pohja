# Kehityskontti tehtäväpohjalle. Kontin käyttö on vapaaehtoista.
#
# Sisältää: Node.js (MCP Inspector ja OpenCode), uv ja Python 3.12.
# Projektikansio liitetään konttiin polkuun /app, joten tiedostoja voi
# muokata koneen omalla editorilla.
FROM docker.io/library/node:22-bookworm-slim

COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /uvx /usr/local/bin/

RUN apt-get update \
    && apt-get install -y --no-install-recommends git ca-certificates curl less \
    && rm -rf /var/lib/apt/lists/*

# OpenCode ja MCP Inspector valmiiksi asennettuina
RUN npm install -g opencode-ai @modelcontextprotocol/inspector \
    && npm cache clean --force

# Python-ympäristö pidetään kontin sisällä (/opt/venv), ei projektikansiossa,
# jotta se ei sekoitu koneen oman .venv-kansion kanssa.
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_INSTALL_DIR=/opt/python \
    UV_LINK_MODE=copy \
    CHROMA_KANSIO=/data/chroma

WORKDIR /app
COPY pyproject.toml uv.lock .python-version ./
RUN uv python install 3.12 && uv sync --frozen --no-install-project

# Haetaan Chroman embedding-malli valmiiksi, ettei sitä ladata joka käynnistyksellä.
RUN /opt/venv/bin/python -c "from chromadb.utils.embedding_functions import DefaultEmbeddingFunction as F; F()(['lämmitys'])"

# MCP Inspector kuuntelee kontin sisällä kaikkia osoitteita, jotta koneen
# selain saa yhteyden. Avaa portit koneella vain osoitteeseen 127.0.0.1
# (-p 127.0.0.1:6274:6274), jolloin Inspector ei näy lähiverkkoon.
ENV HOST=0.0.0.0 \
    DANGEROUSLY_BIND_ALL_INTERFACES=true

CMD ["bash"]
