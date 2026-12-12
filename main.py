import os

TEXT = """Ruby Amber 540 - Home Recipe (10ml, 20%)
Original inspired-by blend from public notes, not the commercial formula.
Buy 10% dilutions from a perfumery supplier unless neat: ambroxan .60ml, Iso E Super/amberwood (neat) .50, ethyl maltol/sugar cane .30, jasmine absolute .20, safraleine/saffron .15, Atlas cedar (neat) .10, fir balsam .08, oakmoss .04, ambergris accord .03. Total 2.00ml; use a 1ml syringe, not drops.
Glass vial, base first: ambroxan, Iso E, cedar, fir, oakmoss, ambergris; then ethyl maltol, jasmine, saffron last. Cap, swirl, rest 48h. Add 8.00ml perfumer's alcohol (190-proof ethanol), shake gently.
Macerate 3-4 weeks dark/cool, shake weekly. Blotter-test: ready when saffron melts into amber-sugar, no alcohol blast. Cloudy? Chill overnight, coffee-filter.
Wear 1-2 sprays neck/wrists, don't rub - projection is strong. Patch-test; avoid broken skin/eyes, flame, children. Oakmoss/fir may sensitize: stop if itchy. Store upright, dark, cool; use in 12 months.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
