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


def embedding_asetukset() -> dict:
    """Valitsee embedding-mallin ympäristömuuttujien perusteella.

    Oletuksena Chroma käyttää omaa all-MiniLM-L6-v2-malliaan, joka toimii
    ilman verkkoyhteyttä mutta on koulutettu pääasiassa englanniksi.
    Jos EMBEDDING_MALLI on asetettu, embeddingit haetaan OpenAI-yhteensopivasta
    rajapinnasta (OpenRouter, Google, LM Studio...). Ks. README.
    """
    malli = os.environ.get("EMBEDDING_MALLI")
    if not malli:
        return {}

    from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

    return {
        "embedding_function": OpenAIEmbeddingFunction(
            model_name=malli,
            api_base=os.environ.get("EMBEDDING_BASE_URL", "https://openrouter.ai/api/v1"),
            api_key_env_var="EMBEDDING_API_KEY",
        )
    }


def hae_kokoelma(tyhjenna: bool = False):
    """Avaa Chroma-tietokannan ja palauttaa dokumenttikokoelman.
    Jos tyhjenna=True, vanha kokoelma poistetaan ensin."""
    client = chromadb.PersistentClient(path=str(CHROMA_KANSIO))
    if tyhjenna:
        try:
            client.delete_collection(KOKOELMA)
        except Exception:
            pass
    return client.get_or_create_collection(KOKOELMA, **embedding_asetukset())
