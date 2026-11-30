"""Yhteiset asetukset, joita lisaa.py, hae.py ja palvelin.py käyttävät."""

import os
from pathlib import Path

import chromadb

# Polut lasketaan tämän tiedoston sijainnista, jotta ohjelmat toimivat,
# vaikka ne käynnistettäisiin toisesta kansiosta (esim. MCP-clientistä).
KANSIO = Path(__file__).parent
DOCS_KANSIO = KANSIO / "docs"
# Kontissa tietokanta pidetään projektikansion ulkopuolella (ks. Dockerfile).
CHROMA_KANSIO = Path(os.environ.get("CHROMA_KANSIO", KANSIO / "chroma"))
KOKOELMA = "dokumentit"


def hae_kokoelma():
    """Avaa Chroma-tietokannan ja palauttaa dokumenttikokoelman."""
    client = chromadb.PersistentClient(path=str(CHROMA_KANSIO))
    return client.get_or_create_collection(KOKOELMA)
