# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/mytlyy0745/black-opium-kitchen-perfume-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/mytlyy0745/black-opium-kitchen-perfume-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by Black Opium's public notes
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar) — an original inspired-by recipe, not the proprietary
formula. `main.py` (Python standard library only, no network) writes the
984-character entry text to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` is not writable. It asserts the 1–1000
character gate, that all eight notes are present, and that a patch-test
note is included, then prints the text and character count.

## Entry text

> Inspired-by recipe, not the Black Opium formula
>
> Kitchen Black Opium, ~75 ml spray bottle, makes ~50 g
>
> Weigh (0.1 g scale; tare bottle):
> Perfumer's alcohol (95% ethanol): 42.0 g
> Top: pear accord (undiluted) 0.8 g; pink pepper oil 0.4 g
> Heart: jasmine absolute 1.0 g; orange blossom absolute 0.8 g; black coffee CO2 extract 1.8 g
> Base: vanilla absolute 2.0 g; patchouli oil 0.7 g; cedarwood oil 0.5 g
>
> Steps:
> 1. Alcohol in glass bottle; add vanilla, coffee, patchouli, cedar. If thick, stand sealed in lukewarm water, never direct heat/flame; swirl till clear.
> 2. Add jasmine, orange blossom, then pear, pink pepper. Cap, shake 30s.
> 3. Label/date. Macerate 14 days in dark cupboard, shake daily.
> 4. Rest 3 days; filter through coffee filter into spray bottle, leave headspace. Cure 1 week; coffee-vanilla deepens. Store cool/dark; use within 6 months.
>
> Safety: patch test inner elbow 24h; stop if red/itchy. Flammable: keep from flame/heat. External use only; avoid eyes/broken skin.

The batch totals exactly 50.0 g: 42.0 g perfumer's alcohol plus 8.0 g
(16%) fragrance materials, every ingredient at least 0.4 g so it can be
weighed in 0.1 g steps on an ordinary kitchen scale.

## How to run

```bash
python3 main.py
```

This writes `entry.txt` (or `/output/entry.txt` in the judging
environment) and prints the entry text with its character count.
