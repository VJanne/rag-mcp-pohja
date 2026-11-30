"""Testaa hakua ilman kielimallia.

Tulostaa kysymystä lähimmät palat, niiden lähteen ja etäisyyden:

    uv run hae.py "milloin sauna on auki?"

Mitä pienempi etäisyys, sitä lähempänä pala on kysymystä.
"""

import sys

from yhteinen import hae_kokoelma


def main():
    if len(sys.argv) < 2:
        print('Käyttö: uv run hae.py "kysymys"')
        sys.exit(1)
    kysymys = " ".join(sys.argv[1:])

    col = hae_kokoelma()
    if col.count() == 0:
        print("Kokoelma on tyhjä. Aja ensin: uv run lisaa.py")
        sys.exit(1)

    r = col.query(query_texts=[kysymys], n_results=3)
    print(f"Kysymys: {kysymys}\n")
    for i, (teksti, meta, etaisyys) in enumerate(
        zip(r["documents"][0], r["metadatas"][0], r["distances"][0]), start=1
    ):
        print(f"--- Osuma {i} | lähde: {meta['source']} | etäisyys: {etaisyys:.3f}")
        print(teksti)
        print()


if __name__ == "__main__":
    main()
