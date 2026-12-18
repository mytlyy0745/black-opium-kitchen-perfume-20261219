"""Kitchen Perfumery: an original inspired-by Black Opium recipe.

Writes the judged entry text to /output/entry.txt (falling back to
./entry.txt when /output is not writable). Standard library only.
"""

ENTRY_TEXT = """Inspired-by recipe, not the Black Opium formula

Kitchen Black Opium, ~75 ml spray bottle, makes ~50 g

Weigh (0.1 g scale; tare bottle):
Perfumer's alcohol (95% ethanol): 42.0 g
Top: pear accord (undiluted) 0.8 g; pink pepper oil 0.4 g
Heart: jasmine absolute 1.0 g; orange blossom absolute 0.8 g; black coffee CO2 extract 1.8 g
Base: vanilla absolute 2.0 g; patchouli oil 0.7 g; cedarwood oil 0.5 g

Steps:
1. Alcohol in glass bottle; add vanilla, coffee, patchouli, cedar. If thick, stand sealed in lukewarm water, never direct heat/flame; swirl till clear.
2. Add jasmine, orange blossom, then pear, pink pepper. Cap, shake 30s.
3. Label/date. Macerate 14 days in dark cupboard, shake daily.
4. Rest 3 days; filter through coffee filter into spray bottle, leave headspace. Cure 1 week; coffee-vanilla deepens. Store cool/dark; use within 6 months.

Safety: patch test inner elbow 24h; stop if red/itchy. Flammable: keep from flame/heat. External use only; avoid eyes/broken skin.
"""


def main() -> None:
    output = ENTRY_TEXT
    assert 1 <= len(output) <= 1000, f"entry length {len(output)} out of range"
    assert output.strip(), "entry must not be blank"
    lowered = output.lower()
    for note in (
        "coffee",
        "vanilla",
        "jasmine",
        "orange blossom",
        "pear",
        "pink pepper",
        "patchouli",
        "cedar",
    ):
        assert note in lowered, f"missing note: {note}"
    assert "patch" in lowered, "missing patch-test note"

    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(output)
        path = "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(output)
        path = "./entry.txt"

    print(output, end="")
    print(f"[{len(output)} characters written to {path}]")


if __name__ == "__main__":
    main()
