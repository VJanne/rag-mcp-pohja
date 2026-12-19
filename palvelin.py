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
HAKUTULOKSIA = 5


@mcp.tool()
def hae_dokumenteista(kysymys: str) -> list[dict]:
    # MUOKKAA: kirjoita alla oleva kuvaus uudelleen omalle aiheellesi.
    # Kielimalli lukee tämän kuvauksen ja päättää sen perusteella,
    # milloin työkalua kannattaa käyttää.
    """Hakee tietoa Texas Hold'em -pokerin säännöistä ja kerhon
    kotiturnauksen säännöistä. Dokumentit käsittelevät käsien
    arvojärjestystä, pelin kulkua (preflop, flop, turn, river), blindejä ja
    jakajanappia, panostamista (sökö, maksu, korotus, all-in), showdownia,
    tasapelejä ja sivupotteja, kotiturnauksen aloituspinoa, blinditasoja ja
    uudelleenostoa sekä pokerisanastoa.
    Käytä tätä aina, kun käyttäjä kysyy pokerin säännöistä, pokeritermeistä
    tai kotiturnauksesta, myös jos kysymys on englanniksi tai puhekielellä.
    Kysymys kannattaa antaa suomeksi. Palauttaa osuvimmat tekstikohdat ja
    niiden lähdetiedostot."""
    r = col.query(query_texts=[kysymys], n_results=HAKUTULOKSIA)
    return [
        {"teksti": teksti, "lähde": meta["source"], "etäisyys": round(etaisyys, 3)}
        for teksti, meta, etaisyys in zip(
            r["documents"][0], r["metadatas"][0], r["distances"][0]
        )
    ]


@mcp.tool()
def listaa_dokumentit() -> list[str]:
    """Palauttaa listan kaikista dokumenteista, joista hae_dokumenteista-
    työkalu hakee. Käytä, kun käyttäjä kysyy, mitä tietoa tai mitä
    dokumentteja on käytettävissä."""
    tulos = col.get(include=["metadatas"])
    nimet = {meta["source"] for meta in tulos["metadatas"]}
    return sorted(nimet)


if __name__ == "__main__":
    mcp.run()
