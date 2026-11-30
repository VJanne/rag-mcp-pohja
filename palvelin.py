"""MCP-palvelin, joka hakee tietoa docs/-kansion dokumenteista.

MCP-client (esim. OpenCode) käynnistää tämän ohjelman itse, kun se on
määritelty tiedostossa opencode.json. Testaa palvelinta MCP Inspectorilla:

    ./run.sh inspector

Tehtävässä muokataan kohtia, jotka on merkitty MUOKKAA tai TEHTÄVÄ.
"""

from mcp.server.fastmcp import FastMCP

from yhteinen import hae_kokoelma

mcp = FastMCP("dokumentit")
col = hae_kokoelma()

# MUOKKAA: kokeile toista arvoa (esim. 1 tai 6) ja kerro raportissa, mitä muuttui.
HAKUTULOKSIA = 3


@mcp.tool()
def hae_dokumenteista(kysymys: str) -> list[dict]:
    # MUOKKAA: kirjoita alla oleva kuvaus uudelleen omalle aiheellesi.
    # Kielimalli lukee tämän kuvauksen ja päättää sen perusteella,
    # milloin työkalua kannattaa käyttää.
    """Hakee tietoa Kuusikujan opiskelija-asuntolan säännöistä ja ohjeista,
    esimerkiksi saunavuoroista, pyykkituvasta, avaimista, jätteiden
    lajittelusta ja häiriöilmoituksista. Käytä tätä aina, kun käyttäjä kysyy
    asuntolasta tai asumiseen liittyvistä säännöistä.
    Palauttaa osuvimmat tekstikohdat ja niiden lähdetiedostot."""
    r = col.query(query_texts=[kysymys], n_results=HAKUTULOKSIA)
    return [
        {"teksti": teksti, "lähde": meta["source"], "etäisyys": round(etaisyys, 3)}
        for teksti, meta, etaisyys in zip(
            r["documents"][0], r["metadatas"][0], r["distances"][0]
        )
    ]


# TEHTÄVÄ: toteuta työkalu, joka palauttaa listan dokumenttien nimistä.
#
# 1. Poista #-merkit alla olevien rivien alusta.
# 2. Korvaa rivi `return []` omalla koodillasi.
#
# Vihje: col.get(include=["metadatas"]) palauttaa sanakirjan, jonka avaimen
# "metadatas" arvo on lista. Listan jokainen alkio on sanakirja, jossa
# tiedoston nimi on avaimen "source" takana. Sama tiedosto esiintyy listassa
# monta kertaa (kerran jokaista palaa kohden), joten poista toistot.
# Palauta nimet aakkosjärjestyksessä.
#
# @mcp.tool()
# def listaa_dokumentit() -> list[str]:
#     """Palauttaa listan kaikista dokumenteista, joista hae_dokumenteista-
#     työkalu hakee. Käytä, kun käyttäjä kysyy, mitä tietoa tai mitä
#     dokumentteja on käytettävissä."""
#     return []


if __name__ == "__main__":
    mcp.run()
