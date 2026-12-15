"""Write an original inspired-by kitchen perfume recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """Sweet Iris - original, inspired by La Vie Est Belle's public notes (not the branded formula)
Use cosmetic-grade fragrance oils within supplier skin limits, a 0.1g scale and a dark 50ml spray bottle.
Top: blackcurrant 0.60g, pear 0.80g.
Heart: iris 1.20g, jasmine 1.40g, orange blossom 1.00g.
Base: praline 1.60g, vanilla 1.80g, patchouli 0.60g, tonka bean 1.00g.
Perfumer's alcohol 40.00g. Total 50.00g (10.00g oils + 40.00g alcohol).
1) Tare a small glass; weigh in base, heart, then top oils. Stir 1 minute.
2) Add alcohol slowly, stir, funnel into bottle, cap, shake 30 seconds, label with date.
3) Macerate cool/dark 14 days, shaking daily in week one; rest 2 days, test on a paper strip.
Patch test first: dab your inner elbow, wait 24 hours; do not use if irritation occurs."""

def main() -> None:
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(RECIPE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("no writable output location found")

if __name__ == "__main__":
    main()
