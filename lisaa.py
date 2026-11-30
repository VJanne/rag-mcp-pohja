"""Lukee docs/-kansion markdown- ja tekstitiedostot ja tallentaa ne paloina Chromaan.

Aja tämä aina, kun docs/-kansion sisältö muuttuu:

    uv run lisaa.py
"""

import chromadb

from yhteinen import CHROMA_KANSIO, DOCS_KANSIO, KOKOELMA

# Palan enimmäiskoko merkkeinä. Pienemmät palat antavat tarkempia osumia,
# isommat palat enemmän asiayhteyttä.
PALAN_KOKO = 500


def pilko(teksti: str) -> list[str]:
    """Pilkkoo tekstin kappaleittain enintään PALAN_KOKO merkin paloiksi.
    Otsikko (#-alkuinen rivi) aloittaa aina uuden palan."""
    palat = []
    nykyinen = ""
    for kappale in teksti.split("\n\n"):
        kappale = kappale.strip()
        if not kappale:
            continue
        uusi_otsikko = kappale.startswith("#")
        if nykyinen and (uusi_otsikko or len(nykyinen) + len(kappale) > PALAN_KOKO):
            palat.append(nykyinen)
            nykyinen = ""
        nykyinen = f"{nykyinen}\n\n{kappale}" if nykyinen else kappale
    if nykyinen:
        palat.append(nykyinen)

    # Lisätään dokumentin pääotsikko jokaisen palan alkuun, jotta pala
    # säilyttää asiayhteytensä (esim. "Saunavuorot" + "Omat vuorot").
    rivit = teksti.strip().splitlines()
    if rivit and rivit[0].startswith("# "):
        otsikko = rivit[0]
        palat = [p if p.startswith(otsikko) else f"{otsikko}\n\n{p}" for p in palat]
    return palat


def main():
    client = chromadb.PersistentClient(path=str(CHROMA_KANSIO))
    # Tyhjennetään vanha kokoelma, jotta poistetut dokumentit eivät jää hakuun.
    try:
        client.delete_collection(KOKOELMA)
    except Exception:
        pass
    col = client.get_or_create_collection(KOKOELMA)

    tiedostot = sorted(
        p for p in DOCS_KANSIO.iterdir() if p.suffix in (".md", ".txt")
    )
    if not tiedostot:
        print(f"Kansiossa {DOCS_KANSIO} ei ole .md- tai .txt-tiedostoja.")
        return

    yhteensa = 0
    for tiedosto in tiedostot:
        palat = pilko(tiedosto.read_text(encoding="utf-8"))
        if not palat:
            continue
        col.add(
            ids=[f"{tiedosto.name}-{i}" for i in range(len(palat))],
            documents=palat,
            metadatas=[{"source": tiedosto.name} for _ in palat],
        )
        print(f"{tiedosto.name}: {len(palat)} palaa")
        yhteensa += len(palat)

    print(f"\nTallennettu {yhteensa} palaa {len(tiedostot)} tiedostosta.")


if __name__ == "__main__":
    main()
